import cv2
from detector import Detector
from logger import Logger
from interface import Interface

# Configuración
MODEL_PATH = "models/yolov8n.pt"  # Cambia a tu modelo entrenado cuando esté listo
CONFIANZA = 0.5
CAMARA = 0  # 0 = webcam principal

def main():
    print("Iniciando Proyecto Kaizen...")

    detector = Detector(model_path=MODEL_PATH, confidence=CONFIANZA)
    logger = Logger()
    interface = Interface()

    cap = cv2.VideoCapture(CAMARA)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("Sistema corriendo — presiona Q para salir")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: no se pudo leer la cámara")
            break

        frame_anotado, detecciones = detector.detectar(frame)
        frame_final = interface.dibujar(frame_anotado, detecciones)
        interface.mostrar(frame_final)

        # Registrar solo detecciones con confianza alta
        for det in detecciones:
            if det["confianza"] >= 0.7:
                logger.registrar(
                    clase=det["clase"],
                    confianza=det["confianza"],
                    frame=frame
                )

        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    interface.cerrar()
    logger.cerrar()
    print("Sistema cerrado correctamente")

if __name__ == "__main__":
    main()