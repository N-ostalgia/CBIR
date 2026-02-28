import { useState } from "react";
import { searchByImage } from "../api";

export default function UploadBox({ onResults }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSearch = async () => {
    if (!file) {
      alert("Please select an image");
      return;
    }

    setLoading(true);
    const data = await searchByImage(file);
    onResults(data.results);
    setLoading(false);
  };

  return (
    <div className="upload-box">
      <input
        type="file"
        accept="image/*"
        onChange={e => setFile(e.target.files[0])}
      />
      <br /><br />
      <button onClick={handleSearch}>
        {loading ? "Searching..." : "Search Similar"}
      </button>
    </div>
  );
}
