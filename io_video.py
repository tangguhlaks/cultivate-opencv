import cv2
import os

# Read video
video_path = os.path.join('.','data','pocari.mp4')
video = cv2.VideoCapture(video_path)


# check fps
fps = video.get(cv2.CAP_PROP_FPS)
print(fps)


# Visualize video
# Video is like group of image, thats why we must looping and show every frame to visualize the video
ret = True
while ret:
    ret, frame = video.read()
    if ret:
        cv2.imshow('frame',frame)
        cv2.waitKey(40) # second / fps = 1 / 25 = 0.04 = 1 frame every  40 ms


# clear memory
video.release()
cv2.destroyAllWindows()