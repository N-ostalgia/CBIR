export default function Navbar({ searchQuery, setSearchQuery, onSearch, onCameraClick }) {
  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      onSearch();
    }
  };

  return (
    <nav className="navbar">
      <div className="navbar-container">
        <a href="/" className="logo">VINTY</a>
        
        <div className="search-bar-container">
          <div className="search-input-wrapper">
            <input
              type="text"
              className="search-input"
              placeholder="Search for vintage fashion..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              onKeyPress={handleKeyPress}
            />
            <button className="search-btn" onClick={onSearch}>
              <i className="fas fa-search"></i>
            </button>
          </div>
          
          <button className="camera-btn" onClick={onCameraClick}>
            <i className="fas fa-camera"></i>
            Search by Image
          </button>
        </div>

        <div className="nav-icons">
          <i className="fas fa-heart nav-icon"></i>
          <i className="fas fa-shopping-cart nav-icon"></i>
          <i className="fas fa-user nav-icon"></i>
        </div>
      </div>
    </nav>
  );
}