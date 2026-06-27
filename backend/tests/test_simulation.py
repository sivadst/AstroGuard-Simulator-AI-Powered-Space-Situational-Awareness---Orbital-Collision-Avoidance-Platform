from app.simulation import check_conjunctions
from app.models import SpaceObject
import numpy as np

def test_check_conjunctions():
    sat = SpaceObject(
        id="SAT-1", name="Sat1", type="satellite", regime="LEO",
        elements={"semi_major_axis": 7000, "eccentricity": 0, "inclination": 0, "raan": 0, "arg_perigee": 0, "mean_anomaly": 0},
        position=[7000.0, 0.0, 0.0], velocity=[0.0, 7.5, 0.0], altitude=629.0, active=True
    )
    
    deb = SpaceObject(
        id="DEB-1", name="Deb1", type="debris", regime="LEO",
        elements={"semi_major_axis": 7000, "eccentricity": 0, "inclination": 0, "raan": 0, "arg_perigee": 0, "mean_anomaly": 0},
        position=[7010.0, 0.0, 0.0], velocity=[0.0, -7.5, 0.0], altitude=639.0, active=False
    )
    
    conjunctions = check_conjunctions([sat], [deb], 0)
    
    assert len(conjunctions) == 1
    assert conjunctions[0]['cpa'] == 10.0
    assert conjunctions[0]['relative_velocity'] == 15.0
    
    deb.position = [10000.0, 0.0, 0.0]
    conjunctions = check_conjunctions([sat], [deb], 0)
    assert len(conjunctions) == 0
