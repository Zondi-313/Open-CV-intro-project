import cv2
image=cv2.imread('Audi R8.jpeg')

gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
resize_200=cv2.resize(gray_image,(200,200))
resize_400=cv2.resize(gray_image,(400,400))
resize_600=cv2.resize(gray_image,(600,600))
cv2.imshow('processed Image:',resize_200)
cv2.imshow('processed Image:',resize_400)   
cv2.imshow('processed Image:',resize_600)

key=cv2.waitKey(0)
if key==ord('s'):
    cv2.imwrite('grayscale_resized_image.jpg',resize_200)
    cv2.imwrite('grayscale_resized_image.jpg',resize_400)
    cv2.imwrite('grayscale_resized_image.jpg',resize_600)
    print('Image saved.')
if image is None:
    print("Failed to load image 'Audi R8.jpeg'")
    exit(1)
else:
    print('Image not saved.')   

cv2.destroyAllWindows()
print(f"Processed image dimensions: 200x200 {resize_200.shape}, 400x400 {resize_400.shape}, 600x600 {resize_600.shape}")