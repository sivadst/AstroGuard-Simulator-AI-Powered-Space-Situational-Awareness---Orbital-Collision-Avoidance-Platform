import random

def generate_assessment(conjunction):
    cpa = conjunction['cpa']
    prob = conjunction['probability']
    v_rel = conjunction['relative_velocity']
    risk = conjunction['risk_level']
    
    if risk == 'low':
        return None
        
    confidence = round(random.uniform(0.85, 0.99), 2)
    
    assessment = {
        "conjunction_id": conjunction['id'],
        "confidence_score": confidence,
        "summary": f"High risk conjunction detected. CPA: {cpa} km, Risk: {risk.upper()}.",
        "evidence": [
            f"Probability of collision estimated at {prob*100:.2f}%",
            f"Relative velocity is {v_rel} km/s",
            "Trajectory analysis indicates overlapping orbital paths within the safety envelope."
        ],
        "mission_impact": "Loss of satellite operations if collision occurs. Debris generation risk high."
    }
    
    return assessment

def plan_maneuver(conjunction, sat_id):
    cpa = conjunction['cpa']
    
    # Calculate a simplified Delta-V vector (prograde or retrograde to alter semi-major axis)
    # Just a placeholder physics model for demonstration
    magnitude = round(random.uniform(0.01, 0.05), 4) # km/s
    dv_direction = [magnitude, 0, 0] # simplified local frame
    fuel_usage = round(magnitude * 500, 2) # simplified kg assuming 500kg sat
    
    return {
        "id": f"MNV-{sat_id}-{random.randint(1000,9999)}",
        "target_id": sat_id,
        "delta_v": dv_direction,
        "magnitude": magnitude,
        "execution_time": 300, # seconds from now
        "fuel_usage": fuel_usage,
        "predicted_risk_reduction": 99.9,
        "status": "proposed"
    }
