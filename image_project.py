from PIL import Image
import cv2
import numpy as np
image = cv2.imread("image.jpg")
print("اختار العملية:")
print("1 تحويل الصورة لأبيض وأسود")
print("2 تشويش الصورة")
print("3 اكتشاف الحواف")
print("4 قلب الصورة")
print("5 تصغير الصورة")
print("6 زيادة الإضاءة")
print("7 تدوير الصورة")

choice = input("اكتب رقم العملية: ")
if choice == "1":

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    cv2.imwrite("gray.jpg", gray)

    print("تم حفظ الصورة")
elif choice == "2":

    blur = cv2.GaussianBlur(image,(15,15),0)

    cv2.imwrite("blur.jpg", blur)

    print("تم حفظ الصورة")
    elif choice == "3":

    edges = cv2.Canny(image,100,200)

    cv2.imwrite("edges.jpg", edges)

    print("تم حفظ الصورة")
    elif choice == "4":

    flip = cv2.flip(image,1)

    cv2.imwrite("flip.jpg", flip)

    print("تم حفظ الصورة")
    elif choice == "5":

    resize = cv2.resize(image,(300,300))

    cv2.imwrite("resize.jpg", resize)

    print("تم حفظ الصورة")
    elif choice == "6":

    img = Image.open("image.jpg")

    arr = np.array(img)

    arr = np.clip(arr + 50,0,255)

    new_img = Image.fromarray(arr.astype('uint8'))

    new_img.save("bright.jpg")

    print("تم حفظ الصورة")
    elif choice == "7":

    rotate = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)

    cv2.imwrite("rotate.jpg", rotate)

    print("تم حفظ الصورة")
    
    
    
