from app.physics import generate_keplerian_elements, OrbitalObject

def test_generate_keplerian_elements():
    elements_leo = generate_keplerian_elements('LEO')
    assert 6671 <= elements_leo['semi_major_axis'] <= 8371
    assert 0 <= elements_leo['eccentricity'] <= 0.05
    
    elements_geo = generate_keplerian_elements('GEO')
    assert abs(elements_geo['semi_major_axis'] - (6371 + 35786)) < 1.0

def test_orbital_object_state():
    obj = OrbitalObject("SAT-TEST", "TestSat", "satellite", "LEO")
    pos, vel, alt = obj.get_state(0)
    
    assert len(pos) == 3
    assert len(vel) == 3
    assert alt > 0
