import cv2
import os
from datetime import datetime

# Configuración
CLASES = ["correcto", "incorrecto"]
BASE_PATH = "data/raw"

def crear_carpetas():
    for clase in CLASES:
        os.makedirs(os.path.join(BASE_PATH, clase), exist_ok=True)
    print("Carpetas creadas:")
    for clase in CLASES:
        print(f"  - {BASE_PATH}/{clase}/")

def capturar_fotos():
    crear_carpetas()
    
    print("\n=== CAPTURA DE DATASET ===")
    print("Controles:")
    print("  C → capturar foto como CORRECTO")
    print("  I → capturar foto como INCORRECTO")
    print("  Q → salir")
    print("==========================\n")

    contadores = {"correcto": 0, "incorrecto": 0}
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Mostrar contadores en pantalla
        overlay = frame.copy()
        cv2.putText(overlay, f"CORRECTAS: {contadores['correcto']}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.putText(overlay, f"INCORRECTAS: {contadores['incorrecto']}", (10, 65),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        cv2.putText(overlay, "C=correcto | I=incorrecto | Q=salir", (10, 460),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

        cv2.imshow("Captura Dataset - Proyecto Kaizen", overlay)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key == ord('c'):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S%f")
            path = os.path.join(BASE_PATH, "correcto", f"correcto_{timestamp}.jpg")
            cv2.imwrite(path, frame)
            contadores["correcto"] += 1
            print(f"✅ Foto correcta #{contadores['correcto']} guardada")
        elif key == ord('i'):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S%f")
            path = os.path.join(BASE_PATH, "incorrecto", f"incorrecto_{timestamp}.jpg")
            cv2.imwrite(path, frame)
            contadores["incorrecto"] += 1
            print(f"❌ Foto incorrecta #{contadores['incorrecto']} guardada")

    cap.release()
    cv2.destroyAllWindows()
    print(f"\nCaptura finalizada:")
    print(f"  Correctas:   {contadores['correcto']} fotos")
    print(f"  Incorrectas: {contadores['incorrecto']} fotos")

if __name__ == "__main__":
    capturar_fotos()