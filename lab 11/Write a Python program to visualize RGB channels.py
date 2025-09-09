#c.	Write a Python program to visualize RGB channels 
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# Open the image
image = Image.open(r"C:\Users\jjosh\Downloads\MU.jpg")

# Convert to NumPy array
img_array = np.array(image)

# Split channels (R=Red, G=Green, B=Blue)
R = img_array[:, :, 0]
G = img_array[:, :, 1]
B = img_array[:, :, 2]

# Plot original and individual channels
plt.figure(figsize=(10, 6))

plt.subplot(2, 2, 1)
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(R, cmap="Reds")
plt.title("Red Channel")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(G, cmap="Greens")
plt.title("Green Channel")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(B, cmap="Blues")
plt.title("Blue Channel")
plt.axis("off")

plt.tight_layout()
plt.show()
