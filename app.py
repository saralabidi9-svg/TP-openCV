import cv2

image = cv2.imread("test_vissage.jpg")

if image is None:
    print("Erreur : image introuvable")
else:
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Image originale", image)
    cv2.imshow("Niveau de gris", gris)

    cv2.waitKey(0)
    cv2.destroyAllWindows()