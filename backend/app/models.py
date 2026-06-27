from pydantic import BaseModel
from typing import List, Optional

class OrbitalElements(BaseModel):
    semi_major_axis: float  # km
    eccentricity: float
    inclination: float      # degrees
    raan: float             # degrees
    arg_perigee: float      # degrees
    mean_anomaly: float     # degrees

class SpaceObject(BaseModel):
    id: str
    name: str
    type: str # 'satellite' or 'debris'
    regime: str # 'LEO', 'MEO', 'GEO', 'SSO'
    elements: OrbitalElements
    position: List[float] # [x, y, z] in km (ECI)
    velocity: List[float] # [vx, vy, vz] in km/s (ECI)
    altitude: float # km
    active: bool

class Conjunction(BaseModel):
    id: str
    object1_id: str
    object2_id: str
    cpa: float # km (Closest Point of Approach)
    tca: float # seconds from now
    relative_velocity: float # km/s
    probability: float
    risk_level: str # 'low', 'medium', 'high', 'critical'

class ManeuverPlan(BaseModel):
    id: str
    target_id: str
    delta_v: List[float] # [dvx, dvy, dvz]
    magnitude: float # km/s
    execution_time: float # seconds from now
    fuel_usage: float # kg
    predicted_risk_reduction: float # %

class SimulationState(BaseModel):
    time: str # ISO format
    time_multiplier: int
    satellites: List[SpaceObject]
    debris: List[SpaceObject]
    conjunctions: List[Conjunction]
    maneuvers: List[ManeuverPlan]
    stats: dict
