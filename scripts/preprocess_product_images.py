
import os
from PIL import Image, ImageOps
import numpy as np

def preprocess_image(input_path, output_path, target_size=(800, 800), padding=40):
  
    try:
        # Load image
        img = Image.open(input_path).convert('RGB')
        
        # Calculate size with padding
        max_size = (target_size[0] - 2*padding, target_size[1] - 2*padding)
        
        # Resize image while maintaining aspect ratio
        img.thumbnail(max_size, Image.Resampling.LANCZOS)
        
        # Create white background
        background = Image.new('RGB', target_size, 'white')
        
        # Center the image
        offset_x = (target_size[0] - img.size[0]) // 2
        offset_y = (target_size[1] - img.size[1]) // 2
        background.paste(img, (offset_x, offset_y))
        
        # Save optimized image
        background.save(output_path, 'JPEG', quality=85, optimize=True)
        
        return True
        
    except Exception as e:
        print(f"    Error processing {input_path}: {e}")
        return False

def preprocess_all_images(input_dir, output_dir, target_size=(800, 800)):
  
    print("="*70)
    print("PRE-PROCESSING PRODUCT IMAGES ")
    print("="*70)
    print(f"\n Input: {input_dir}")
    print(f" Output: {output_dir}")
    print(f" Target size: {target_size[0]}x{target_size[1]}\n")
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Get all image files
    image_files = [f for f in os.listdir(input_dir) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    total = len(image_files)
    successful = 0
    
    for i, filename in enumerate(sorted(image_files), 1):
        input_path = os.path.join(input_dir, filename)
        
        # Determine output filename (convert to .jpg)
        base_name = os.path.splitext(filename)[0]
        output_filename = f"{base_name}.jpg"
        output_path = os.path.join(output_dir, output_filename)
        
        print(f"[{i}/{total}] Processing: {filename}...", end=" ")
        
        if preprocess_image(input_path, output_path, target_size):
            print("✅")
            successful += 1
        
    print("\n" + "="*70)
    print(f"✨ COMPLETE! Processed {successful}/{total} images")
    print("="*70)

def main():
    input_directory = "data/product_images"
    output_directory = "data/product_images_processed"
    
    preprocess_all_images(
        input_dir=input_directory,
        output_dir=output_directory,
        target_size=(800, 800)  
    )
    


if __name__ == "__main__":
    main()