import cv2
import os

# Read image
image_path = os.path.join('.','data','bird.jpg')
image = cv2.imread(image_path)


# Write image
cv2.imwrite(os.path.join('.','data','bird_out.jpg'),image)

# Visualize image
cv2.imshow('image',image)
cv2.waitKey(0)