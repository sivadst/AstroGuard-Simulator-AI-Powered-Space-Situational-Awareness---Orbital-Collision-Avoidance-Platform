import { useState, useEffect, useRef } from "react";
import { SimulationState } from "../types";

export default function useWebSocket(url: string) {
  const [data, setData] = useState<SimulationState | null>(null);
  const [isConnected, setIsConnected] = useState(false);
  const wsRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    const connect = () => {
      wsRef.current = new WebSocket(url);

      wsRef.current.onopen = () => {
        setIsConnected(true);
      };

      wsRef.current.onmessage = (event) => {
        try {
          const parsedData = JSON.parse(event.data) as SimulationState;
          setData(parsedData);
        } catch (error) {
          console.error("Failed to parse websocket data", error);
        }
      };

      wsRef.current.onclose = () => {
        setIsConnected(false);
        setTimeout(connect, 3000);
      };
      
      wsRef.current.onerror = (err) => {
        console.error("WebSocket error", err);
      }
    };

    connect();

    return () => {
      if (wsRef.current) {
        wsRef.current.close();
      }
    };
  }, [url]);

  return { data, isConnected };
}
