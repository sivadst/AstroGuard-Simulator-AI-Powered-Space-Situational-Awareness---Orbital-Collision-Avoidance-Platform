import asyncio
import json
import datetime
import numpy as np
from app.physics import init_objects, OrbitalObject
from app.main import active_connections
from app.models import SpaceObject, OrbitalElements, Conjunction
from app.advisor import generate_assessment, plan_maneuver


SIMULATION_SPEED = 60 # 1 real second = 60 simulation seconds
COLLISION_THRESHOLD_KM = 50.0

objects = init_objects()
sim_time = 0

async def broadcast_state(state_dict):
    if not active_connections:
        return
        
    message = json.dumps(state_dict)
    for connection in active_connections:
        try:
            await connection.send_text(message)
        except Exception:
            pass # Handle disconnected clients in main.py loop

def check_conjunctions(satellites, debris, current_time):
    conjunctions = []
    # Simplified collision detection for performance: O(N*M) is 100 * 500 = 50000 distance checks
    # In a real app we'd use spatial hashing. Numpy broadcasting makes this fast enough for 50k.
    
    sat_pos = np.array([s.position for s in satellites])
    deb_pos = np.array([d.position for d in debris])
    
    if len(sat_pos) == 0 or len(deb_pos) == 0:
        return []

    # Calculate pairwise distances (broadcasting)
    # sat_pos is (100, 3), deb_pos is (500, 3)
    # diff is (100, 500, 3)
    diff = sat_pos[:, np.newaxis, :] - deb_pos[np.newaxis, :, :]
    dist = np.linalg.norm(diff, axis=-1) # (100, 500)
    
    # Find pairs below threshold
    close_pairs = np.argwhere(dist < COLLISION_THRESHOLD_KM)
    
    for pair in close_pairs:
        s_idx, d_idx = pair
        sat = satellites[s_idx]
        deb = debris[d_idx]
        cpa = dist[s_idx, d_idx]
        
        # Calculate relative velocity
        v_rel = np.linalg.norm(np.array(sat.velocity) - np.array(deb.velocity))
        
        # Simple risk logic
        prob = max(0.0, 1.0 - (cpa / COLLISION_THRESHOLD_KM))
        if prob > 0.8: risk = "critical"
        elif prob > 0.5: risk = "high"
        elif prob > 0.2: risk = "medium"
        else: risk = "low"
        
        conjunctions.append({
            "id": f"CONJ-{sat.id}-{deb.id}",
            "object1_id": sat.id,
            "object2_id": deb.id,
            "cpa": round(cpa, 2),
            "tca": 0, # In a full system, we'd predict this forward. For now we detect immediate proximity.
            "relative_velocity": round(v_rel, 2),
            "probability": round(prob, 4),
            "risk_level": risk
        })
        
    return conjunctions

async def run_simulation_loop():
    global sim_time
    
    real_start_time = datetime.datetime.now(datetime.timezone.utc)
    
    while True:
        start_loop = asyncio.get_event_loop().time()
        
        sim_time += SIMULATION_SPEED # advance time
        current_iso = (real_start_time + datetime.timedelta(seconds=sim_time)).isoformat()
        
        sats_data = []
        deb_data = []
        
        for obj in objects:
            pos, vel, alt = obj.get_state(sim_time)
            obj_data = {
                "id": obj.id,
                "name": obj.name,
                "type": obj.type,
                "regime": obj.regime,
                "elements": obj.elements,
                "position": pos,
                "velocity": vel,
                "altitude": alt,
                "active": obj.active
            }
            if obj.type == 'satellite':
                sats_data.append(obj_data)
            else:
                deb_data.append(obj_data)
                
        
        # Conjunctions
        conjunctions = check_conjunctions(
            [SpaceObject(**s) for s in sats_data], 
            [SpaceObject(**d) for d in deb_data],
            sim_time
        )
        
        assessments = []
        maneuvers = []
        for c in conjunctions:
            if c['risk_level'] in ['high', 'critical']:
                assessment = generate_assessment(c)
                if assessment:
                    assessments.append(assessment)
                maneuvers.append(plan_maneuver(c, c['object1_id']))
                
        state = {
            "time": current_iso,
            "time_multiplier": SIMULATION_SPEED,
            "satellites": sats_data,
            "debris": deb_data,
            "conjunctions": conjunctions,
            "assessments": assessments,
            "maneuvers": maneuvers,

            "stats": {
                "active_satellites": len(sats_data),
                "tracked_debris": len(deb_data),
                "collision_alerts": len([c for c in conjunctions if c['risk_level'] in ['high', 'critical']])
            }
        }
        
        await broadcast_state(state)
        
        elapsed = asyncio.get_event_loop().time() - start_loop
        sleep_time = max(0, 1.0 - elapsed) # 1 update per second
        await asyncio.sleep(sleep_time)

