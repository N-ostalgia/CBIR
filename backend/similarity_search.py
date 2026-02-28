import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class SimilaritySearcher:
    def __init__(self, features_path):
   
        print(f" Loading product features from {features_path}...")
        self.features = np.load(features_path)
        print(f" Loaded {len(self.features)} product feature vectors (dim: {self.features.shape[1]})")
    
    def find_similar(self, query_features, top_k=20, min_similarity=0.6):
      
        print(f"\n Searching with threshold: {min_similarity*100}%")
        
        # Compute cosine similarity between query and all products
        similarities = cosine_similarity(query_features, self.features)[0]
        
        # Filter by minimum similarity FIRST
        valid_mask = similarities >= min_similarity
        valid_indices = np.where(valid_mask)[0]
        
        # If NO products meet the threshold, return empty
        if len(valid_indices) == 0:
            print(f" No products found above {min_similarity*100}% similarity")
            return np.array([]), np.array([])
        
        # Get scores for valid products
        valid_scores = similarities[valid_indices]
        
        # Sort by similarity (highest first)
        sorted_order = np.argsort(valid_scores)[::-1]
        sorted_indices = valid_indices[sorted_order]
        sorted_scores = valid_scores[sorted_order]
        
        # Take MINIMUM of (top_k, number of valid results)
        actual_results = min(top_k, len(sorted_indices))
        final_indices = sorted_indices[:actual_results]
        final_scores = sorted_scores[:actual_results]
        
        print(f" Total products above threshold: {len(valid_indices)}")
        print(f" Returning: {len(final_indices)} products")
        if len(final_indices) > 0:
            print(f" Score range: {final_scores[-1]:.2f} to {final_scores[0]:.2f}")
        
        return final_indices, final_scores