import { useState } from "react";
import { searchByImage } from "../api";

export default function ImageUploadModal({ onClose, onResults, setLoading }) {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      setFile(selectedFile);
      const reader = new FileReader();
      reader.onloadend = () => setPreview(reader.result);
      reader.readAsDataURL(selectedFile);
    }
  };

  const handleSearch = async () => {
    if (!file) {
      alert("Please select an image");
      return;
    }

    setLoading(true);
    try {
      const data = await searchByImage(file, 20);
      onResults(data.results || []);
    } catch (error) {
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
      reader.onloadend = () => setPreview(reader.result);
      reader.readAsDataURL(droppedFile);
    }
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal" onClick={(e) => e.stopPropagation()}>
        <button className="modal-close" onClick={onClose}>
          <i className="fas fa-times"></i>
        </button>
        
        <h2>Search by Image</h2>
        
        <input
          type="file"
          id="file-upload"
          accept="image/*"
          onChange={handleFileChange}
          style={{ display: 'none' }}
        />
        
        <label htmlFor="file-upload">
          <div
            className={`upload-area ${file ? 'has-image' : ''}`}
            onDrop={handleDrop}
            onDragOver={(e) => e.preventDefault()}
          >
            {!preview ? (
              <>
                <div className="upload-icon">
                  <i className="fas fa-cloud-upload-alt"></i>
                </div>
                <p className="upload-text">Click or drag & drop an image</p>
                <p className="upload-subtext">PNG, JPG up to 10MB</p>
              </>
            ) : (
              <>
                <img src={preview} alt="Preview" className="preview-image" />
                <p className="upload-subtext">Click to change image</p>
              </>
            )}
          </div>
        </label>

        <div className="modal-actions">
          <button className="btn btn-secondary" onClick={onClose}>
            <i className="fas fa-times"></i>
            Cancel
          </button>
          <button className="btn btn-primary" onClick={handleSearch}>
            <i className="fas fa-search"></i>
            Find Similar
          </button>
        </div>
      </div>
    </div>
  );
}