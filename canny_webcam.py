#Deteccion de bordes con filtro Canny en tiempo real
#Importamos la libreria para trabajar con imagenes y
#numpy para trabajar con arreglos
import cv2
import numpy as np
print("Librerias leídas...")

# Inicializamos el uso de la cámara (0 = webcam por defecto,
# u otro numero si se tiene conectada otra camara)
cap = cv2.VideoCapture(1)

# Verificamos si la cámara se abrió correctamente
if not cap.isOpened():
    print("Error: No se pudo acceder a la cámara")
    exit()
    
while True:
    
    # Leer un frame del video
    ret, frame = cap.read()
    
    if not ret:
        print("Error al capturar imagen")
        break
    
    #Convertimos la imagen del frame a escala de grices
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    #Aplicamos el filtro canny (deteccion de bordes)
    bordes = cv2.Canny(gris, 20, 50)
    
    # Mostrar imagen original
    cv2.imshow("Video Original a color", frame)
    
    # Mostrar imagen grices
    cv2.imshow("Video a escala de grices", gris)

    # Mostrar imagen con filtro Canny
    cv2.imshow("Video detectando bordes - Canny", bordes)
    
    # Presionar 'q' para salir
    if cv2.waitKey(1) & 0xFF == ord('q' and 'p'):
        break
    

# Liberar recursos de camara
cap.release()
cv2.destroyAllWindows()