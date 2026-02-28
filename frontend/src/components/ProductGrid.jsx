import { API_URL } from "../api";

export default function ProductGrid({ products }) {
  return (
    <div className="product-grid">
      {products.map((product, i) => (
        <div key={i} className="product-card">
          <div className="product-image-wrapper">
            <img
              src={`${API_URL}${product.image_url}`}
              alt={product.name}
              className="product-image"
            />

            <button className="wishlist-btn">
              <i className="far fa-heart"></i>
            </button>
          </div>

          <div className="product-details">
            <div className="product-category">{product.category}</div>
            <div className="product-name">{product.name}</div>
            
            <div className="product-footer">
              <div className="product-price">${product.price.toFixed(2)}</div>
              <button className="add-to-cart-btn">
                <i className="fas fa-shopping-bag"></i>
                Add
              </button>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}