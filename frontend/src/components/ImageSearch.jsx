import { useState } from "react";
import { searchByImage } from "../api";

export default function ImageSearch({ onResults, loading, setLoading }) {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      setFile(selectedFile);
      
      // Create preview
      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result);
      };
      reader.readAsDataURL(selectedFile);
    }
  };

  const handleSearch = async () => {
    if (!file) {
      alert("Please select an image first");
      return;
    }

    setLoading(true);
    try {
      const data = await searchByImage(file, 12);
      onResults(data.results || []);
    } catch (error) {
      console.error("Search error:", error);
      alert("Search failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    const droppedFile = e.dataTransfer.files[0];
    if (droppedFile && droppedFile.type.startsWith('image/')) {
      setFile(droppedFile);
      
      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result);
      };
      reader.readAsDataURL(droppedFile);
    }
  };

  const handleDragOver = (e) => {
    e.preventDefault();
  };

  return (
    <div className="image-upload">
      <input
        type="file"
        id="file-input"
        className="hidden"
        accept="image/*"
        onChange={handleFileChange}
      />
      
      <label htmlFor="file-input">
        <div 
          className={`upload-area ${file ? 'has-file' : ''}`}
          onDrop={handleDrop}
          onDragOver={handleDragOver}
        >
          {!preview ? (
            <>
              <div className="upload-icon">📸</div>
              <p className="upload-text">Click to upload or drag & drop</p>
              <p className="upload-subtext">PNG, JPG up to 10MB</p>
            </>
          ) : (
            <>
              <img src={preview} alt="Preview" className="preview-image" />
              <p className="upload-text">Click to change image</p>
            </>
          )}
        </div>
      </label>

      <br /><br />
      
      <button 
        className="search-button" 
        onClick={handleSearch}
        disabled={loading || !file}
      >
        {loading ? "Searching..." : " Find Similar Items"}
      </button>
    </div>
  );
}