
import os
import numpy as np
from PIL import Image
import json

# YOUR DESIRED ORDER
class_names = [
    "tshirt", "trouser", "pullover", "dress", "coat",
    "sandal", "shirt", "sneaker", "bag", "ankle_boot"
]

class_display_names = [
    "T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
    "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"
]

def load_real_products(base_path):
   
    print(" Loading real product images...")
    print("   Loading order:")
    for i, name in enumerate(class_names):
        print(f"   {i}: {class_display_names[i]:15s} → {name}/")
    print()
    
    images = []
    labels = []
    image_paths = []
    products_info = []
    
    product_id = 0
    
    #  Loop through class_names
    for class_id, class_name in enumerate(class_names):
        class_folder = os.path.join(base_path, class_name)
        
        if not os.path.exists(class_folder):
            print(f"  Warning: Folder not found: {class_folder}")
            continue
        
        # Get all image files in this category (sorted alphabetically within folder)
        image_files = sorted([f for f in os.listdir(class_folder) 
                      if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
        
        print(f"  Loading {class_display_names[class_id]:15s}: {len(image_files)} images → IDs {product_id} to {product_id + len(image_files) - 1}")
        
        for img_file in image_files:
            try:
                # Load image
                img_path = os.path.join(class_folder, img_file)
                img = Image.open(img_path).convert('RGB')
                
                # Store image
                images.append(np.array(img))
                labels.append(class_id)
                image_paths.append(img_path)
                
                # Create product metadata
                products_info.append({
                    "id": product_id,
                    "name": f"{class_display_names[class_id]} #{product_id + 1}",
                    "category": class_display_names[class_id],
                    "price": round(np.random.uniform(19.99, 149.99), 2),
                    "description": f"Stylish {class_display_names[class_id].lower()}",
                    "in_stock": True,
                    "image_filename": f"product_{product_id}.jpg"
                })
                
                product_id += 1
                
            except Exception as e:
                print(f"     Error loading {img_file}: {e}")
                continue
    
    print(f"\n Total images loaded: {len(images)}")
    
    # Print summary
    print("\n Loading Summary:")
    for class_id in range(len(class_names)):
        count = sum(1 for label in labels if label == class_id)
        indices = [i for i, label in enumerate(labels) if label == class_id]
        if indices:
            print(f"   {class_display_names[class_id]:15s} (label {class_id}): {count} images, IDs {min(indices)}-{max(indices)}")
    
    return images, labels, image_paths, products_info

def save_processed_images(images, labels, products_info):

    print("\n Saving processed images...")
    
    output_dir = "data/product_images"
    os.makedirs(output_dir, exist_ok=True)
    
    for i, img_array in enumerate(images):
        img = Image.fromarray(img_array)
        img.thumbnail((800, 800), Image.Resampling.LANCZOS)
        output_path = os.path.join(output_dir, f"product_{i}.jpg")
        img.save(output_path, "JPEG", quality=90)
    
    np.save("data/product_labels.npy", np.array(labels))
    
    with open("data/products.json", "w", encoding='utf-8') as f:
        json.dump(products_info, f, indent=2, ensure_ascii=False)
    
    print(f" Saved {len(images)} product images")

def visualize_dataset(images, labels):
    import matplotlib.pyplot as plt
    
    print("\n Creating visualization...")
    
    fig, axes = plt.subplots(10, 7, figsize=(18, 22))
    fig.suptitle('Product Dataset - Verification', fontsize=16, fontweight='bold')
    
    for class_id in range(10):
        class_indices = [i for i, label in enumerate(labels) if label == class_id]
        
        for idx in range(7):
            ax = axes[class_id, idx]
            if idx < len(class_indices):
                img_idx = class_indices[idx]
                ax.imshow(images[img_idx])
                ax.set_title(f"ID: {img_idx}", fontsize=8)
            else:
                ax.text(0.5, 0.5, 'No Image', ha='center', va='center')
            
            ax.axis('off')
            
            if idx == 0:
                ax.set_ylabel(f"{class_display_names[class_id]}\n(Label {class_id})", 
                            fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig("data/dataset_overview.png", dpi=150, bbox_inches='tight')
    print(" Saved visualization to data/dataset_overview.png")
    plt.show()

def main():
    print("="*70)
    print(" "*20 + "PROCESSING REAL PRODUCT IMAGES")
    print("="*70 + "\n")
    
    BASE_PATH = r"real_products\images"
    
    if not os.path.exists(BASE_PATH):
        print(f" Error: Path not found: {BASE_PATH}")
        return
    
    images, labels, image_paths, products_info = load_real_products(BASE_PATH)
    
    if len(images) == 0:
        print(" No images found!")
        return
    
    visualize_dataset(images, labels)
    save_processed_images(images, labels, products_info)
    
    print("\n" + "="*70)
    print(" PROCESSING COMPLETE!")
    print(f"   Total products: {len(images)}")
    print("="*70)

if __name__ == "__main__":
    main()