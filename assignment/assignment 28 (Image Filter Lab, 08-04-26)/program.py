import cv2

# Load image
img = cv2.imread("sample.jpg")

# Check if image loaded
if img is None:
    print("Error: Image not found!")
    exit()

# Convert to Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply Blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Edge Detection
edges = cv2.Canny(blur, 100, 200)

# Show all images
cv2.imshow("Original Image", img)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Blur Image", blur)
cv2.imshow("Edge Detection", edges)

# Wait and close
cv2.waitKey(0)
cv2.destroyAllWindows()
