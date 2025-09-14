import cv2

# Read webcam
webcam = cv2.VideoCapture(0) # parameter is wich webcam will we use

# Visualize webcam
# almost similiar with io video, but here 'ret' value always true, because webcam is on and will always give a frame
while True:
    ret, frame = webcam.read()
    cv2.imshow('frame',frame)

    # cv will waiting 40ms and if user press 'q' it will break the while
    if cv2.waitKey(40) & 0xFF == ord('q'):
        break 

# clear memory
webcam.release()
cv2.destroyAllWindows()