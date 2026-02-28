import numpy as np
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from PIL import Image
import os

def load_product_images():
    """Load processed product images"""
    print(" Loading product images...")
    
    image_dir = "data/product_images"
    image_files = sorted([f for f in os.listdir(image_dir) if f.endswith('.jpg')])
    
    images = []
    for img_file in image_files:
        img_path = os.path.join(image_dir, img_file)
        img = Image.open(img_path).convert('RGB')
        images.append(np.array(img))
    
    print(f" Loaded {len(images)} images")
    return images

def preprocess_for_mobilenet(images):
    """Preprocess images for MobileNetV2"""
    print("\n Preprocessing images...")
    
    preprocessed = []
    for img in images:
        # Resize to 224x224
        img_resized = tf.image.resize(img, (224, 224))
        preprocessed.append(img_resized.numpy())
    
    preprocessed = np.array(preprocessed)
    print(f"  Shape after resize: {preprocessed.shape}")
    
    # Apply MobileNetV2 preprocessing
    preprocessed = preprocess_input(preprocessed)
    
    return preprocessed

def extract_features(images_preprocessed):
    """Extract features using MobileNetV2"""
    print("\n Loading MobileNetV2...")
    model = MobileNetV2(weights='imagenet', include_top=False, pooling='avg')
    
    print(" Extracting features...")
    features = model.predict(images_preprocessed, verbose=1)
    print(f" Features shape: {features.shape}")
    
    return features

def main():
    print("="*60)
    print("EXTRACTING FEATURES FROM REAL PRODUCTS")
    print("="*60 + "\n")
    
    # Load images
    images = load_product_images()
    
    # Preprocess
    images_preprocessed = preprocess_for_mobilenet(images)
    
    # Extract features
    features = extract_features(images_preprocessed)
    
    # Save
    np.save("data/product_features.npy", features)
    print("\n Features saved to data/product_features.npy")
    
    print("\n" + "="*60)
    print(" FEATURE EXTRACTION COMPLETE!")
    print(f"   Total products: {len(features)}")
    print(f"   Feature dimension: {features.shape[1]}")
    print("="*60)

if __name__ == "__main__":
    main()