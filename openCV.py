#Read an image and display it to  the user
# import cv2
# img = cv2.imread("pika.png" , cv2.IMREAD_COLOR)
# cv2.imshow("Pikachu Image", img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
#Read the image and display the image in greyscale
#Greyscale is the brightness of the image of a particular color
import cv2
img = cv2.imread("pika.png" , 0)# 0 --> greyscale
cv2.imshow("Pikachu in greyscale", img)
cv2.waitKey(0)
cv2.destroyAllWindows() 