import cv2

# Load image
img = cv2.imread("sample.jpg")

# Print shape
print("Image Shape:", img.shape)

# Print total pixels
print("Total Pixels:", img.size)

# Print data type
print("Data Type:", img.dtype)

# Print pixel value at (0,0)
print("Pixel at (0,0):", img[0, 0])

# Split channels
b, g, r = cv2.split(img)

print("Blue channel shape:", b.shape)
print("Green channel shape:", g.shape)
print("Red channel shape:", r.shape)