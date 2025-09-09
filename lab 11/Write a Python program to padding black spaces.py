from PIL import Image, ImageOps

# Open the image
image = Image.open(r'C:\Users\jjosh\Downloads\MU.jpg') 

# Add black padding (left, top, right, bottom)
padded_img = ImageOps.expand(image, border=50, fill='black')

# Show the image
padded_img.show()

# Save padded image
padded_img.save(r'C:\Users\jjosh\Downloads\MU_padded.jpg')
