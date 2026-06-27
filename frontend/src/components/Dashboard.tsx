import { useState } from 'react';
import { Activity, ShieldAlert } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { SimulationState, Assessment, Maneuver } from '../types';

export default function Dashboard({ data }: { data: SimulationState | null }) {
  const [activeTab, setActiveTab] = useState('overview');

  const stats = data?.stats || { active_satellites: 0, tracked_debris: 0, collision_alerts: 0 };
  const assessments = data?.assessments || [];
  const maneuvers = data?.maneuvers || [];

  return (
    <div className="absolute top-4 right-4 z-10 w-96 max-h-[90vh] overflow-y-auto bg-black/60 border border-white/10 backdrop-blur-xl rounded-xl text-white p-4 flex flex-col gap-4">
      <div className="flex border-b border-white/10 pb-2 gap-4">
        <button className={`pb-2 ${activeTab === 'overview' ? 'border-b-2 border-blue-500 text-blue-400' : 'text-gray-400'}`} onClick={() => setActiveTab('overview')}>Overview</button>
        <button className={`pb-2 ${activeTab === 'ai' ? 'border-b-2 border-blue-500 text-blue-400' : 'text-gray-400'}`} onClick={() => setActiveTab('ai')}>AI Advisor</button>
        <button className={`pb-2 ${activeTab === 'maneuvers' ? 'border-b-2 border-blue-500 text-blue-400' : 'text-gray-400'}`} onClick={() => setActiveTab('maneuvers')}>Maneuvers</button>
      </div>

      {activeTab === 'overview' && (
        <div className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div className="bg-white/5 p-3 rounded-lg border border-white/5">
              <Activity className="w-5 h-5 text-blue-400 mb-2" />
              <p className="text-xs text-gray-400">Active Sats</p>
              <p className="text-xl font-mono">{stats.active_satellites}</p>
            </div>
            <div className="bg-white/5 p-3 rounded-lg border border-white/5">
              <ShieldAlert className="w-5 h-5 text-red-400 mb-2" />
              <p className="text-xs text-gray-400">High Risk</p>
              <p className="text-xl font-mono text-red-400">{stats.collision_alerts}</p>
            </div>
          </div>
          
          <div className="bg-white/5 p-3 rounded-lg border border-white/5 h-48">
            <p className="text-xs text-gray-400 mb-2">Simulated Conjunction Probability History (mock)</p>
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={[{time: '10:00', prob: 0.1}, {time: '10:05', prob: 0.3}, {time: '10:10', prob: 0.8}, {time: '10:15', prob: 0.2}]}>
                <CartesianGrid strokeDasharray="3 3" stroke="#333" />
                <XAxis dataKey="time" stroke="#666" fontSize={10} />
                <YAxis stroke="#666" fontSize={10} />
                <Tooltip contentStyle={{ backgroundColor: '#000', border: '1px solid #333' }} />
                <Line type="monotone" dataKey="prob" stroke="#ef4444" strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}

      {activeTab === 'ai' && (
        <div className="space-y-4">
          {assessments.length === 0 ? (
            <p className="text-sm text-gray-400">No critical assessments generated.</p>
          ) : (
            assessments.map((a: Assessment, i: number) => (
              <div key={i} className="bg-white/5 p-3 rounded-lg border border-red-500/30">
                <div className="flex justify-between items-start mb-2">
                  <span className="text-xs bg-red-500/20 text-red-400 px-2 py-1 rounded">CRITICAL</span>
                  <span className="text-xs text-blue-400">Conf: {(a.confidence_score * 100).toFixed(0)}%</span>
                </div>
                <p className="text-sm font-semibold mb-2">{a.summary}</p>
                <div className="text-xs text-gray-400 space-y-1 mb-2">
                  {a.evidence.map((ev: string, j: number) => <p key={j}>• {ev}</p>)}
                </div>
                <p className="text-xs text-orange-400">Impact: {a.mission_impact}</p>
              </div>
            ))
          )}
        </div>
      )}

      {activeTab === 'maneuvers' && (
        <div className="space-y-4">
          {maneuvers.length === 0 ? (
             <p className="text-sm text-gray-400">No maneuvers proposed.</p>
          ) : (
            maneuvers.map((m: Maneuver, i: number) => (
              <div key={i} className="bg-white/5 p-3 rounded-lg border border-blue-500/30">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-xs font-mono text-blue-400">{m.target_id}</span>
                  <span className="text-xs bg-blue-500/20 text-blue-400 px-2 py-1 rounded">{m.status.toUpperCase()}</span>
                </div>
                <div className="grid grid-cols-2 gap-2 text-xs mb-3">
                  <div>
                    <p className="text-gray-500">Delta-V</p>
                    <p className="font-mono">{m.magnitude} km/s</p>
                  </div>
                  <div>
                    <p className="text-gray-500">Fuel Cost</p>
                    <p className="font-mono">{m.fuel_usage} kg</p>
                  </div>
                  <div>
                    <p className="text-gray-500">Risk Reduction</p>
                    <p className="font-mono text-green-400">{m.predicted_risk_reduction}%</p>
                  </div>
                  <div>
                    <p className="text-gray-500">Exec in</p>
                    <p className="font-mono">{m.execution_time}s</p>
                  </div>
                </div>
                <div className="flex gap-2">
                  <button className="flex-1 bg-blue-600 hover:bg-blue-500 text-white text-xs py-1 rounded">Approve</button>
                  <button className="flex-1 bg-white/10 hover:bg-white/20 text-white text-xs py-1 rounded">Reject</button>
                </div>
              </div>
            ))
          )}
        </div>
      )}
    </div>
  );
}
