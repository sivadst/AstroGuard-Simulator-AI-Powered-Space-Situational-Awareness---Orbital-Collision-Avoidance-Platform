import numpy as np
from skyfield.api import EarthSatellite, load, wgs84
from sgp4.api import Satrec, WGS72
import random
import string

ts = load.timescale()
EARTH_RADIUS = 6371.0

def generate_keplerian_elements(regime):
    if regime == 'LEO':
        alt = random.uniform(300, 2000)
        a = EARTH_RADIUS + alt
        e = random.uniform(0, 0.05)
        i = random.uniform(0, 100)
    elif regime == 'SSO':
        alt = random.uniform(600, 800)
        a = EARTH_RADIUS + alt
        e = random.uniform(0, 0.01)
        i = random.uniform(97, 99) # Sun-synchronous
    elif regime == 'MEO':
        alt = random.uniform(2000, 35786)
        a = EARTH_RADIUS + alt
        e = random.uniform(0, 0.1)
        i = random.uniform(0, 90)
    elif regime == 'GEO':
        alt = 35786
        a = EARTH_RADIUS + alt
        e = random.uniform(0, 0.001)
        i = random.uniform(0, 1)
    
    return {
        'semi_major_axis': a,
        'eccentricity': e,
        'inclination': i,
        'raan': random.uniform(0, 360),
        'arg_perigee': random.uniform(0, 360),
        'mean_anomaly': random.uniform(0, 360)
    }

# simplified for fast simulation: circular/elliptical orbits in 3D using mean motion
# We will use simple Keplerian propagation instead of full SGP4 for performance with 600 objects

MU_EARTH = 398600.4418 # km^3 / s^2

class OrbitalObject:
    def __init__(self, obj_id, name, obj_type, regime):
        self.id = obj_id
        self.name = name
        self.type = obj_type
        self.regime = regime
        self.elements = generate_keplerian_elements(regime)
        self.active = True if obj_type == 'satellite' else False
        
        # Calculate mean motion (n) in rad/s
        a = self.elements['semi_major_axis']
        self.n = np.sqrt(MU_EARTH / (a**3))
        
        # Precompute orbital plane basis vectors
        i_rad = np.radians(self.elements['inclination'])
        O_rad = np.radians(self.elements['raan'])
        w_rad = np.radians(self.elements['arg_perigee'])
        
        # Rotation matrices
        R_O = np.array([
            [np.cos(O_rad), -np.sin(O_rad), 0],
            [np.sin(O_rad),  np.cos(O_rad), 0],
            [0, 0, 1]
        ])
        R_i = np.array([
            [1, 0, 0],
            [0, np.cos(i_rad), -np.sin(i_rad)],
            [0, np.sin(i_rad),  np.cos(i_rad)]
        ])
        R_w = np.array([
            [np.cos(w_rad), -np.sin(w_rad), 0],
            [np.sin(w_rad),  np.cos(w_rad), 0],
            [0, 0, 1]
        ])
        
        # Combined rotation from perifocal to ECI
        self.R = R_O @ R_i @ R_w
        
    def get_state(self, time_sec):
        # time_sec: elapsed simulation seconds
        
        a = self.elements['semi_major_axis']
        e = self.elements['eccentricity']
        M0 = np.radians(self.elements['mean_anomaly'])
        
        # Mean anomaly at time t
        M = M0 + self.n * time_sec
        
        # Solve Kepler's equation for Eccentric Anomaly (E) - iterative
        E = M
        for _ in range(5):
            E = M + e * np.sin(E)
            
        # True anomaly (nu)
        nu = 2 * np.arctan(np.sqrt((1+e)/(1-e)) * np.tan(E/2))
        
        # Distance (r)
        r = a * (1 - e * np.cos(E))
        
        # Position in perifocal coordinates
        pos_peri = np.array([r * np.cos(nu), r * np.sin(nu), 0])
        
        # Velocity in perifocal coordinates
        p = a * (1 - e**2)
        h = np.sqrt(MU_EARTH * p)
        vel_peri = np.array([- (MU_EARTH/h) * np.sin(nu), (MU_EARTH/h) * (e + np.cos(nu)), 0])
        
        # Transform to ECI
        pos_eci = self.R @ pos_peri
        vel_eci = self.R @ vel_peri
        
        altitude = np.linalg.norm(pos_eci) - EARTH_RADIUS
        
        return pos_eci.tolist(), vel_eci.tolist(), altitude

def init_objects():
    objects = []
    # 100 satellites
    regimes = ['LEO'] * 50 + ['SSO'] * 30 + ['MEO'] * 15 + ['GEO'] * 5
    for i in range(100):
        obj_id = f"SAT-{10000+i}"
        objects.append(OrbitalObject(obj_id, f"AstroGuard-{i+1}", 'satellite', regimes[i]))
        
    # 500 debris
    debris_regimes = ['LEO'] * 400 + ['SSO'] * 80 + ['MEO'] * 20
    for i in range(500):
        obj_id = f"DEB-{50000+i}"
        objects.append(OrbitalObject(obj_id, f"Debris-{i+1}", 'debris', debris_regimes[i]))
        
    return objects
