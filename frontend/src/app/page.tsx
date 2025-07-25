'use client';

import { useState, useEffect } from 'react';
import dynamic from 'next/dynamic';

// Dynamic import to avoid SSR issues with Leaflet
const MapComponent = dynamic(() => import('@/components/MapComponent'), {
  ssr: false,
  loading: () => <div className="h-full w-full bg-gray-200 animate-pulse">Loading map...</div>
});

interface Polygon {
  id?: number;
  name: string;
  geometry: any;
  area: number;
}

export default function Home() {
  const [polygons, setPolygons] = useState<Polygon[]>([]);
  const [selectedPolygon, setSelectedPolygon] = useState<Polygon | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResults, setAnalysisResults] = useState<any>(null);

  const handlePolygonCreated = (polygonData: any) => {
    const newPolygon: Polygon = {
      name: `Polygon ${polygons.length + 1}`,
      geometry: polygonData.geometry,
      area: polygonData.area
    };
    
    setPolygons([...polygons, newPolygon]);
    console.log('New polygon created:', newPolygon);
  };

  const handleAnalyzePolygon = async (polygon: Polygon) => {
    if (!polygon) return;
    
    setIsAnalyzing(true);
    setSelectedPolygon(polygon);
    
    try {
      // This would call your Django backend API
      // const response = await fetch('/api/gee/services/calculate_ndvi/', {
      //   method: 'POST',
      //   headers: { 'Content-Type': 'application/json' },
      //   body: JSON.stringify({
      //     polygon_id: polygon.id,
      //     start_date: '2023-01-01',
      //     end_date: '2023-12-31'
      //   })
      // });
      
      // Simulate API response
      setTimeout(() => {
        setAnalysisResults({
          ndvi_statistics: {
            mean: 0.65,
            min: 0.2,
            max: 0.9,
            std_dev: 0.15
          },
          health_status: "Good",
          recommendations: "Vegetation shows healthy growth patterns."
        });
        setIsAnalyzing(false);
      }, 2000);
      
    } catch (error) {
      console.error('Analysis failed:', error);
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="flex h-screen bg-gray-100">
      {/* Sidebar */}
      <div className="w-1/3 bg-white shadow-lg overflow-y-auto">
        <div className="p-6">
          <h1 className="text-2xl font-bold text-gray-800 mb-6">
            AgriPrecision Pakistan
          </h1>
          
          {/* Instructions */}
          <div className="mb-6 p-4 bg-blue-50 rounded-lg">
            <h3 className="font-semibold text-blue-800 mb-2">Getting Started</h3>
            <p className="text-sm text-blue-600">
              1. Use the drawing tools on the map to create a polygon<br/>
              2. Select a polygon from the list below<br/>
              3. Click "Analyze" to calculate vegetation indices
            </p>
          </div>

          {/* Polygon List */}
          <div className="mb-6">
            <h2 className="text-lg font-semibold mb-3">Your Polygons</h2>
            {polygons.length === 0 ? (
              <p className="text-gray-500 text-sm">No polygons created yet.</p>
            ) : (
              <div className="space-y-2">
                {polygons.map((polygon, index) => (
                  <div
                    key={index}
                    className={`p-3 border rounded-lg cursor-pointer transition-colors ${
                      selectedPolygon === polygon
                        ? 'border-blue-500 bg-blue-50'
                        : 'border-gray-200 hover:border-gray-300'
                    }`}
                    onClick={() => setSelectedPolygon(polygon)}
                  >
                    <div className="flex justify-between items-center">
                      <span className="font-medium">{polygon.name}</span>
                      <span className="text-sm text-gray-500">
                        {polygon.area.toFixed(2)} sq units
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* Analysis Section */}
          {selectedPolygon && (
            <div className="mb-6">
              <h2 className="text-lg font-semibold mb-3">Analysis</h2>
              <button
                onClick={() => handleAnalyzePolygon(selectedPolygon)}
                disabled={isAnalyzing}
                className="w-full bg-green-600 text-white py-2 px-4 rounded-lg hover:bg-green-700 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {isAnalyzing ? 'Analyzing...' : 'Calculate NDVI'}
              </button>
            </div>
          )}

          {/* Results */}
          {analysisResults && (
            <div className="bg-green-50 p-4 rounded-lg">
              <h3 className="font-semibold text-green-800 mb-2">Analysis Results</h3>
              <div className="space-y-2 text-sm">
                <div>
                  <span className="font-medium">NDVI Mean:</span>{' '}
                  {analysisResults.ndvi_statistics.mean}
                </div>
                <div>
                  <span className="font-medium">NDVI Range:</span>{' '}
                  {analysisResults.ndvi_statistics.min} - {analysisResults.ndvi_statistics.max}
                </div>
                <div>
                  <span className="font-medium">Health Status:</span>{' '}
                  <span className="text-green-600 font-medium">
                    {analysisResults.health_status}
                  </span>
                </div>
                <div className="mt-3">
                  <span className="font-medium">Recommendations:</span>
                  <p className="text-gray-600 mt-1">
                    {analysisResults.recommendations}
                  </p>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Map Container */}
      <div className="flex-1">
        <MapComponent
          onPolygonCreated={handlePolygonCreated}
          existingPolygons={polygons}
          selectedPolygon={selectedPolygon}
        />
      </div>
    </div>
  );
}
