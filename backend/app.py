from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import numpy as np
import json
import os
from io import BytesIO
from PIL import Image
from feature_extractor import FeatureExtractor
from similarity_search import SimilaritySearcher

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Initialize models (load once at startup)
print("\n" + "="*60)
print("INITIALIZING FASHION CBIR BACKEND")
print("="*60)

feature_extractor = FeatureExtractor()
searcher = SimilaritySearcher("data/product_features_resnet50.npy")

# Load product metadata
with open("data/products.json", "r", encoding='utf-8') as f:
    products = json.load(f)

# Load images for serving
print("\n Loading product images...")
product_images_dir = "data/product_images"
print(f" Product images directory: {product_images_dir}")

print("\n" + "="*60)
print(" BACKEND READY!")
print("="*60 + "\n")


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "model": "ResNet50",
        "total_products": len(products),
        "feature_dimension": 2048
    })


@app.route('/api/search', methods=['POST'])
def search_by_image():
    try:
        # Validate request
        if 'image' not in request.files:
            return jsonify({"error": "No image provided"}), 400
        
        image_file = request.files['image']
        
        if image_file.filename == '':
            return jsonify({"error": "Empty filename"}), 400
        
        # Get top_k parameter
        top_k = int(request.form.get('top_k', 10))
        top_k = min(top_k, len(products))  # Cap at total products
        
        print(f"\n Search request: top_k={top_k}")
        
        # Extract features from uploaded image
        print("   Extracting features from uploaded image...")
        features = feature_extractor.extract_from_upload(image_file)
        
        # Find similar products
        print("   Searching for similar products...")
        similar_indices, scores = searcher.find_similar(features, top_k=top_k)
        
        # Prepare results
        results = []
        for idx, score in zip(similar_indices, scores):
            idx = int(idx)
            results.append({
                "id": products[idx]["id"],
                "name": products[idx]["name"],
                "category": products[idx]["category"],
                "price": products[idx]["price"],
                "description": products[idx]["description"],
                "similarity_score": float(score),
                "image_url": f"/api/image/{idx}"
            })
        
        print(f"    Found {len(results)} similar products")
        
        return jsonify({
            "success": True,
            "results": results,
            "total": len(results)
        })
    
    except Exception as e:
        print(f"    Error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/random-products', methods=['GET'])
def get_random_products():
    try:
        count = int(request.args.get('count', 20))
        count = min(count, len(products))
        
        # Get random indices
        random_indices = np.random.choice(len(products), size=count, replace=False)
        
        results = []
        for idx in random_indices:
            idx = int(idx)
            results.append({
                "id": products[idx]["id"],
                "name": products[idx]["name"],
                "category": products[idx]["category"],
                "price": products[idx]["price"],
                "description": products[idx]["description"],
                "image_url": f"/api/image/{idx}"
            })
        
        return jsonify({
            "success": True,
            "products": results
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/image/<int:image_id>', methods=['GET'])
def get_image(image_id):
    try:
        if image_id < 0 or image_id >= len(products):
            return jsonify({"error": "Image not found"}), 404
        
        # Load image
        img_path = os.path.join(product_images_dir, f"product_{image_id}.jpg")
        
        if not os.path.exists(img_path):
            return jsonify({"error": "Image file not found"}), 404
        
        return send_file(img_path, mimetype='image/jpeg')
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get list of all product categories"""
    try:
        categories = list(set([p["category"] for p in products]))
        return jsonify({
            "success": True,
            "categories": sorted(categories)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    print("\n Starting Flask server...")
    print(" API will be available at: http://localhost:5000")
    print(" Test health endpoint: http://localhost:5000/api/health\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)