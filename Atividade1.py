import cv2

# Carregar imagem
img = cv2.imread("DemonSlayer.jpg")

# Exibir imagem em uma janela
cv2.imshow("Demon Slayer", img)

# Espera até pressionar uma tecla
cv2.waitKey(0)
cv2.destroyAllWindows()