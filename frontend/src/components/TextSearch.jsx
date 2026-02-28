import { useState } from "react";
import { API_URL } from "../api";

export default function TextSearch({ onResults, loading, setLoading }) {
  const [query, setQuery] = useState("");

  const handleSearch = async () => {
    if (!query.trim()) {
      alert("Please enter a search term");
      return;
    }

    setLoading(true);
    try {
      const response = await fetch(`${API_URL}/api/random-products?count=70`);
      const data = await response.json();
      
      // Simple filter by query
      const filtered = data.products.filter(p => 
        p.name.toLowerCase().includes(query.toLowerCase()) ||
        p.category.toLowerCase().includes(query.toLowerCase())
      );
      
      onResults(filtered);
    } catch (error) {
      console.error("Search error:", error);
      alert("Search failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleSearch();
    }
  };

  return (
    <div className="text-search">
      <input
        type="text"
        className="search-input"
        placeholder="Search for products, categories..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        onKeyPress={handleKeyPress}
      />
      <button 
        className="search-button" 
        onClick={handleSearch}
        disabled={loading}
      >
        {loading ? "Searching..." : "Search"}
      </button>
    </div>
  );
}