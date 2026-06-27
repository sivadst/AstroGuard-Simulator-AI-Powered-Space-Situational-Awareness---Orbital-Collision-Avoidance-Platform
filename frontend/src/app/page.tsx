"use client";

import dynamic from "next/dynamic";
import useWebSocket from "../hooks/useWebSocket";
import Dashboard from "../components/Dashboard";

const EarthViewer = dynamic(() => import("../components/EarthViewer"), { ssr: false });

export default function Home() {
  const { data, isConnected } = useWebSocket("ws://localhost:8000/ws/stream");

  return (
    <main className="w-screen h-screen relative bg-black font-sans">
      <div className="absolute inset-0 z-0">
        <EarthViewer data={data} />
      </div>
      
      <div className="absolute top-4 left-4 z-10 text-white bg-black/60 p-4 rounded-xl border border-white/10 backdrop-blur-xl w-64">
        <h1 className="text-xl font-bold text-blue-400 tracking-tight mb-1">AstroGuard</h1>
        <p className="text-xs text-gray-400 uppercase tracking-widest mb-4">Mission Control</p>
        
        <div className="space-y-3 text-sm">
          <div className="flex justify-between border-b border-white/10 pb-2">
            <span className="text-gray-400">Link Status</span>
            {isConnected ? (
              <span className="text-green-400 flex items-center gap-1"><div className="w-2 h-2 rounded-full bg-green-400 animate-pulse" /> ONLINE</span>
            ) : (
              <span className="text-red-400 flex items-center gap-1"><div className="w-2 h-2 rounded-full bg-red-400" /> OFFLINE</span>
            )}
          </div>
          
          <div className="flex justify-between border-b border-white/10 pb-2">
            <span className="text-gray-400">Sim Time</span>
            <span className="font-mono text-blue-200">
              {data?.time ? new Date(data.time).toLocaleTimeString([], { hour12: false, hour: '2-digit', minute:'2-digit', second:'2-digit' }) : '--:--:--'}
            </span>
          </div>
          
          <div className="flex justify-between border-b border-white/10 pb-2">
            <span className="text-gray-400">Time Multiplier</span>
            <span className="font-mono text-blue-200">
              {data?.time_multiplier ? `x${data.time_multiplier}` : 'x1'}
            </span>
          </div>
        </div>
      </div>

      <Dashboard data={data} />
      
      <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-10 text-xs text-gray-500 bg-black/40 px-4 py-2 rounded-full border border-white/10 backdrop-blur-md flex gap-4">
        <div className="flex items-center gap-2"><div className="w-3 h-3 rounded-full bg-blue-500"></div> Satellites</div>
        <div className="flex items-center gap-2"><div className="w-3 h-3 rounded-full bg-red-500"></div> Debris</div>
      </div>
    </main>
  );
}
