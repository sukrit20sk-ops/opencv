import cv2

image = cv2.imread("images (1).jpg")

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

resized_image = cv2.resize(gray_image, (244, 244))

cv2.imshow("Processed Image", resized_image)

key = cv2.waitKey(0)

if key == ord('s'):
    cv2.imwrite("processed_image.jpg", resized_image)
    print("Processed image saved as 'processed_image.jpg'.")

else:
    print("Image not saved.")

cv2.destroyAllWindows()

print(f"Processed image dimesions: {resized_image.shape}")