import cv2
import numpy as np

def convert_to_sketch(image_path, output_path="sketch.png"):
    # Read the image
    img = cv2.imread(image_path)
    
    if img is None:
        print("Error: Could not read the image.")
        return
    
    # Convert to grayscale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Invert the grayscale image
    inverted_img = 255 - gray_img
    
    # Apply Gaussian blur
    blurred_img = cv2.GaussianBlur(inverted_img, (21, 21), 0)
    
    # Invert the blurred image
    inverted_blurred = 255 - blurred_img
    
    # Create the pencil sketch
    sketch = cv2.divide(gray_img, inverted_blurred, scale=256.0)
    
    # Save the sketch
    cv2.imwrite(output_path, sketch)
    print(f"Pencil sketch saved as {output_path}")
    
    # Display the original and sketch
    cv2.imshow("Original Image", img)
    cv2.imshow("Pencil Sketch", sketch)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Example usage
convert_to_sketch("ankit.jpg", "output_sketch.jpg")