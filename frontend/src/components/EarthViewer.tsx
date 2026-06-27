import { useRef, useMemo } from 'react';
import { Canvas, useFrame, useLoader } from '@react-three/fiber';
import { OrbitControls, Stars } from '@react-three/drei';
import * as THREE from 'three';
import { SpaceObject, SimulationState } from '../types';

const EARTH_RADIUS = 6371; // km
const VISUAL_SCALE = 1 / 1000; // scale down for rendering

function Earth() {
  const [colorMap, cloudsMap, specularMap] = useLoader(THREE.TextureLoader, [
    '/textures/earth_color.jpg',
    '/textures/earth_clouds.png',
    '/textures/earth_specular.jpg'
  ]);

  const earthRef = useRef<THREE.Mesh>(null);
  const cloudsRef = useRef<THREE.Mesh>(null);

  useFrame(() => {
    if (earthRef.current) {
      earthRef.current.rotation.y += 0.0001; // Slow rotation
    }
    if (cloudsRef.current) {
      cloudsRef.current.rotation.y += 0.00012; // Clouds move slightly faster
    }
  });

  return (
    <group>
      <mesh ref={earthRef}>
        <sphereGeometry args={[EARTH_RADIUS * VISUAL_SCALE, 64, 64]} />
        <meshPhongMaterial
          map={colorMap}
          specularMap={specularMap}
          shininess={15}
        />
      </mesh>
      <mesh ref={cloudsRef}>
        <sphereGeometry args={[(EARTH_RADIUS + 50) * VISUAL_SCALE, 64, 64]} />
        <meshPhongMaterial
          map={cloudsMap}
          transparent={true}
          opacity={0.4}
          blending={THREE.AdditiveBlending}
          depthWrite={false}
        />
      </mesh>
    </group>
  );
}

function SpaceObjects({ objects, color, size }: { objects: SpaceObject[], color: string, size: number }) {
  const positions = useMemo(() => {
    const arr = new Float32Array(objects.length * 3);
    objects.forEach((obj, i) => {
      arr[i * 3] = obj.position[0] * VISUAL_SCALE;
      arr[i * 3 + 1] = obj.position[2] * VISUAL_SCALE; 
      arr[i * 3 + 2] = -obj.position[1] * VISUAL_SCALE;
    });
    return arr;
  }, [objects]);

  const geometry = useMemo(() => {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    return geo;
  }, [positions]);

  return (
    <points geometry={geometry}>
      <pointsMaterial color={color} size={size} sizeAttenuation={true} />
    </points>
  );
}

export default function EarthViewer({ data }: { data: SimulationState | null }) {
  const satellites = data?.satellites || [];
  const debris = data?.debris || [];

  return (
    <Canvas camera={{ position: [0, 0, 20], fov: 45 }}>
      <ambientLight intensity={0.1} />
      <directionalLight position={[50, 10, 20]} intensity={1.5} />
      
      <Stars radius={300} depth={50} count={5000} factor={4} saturation={0} fade speed={1} />
      
      <Earth />
      
      <SpaceObjects objects={satellites} color="#3b82f6" size={0.15} /> {/* Blue satellites */}
      <SpaceObjects objects={debris} color="#ef4444" size={0.08} /> {/* Red debris */}
      
      <OrbitControls 
        enablePan={true}
        enableZoom={true}
        enableRotate={true}
        minDistance={EARTH_RADIUS * VISUAL_SCALE * 1.2}
        maxDistance={EARTH_RADIUS * VISUAL_SCALE * 10}
      />
    </Canvas>
  );
}
