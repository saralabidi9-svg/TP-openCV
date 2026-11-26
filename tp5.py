import cv2

image = cv2.imread("test_vissage.jpg")

if image is None:
    print("Erreur : image introuvable")
else:
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    contours = cv2.Canny(gris, 100, 200)

    cv2.imshow("Contours", contours)

    cv2.waitKey(0)
    cv2.destroyAllWindows()