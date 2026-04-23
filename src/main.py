import cv2
import sys
import os

# Rutas
sys.path.insert(0, os.path.dirname(__file__))

from detector import Detector
from logger import Logger
from interface import Interface

# ── Configuración ──────────────────────────────────────────
MODEL_PATH      = os.path.join(os.path.dirname(__file__), '..', 'models', 'best.onnx')
DB_PATH         = os.path.join(os.path.dirname(__file__), '..', 'data', 'eventos.db')
CAPTURAS_PATH   = os.path.join(os.path.dirname(__file__), '..', 'data', 'capturas')
CONFIANZA_MIN   = 0.6   # detecta solo si supera este umbral
SOLO_LOG_ERRORES = True  # True = guarda en DB solo "incorrecto"
# ───────────────────────────────────────────────────────────

def main():
    print("Iniciando sistema Proyecto Kaizen...")

    detector  = Detector(model_path=MODEL_PATH, confidence=CONFIANZA_MIN)
    logger    = Logger(db_path=DB_PATH, capturas_path=CAPTURAS_PATH)
    interface = Interface(ancho=640, alto=480)

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not cap.isOpened():
        print("❌ No se pudo abrir la cámara")
        return

    print("✅ Sistema activo — presiona Q para salir")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Error leyendo frame")
            break

        # 1. Detectar
        _, detecciones = detector.detectar(frame)

        # 2. Dibujar interfaz sobre frame crudo
        frame_display = interface.dibujar(frame, detecciones)

        # 3. Registrar en base de datos
        for det in detecciones:
            if SOLO_LOG_ERRORES and not det["es_error"]:
                continue
            logger.registrar(
                clase     = det["clase"],
                confianza = det["confianza"],
                frame     = frame   # guarda captura solo si hay detección
            )

        # 4. Mostrar
        interface.mostrar(frame_display, "Proyecto Kaizen — Prueba")

        # 5. Salir con Q
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    interface.cerrar()
    logger.cerrar()
    print("Sistema detenido.")

if __name__ == "__main__":
    main()