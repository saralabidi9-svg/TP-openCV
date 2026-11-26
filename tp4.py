import cv2

image = cv2.imread("test_vissage.jpg")

if image is None:
    print("Erreur : image introuvable")
else:
    floue = cv2.GaussianBlur(image, (7,7), 0)

    cv2.imshow("Originale", image)
    cv2.imshow("Floue", floue)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
