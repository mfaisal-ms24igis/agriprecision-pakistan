'use client';

import React, { useState, useEffect, useRef } from 'react';
import { MapContainer, TileLayer, FeatureGroup } from 'react-leaflet';
import { EditControl } from 'react-leaflet-draw';
import 'leaflet/dist/leaflet.css';
import 'leaflet-draw/dist/leaflet.draw.css';

// Fix for default markers in react-leaflet
import L from 'leaflet';
delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: '/leaflet/marker-icon-2x.png',
  iconUrl: '/leaflet/marker-icon.png',
  shadowUrl: '/leaflet/marker-shadow.png',
});

interface MapComponentProps {
  onPolygonCreated?: (polygon: any) => void;
  existingPolygons?: any[];
  selectedPolygon?: any;
}

const MapComponent: React.FC<MapComponentProps> = ({
  onPolygonCreated,
  existingPolygons = [],
  selectedPolygon
}) => {
  const [map, setMap] = useState<L.Map | null>(null);
  const featureGroupRef = useRef<L.FeatureGroup>(null);

  // Default center (Pakistan)
  const defaultCenter: [number, number] = [30.3753, 69.3451];
  const defaultZoom = 6;

  const handlePolygonCreated = (e: any) => {
    const { layer } = e;
    const polygon = layer.toGeoJSON();
    
    if (onPolygonCreated) {
      onPolygonCreated({
        geometry: polygon.geometry,
        coordinates: polygon.geometry.coordinates,
        area: calculateArea(polygon.geometry.coordinates[0])
      });
    }
  };

  const calculateArea = (coordinates: number[][]) => {
    // Simple area calculation (this should be more sophisticated in production)
    let area = 0;
    const n = coordinates.length;
    
    for (let i = 0; i < n - 1; i++) {
      area += coordinates[i][0] * coordinates[i + 1][1];
      area -= coordinates[i + 1][0] * coordinates[i][1];
    }
    
    return Math.abs(area) / 2;
  };

  return (
    <div className="w-full h-full">
      <MapContainer
        center={defaultCenter}
        zoom={defaultZoom}
        className="h-full w-full"
        whenReady={(mapInstance) => setMap(mapInstance.target)}
      >
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        />
        
        {/* Satellite imagery option */}
        <TileLayer
          url="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
          attribution='&copy; <a href="https://www.esri.com/">Esri</a>'
        />
        
        <FeatureGroup ref={featureGroupRef}>
          <EditControl
            position="topright"
            onCreated={handlePolygonCreated}
            draw={{
              rectangle: true,
              polygon: true,
              circle: false,
              circlemarker: false,
              marker: false,
              polyline: false,
            }}
            edit={{
              edit: true,
              remove: true,
            }}
          />
        </FeatureGroup>
      </MapContainer>
    </div>
  );
};

export default MapComponent;
