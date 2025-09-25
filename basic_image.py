import cv2
image=cv2.imread("./pm.jpg")
w , h, ch = image.shape

w = round(w * 0.2)
h = round(h * 0.2)
small_image = cv2.resize(image , (w, h))
x1, y1, x2, y2 = 50, 100, 250, 200  
cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)


# text likhna
cv2.putText(image, "Shruti", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2, cv2.LINE_AA)
cv2.imshow("my image",image)
cv2.imshow("small_image" , small_image)
cv2.waitKey(0)


