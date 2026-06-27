# Patch simulation.py to integrate advisor and maneuver planner
import re

with open("backend/app/simulation.py", "r") as f:
    content = f.read()

import_statement = "from app.advisor import generate_assessment, plan_maneuver\n"

# Add imports
if import_statement not in content:
    content = content.replace("from app.models import SpaceObject, OrbitalElements, Conjunction",
                              "from app.models import SpaceObject, OrbitalElements, Conjunction\n" + import_statement)

# Modify run_simulation_loop to include advisor and maneuvers
loop_patch = """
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
"""

content = re.sub(r'# Conjunctions\s+conjunctions = check_conjunctions\([\s\S]*?"maneuvers": \[\],', loop_patch, content)

with open("backend/app/simulation.py", "w") as f:
    f.write(content)
