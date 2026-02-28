
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics.pairwise import cosine_similarity
from PIL import Image
import os
import json

class_display_names = [
    "T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
    "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"
]

def load_data():
    """Load all data with ResNet50 features"""
    print(" Loading data...")
    
    # Load ResNet50 features (not MobileNetV2!)
    features = np.load("data/product_features_resnet50.npy")
    print(f"   Features: {features.shape}")
    
    # Load labels
    labels = np.load("data/product_labels.npy")
    print(f"   Labels: {labels.shape}")
    
    # Load product metadata
    with open("data/products.json", "r", encoding='utf-8') as f:
        products = json.load(f)
    print(f"   Products: {len(products)} items")
    
    # Load images in numerical order
    image_dir = "data/product_images"
    images = []
    for i in range(len(products)):
        img_path = os.path.join(image_dir, f"product_{i}.jpg")
        if os.path.exists(img_path):
            img = Image.open(img_path)
            images.append(img)
        else:
            images.append(None)
    
    print(f"   Images: {len(images)} loaded")
    
    return features, labels, products, images

def find_similar_images(query_features, database_features, top_k=6):
    """Find top-k similar images using cosine similarity"""
    similarities = cosine_similarity(query_features, database_features)[0]
    top_indices = np.argsort(similarities)[::-1][:top_k]
    top_scores = similarities[top_indices]
    return top_indices, top_scores

def visualize_results(query_idx, similar_indices, scores, images, labels, products):
    """Visualize query and similar results"""
    fig = plt.figure(figsize=(18, 4))
    
    # Query image
    ax = plt.subplot(1, 7, 1)
    if images[query_idx] is not None:
        ax.imshow(images[query_idx])
    ax.set_title(f" QUERY\n{products[query_idx]['name']}\n${products[query_idx]['price']}", 
                 fontsize=10, fontweight='bold', color='red')
    ax.axis('off')
    
    for spine in ax.spines.values():
        spine.set_edgecolor('red')
        spine.set_linewidth(3)
        spine.set_visible(True)
    
    # Similar images
    for i, (idx, score) in enumerate(zip(similar_indices, scores)):
        ax = plt.subplot(1, 7, i + 2)
        if images[idx] is not None:
            ax.imshow(images[idx])
        
        query_category = products[query_idx]['category']
        result_category = products[idx]['category']
        color = 'green' if result_category == query_category else 'orange'
        
        title = f"#{i+1}\n{products[idx]['name']}\n${products[idx]['price']}\nScore: {score:.3f}"
        ax.set_title(title, fontsize=9, color=color)
        ax.axis('off')
        
        for spine in ax.spines.values():
            spine.set_edgecolor(color)
            spine.set_linewidth(2)
            spine.set_visible(True)
    
    plt.tight_layout()
    plt.show()

def test_multiple_queries(features, labels, products, images, num_tests=5):
    """Test with multiple random queries"""
    print(f"\n Testing with {num_tests} random queries...\n")
    print("="*80)
    
    for test_num in range(num_tests):
        query_idx = np.random.randint(0, len(features))
        
        print(f"\n Test {test_num + 1}:")
        print(f"   Query Product: {products[query_idx]['name']}")
        print(f"   Category: {products[query_idx]['category']}")
        print(f"   Price: ${products[query_idx]['price']}")
        print(f"\n   Top 6 Similar Products:")
        
        query_features = features[query_idx:query_idx+1]
        similar_indices, scores = find_similar_images(query_features, features, top_k=6)
        
        for i, (idx, score) in enumerate(zip(similar_indices, scores)):
            match_symbol = "✓" if products[idx]['category'] == products[query_idx]['category'] else "✗"
            print(f"   {i+1}. {products[idx]['name']:30s} ${products[idx]['price']:6.2f} | Score: {score:.4f} {match_symbol}")
        
        visualize_results(query_idx, similar_indices, scores, images, labels, products)
        print("-"*80)

def calculate_accuracy(features, labels, products):
    """Calculate retrieval accuracy metrics"""
    print("\n CALCULATING ACCURACY METRICS...")
    print("="*80)
    
    correct_top1 = 0
    correct_top3 = 0
    correct_top5 = 0
    
    for i in range(len(features)):
        query_features = features[i:i+1]
        similar_indices, _ = find_similar_images(query_features, features, top_k=6)
        similar_indices = similar_indices[1:]  # Skip query itself
        
        query_category = products[i]['category']
        top5_categories = [products[idx]['category'] for idx in similar_indices[:5]]
        
        if top5_categories[0] == query_category:
            correct_top1 += 1
            correct_top3 += 1
            correct_top5 += 1
        elif query_category in top5_categories[:3]:
            correct_top3 += 1
            correct_top5 += 1
        elif query_category in top5_categories:
            correct_top5 += 1
    
    total = len(features)
    
    print(f"\n    Top-1 Accuracy: {correct_top1/total*100:5.1f}% ({correct_top1}/{total})")
    print(f"    Top-3 Accuracy: {correct_top3/total*100:5.1f}% ({correct_top3}/{total})")
    print(f"    Top-5 Accuracy: {correct_top5/total*100:5.1f}% ({correct_top5}/{total})")
    print("="*80)
    
    return correct_top1/total, correct_top3/total, correct_top5/total

def show_category_distribution(labels, products):
    """Show distribution of products by category"""
    print("\n DATASET STATISTICS")
    print("="*80)
    
    from collections import Counter
    category_counts = Counter([products[i]['category'] for i in range(len(products))])
    
    print(f"\n   Total Products: {len(products)}")
    print(f"   Total Categories: {len(category_counts)}\n")
    
    for category, count in sorted(category_counts.items()):
        bar = "" * count
        print(f"   {category:15s}: {bar} ({count})")
    
    print("="*80)

def main():
    """Main execution"""
    print("\n" + "="*80)
    print(" "*15 + " SIMILARITY TEST WITH RESNET50 FEATURES")
    print("="*80)
    
    features, labels, products, images = load_data()
    show_category_distribution(labels, products)
    test_multiple_queries(features, labels, products, images, num_tests=5)
    top1, top3, top5 = calculate_accuracy(features, labels, products)
    
    print("\n" + "="*80)
    print(" "*25 + " TESTING COMPLETE!")
    print("="*80 + "\n")
    
    return top1, top3, top5

if __name__ == "__main__":
    main()