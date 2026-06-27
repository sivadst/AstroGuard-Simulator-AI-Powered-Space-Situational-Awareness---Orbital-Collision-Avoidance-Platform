export interface SpaceObject {
  id: string;
  name: string;
  type: string;
  regime: string;
  position: [number, number, number];
  velocity: [number, number, number];
  altitude: number;
  active: boolean;
}

export interface Conjunction {
  id: string;
  object1_id: string;
  object2_id: string;
  cpa: number;
  tca: number;
  relative_velocity: number;
  probability: number;
  risk_level: string;
}

export interface Assessment {
  conjunction_id: string;
  confidence_score: number;
  summary: string;
  evidence: string[];
  mission_impact: string;
}

export interface Maneuver {
  id: string;
  target_id: string;
  delta_v: [number, number, number];
  magnitude: number;
  execution_time: number;
  fuel_usage: number;
  predicted_risk_reduction: number;
  status: string;
}

export interface SimulationState {
  time: string;
  time_multiplier: number;
  satellites: SpaceObject[];
  debris: SpaceObject[];
  conjunctions: Conjunction[];
  assessments: Assessment[];
  maneuvers: Maneuver[];
  stats: {
    active_satellites: number;
    tracked_debris: number;
    collision_alerts: number;
  };
}
