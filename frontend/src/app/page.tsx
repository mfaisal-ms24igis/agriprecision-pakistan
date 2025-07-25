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
  return (
    <div className="font-sans grid grid-rows-[20px_1fr_20px] items-center justify-items-center min-h-screen p-8 pb-20 gap-16 sm:p-20">
      <main className="flex flex-col gap-[32px] row-start-2 items-center sm:items-start">
        <Image
          className="dark:invert"
          src="/next.svg"
          alt="Next.js logo"
          width={180}
          height={38}
          priority
        />
        <ol className="font-mono list-inside list-decimal text-sm/6 text-center sm:text-left">
          <li className="mb-2 tracking-[-.01em]">
            Get started by editing{" "}
            <code className="bg-black/[.05] dark:bg-white/[.06] font-mono font-semibold px-1 py-0.5 rounded">
              src/app/page.tsx
            </code>
            .
          </li>
          <li className="tracking-[-.01em]">
            Save and see your changes instantly.
          </li>
        </ol>

        <div className="flex gap-4 items-center flex-col sm:flex-row">
          <a
            className="rounded-full border border-solid border-transparent transition-colors flex items-center justify-center bg-foreground text-background gap-2 hover:bg-[#383838] dark:hover:bg-[#ccc] font-medium text-sm sm:text-base h-10 sm:h-12 px-4 sm:px-5 sm:w-auto"
            href="https://vercel.com/new?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app"
            target="_blank"
            rel="noopener noreferrer"
          >
            <Image
              className="dark:invert"
              src="/vercel.svg"
              alt="Vercel logomark"
              width={20}
              height={20}
            />
            Deploy now
          </a>
          <a
            className="rounded-full border border-solid border-black/[.08] dark:border-white/[.145] transition-colors flex items-center justify-center hover:bg-[#f2f2f2] dark:hover:bg-[#1a1a1a] hover:border-transparent font-medium text-sm sm:text-base h-10 sm:h-12 px-4 sm:px-5 w-full sm:w-auto md:w-[158px]"
            href="https://nextjs.org/docs?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app"
            target="_blank"
            rel="noopener noreferrer"
          >
            Read our docs
          </a>
        </div>
      </main>
      <footer className="row-start-3 flex gap-[24px] flex-wrap items-center justify-center">
        <a
          className="flex items-center gap-2 hover:underline hover:underline-offset-4"
          href="https://nextjs.org/learn?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app"
          target="_blank"
          rel="noopener noreferrer"
        >
          <Image
            aria-hidden
            src="/file.svg"
            alt="File icon"
            width={16}
            height={16}
          />
          Learn
        </a>
        <a
          className="flex items-center gap-2 hover:underline hover:underline-offset-4"
          href="https://vercel.com/templates?framework=next.js&utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app"
          target="_blank"
          rel="noopener noreferrer"
        >
          <Image
            aria-hidden
            src="/window.svg"
            alt="Window icon"
            width={16}
            height={16}
          />
          Examples
        </a>
        <a
          className="flex items-center gap-2 hover:underline hover:underline-offset-4"
          href="https://nextjs.org?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app"
          target="_blank"
          rel="noopener noreferrer"
        >
          <Image
            aria-hidden
            src="/globe.svg"
            alt="Globe icon"
            width={16}
            height={16}
          />
          Go to nextjs.org →
        </a>
      </footer>
    </div>
  );
}
