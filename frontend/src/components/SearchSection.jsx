import { useState } from "react";
import TextSearch from "./TextSearch";
import ImageSearch from "./ImageSearch";

export default function SearchSection({ onResults, loading, setLoading }) {
  const [activeTab, setActiveTab] = useState("image"); // "text" or "image"

  return (
    <div className="search-section">
      <div className="search-tabs">
        <button
          className={`tab-button ${activeTab === "image" ? "active" : ""}`}
          onClick={() => setActiveTab("image")}
        >
          📷 Search by Image
        </button>
        <button
          className={`tab-button ${activeTab === "text" ? "active" : ""}`}
          onClick={() => setActiveTab("text")}
        >
          🔍 Search by Text
        </button>
      </div>

      {activeTab === "image" ? (
        <ImageSearch 
          onResults={onResults} 
          loading={loading}
          setLoading={setLoading}
        />
      ) : (
        <TextSearch 
          onResults={onResults}
          loading={loading}
          setLoading={setLoading}
        />
      )}
    </div>
  );
}