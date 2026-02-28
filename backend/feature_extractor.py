import numpy as np
import tensorflow as tf
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import preprocess_input
from PIL import Image
import io

class FeatureExtractor:
    def __init__(self):
        """Initialize ResNet50 model"""
        print(" Loading ResNet50 model...")
        self.model = ResNet50(
            weights='imagenet', 
            include_top=False, 
            pooling='avg'
        )
        print(" ResNet50 loaded (feature dim: 2048)")
    
    def extract_from_upload(self, file_storage):
       
        # Read image bytes
        img_bytes = file_storage.read()
        img = Image.open(io.BytesIO(img_bytes))
        
        # Convert to RGB if needed
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Resize to 224x224
        img = img.resize((224, 224))
        
        # Convert to array
        img_array = np.array(img)
        img_array = np.expand_dims(img_array, axis=0)
        
        # Preprocess for ResNet50
        img_preprocessed = preprocess_input(img_array)
        
        # Extract features
        features = self.model.predict(img_preprocessed, verbose=0)
        
        return features