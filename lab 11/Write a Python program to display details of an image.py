from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# Load the image using PIL
image = Image.open(r'C:\Users\jjosh\Downloads\MU.jpg')  # Replace with your image file path

# Convert image to NumPy array
image_array = np.array(image)

# Get image dimensions and shape
height, width = image_array.shape[:2]
shape = image_array.shape

# Get minimum pixel value at channel B (assuming image is in RGB format)
min_b = image_array[:, :, 2].min()

# Display the results
print("Image Dimensions (Height x Width):", height, "x", width)
print("Image Shape:", shape)
print("Minimum pixel value at channel B:", min_b)

# Show the image using matplotlib
plt.imshow(image)
plt.axis('off')  # Hide axis
plt.title("Image Display")
plt.show()
