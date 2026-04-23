import os
from ultralytics import YOLO

# Ruta al modelo ONNX relativa a este archivo
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'models', 'best.onnx')

class Detector:
    def __init__(self, model_path: str = MODEL_PATH, confidence: float = 0.5):
        self.model = YOLO(model_path)
        self.confidence = confidence
        self.clases = self.model.names  # {0: 'correcto', 1: 'incorrecto'}
        print(f"✅ Modelo cargado: {model_path}")
        print(f"   Clases: {self.clases}")

    def detectar(self, frame):
        resultados = self.model(frame, verbose=False, conf=self.confidence)
        detecciones = []

        for result in resultados:
            for box in result.boxes:
                clase_id     = int(box.cls[0])
                clase_nombre = self.clases[clase_id]
                confianza    = float(box.conf[0])
                coordenadas  = box.xyxy[0].tolist()  # [x1, y1, x2, y2]

                detecciones.append({
                    "clase":       clase_nombre,
                    "confianza":   confianza,
                    "coordenadas": coordenadas,
                    "es_error":    clase_nombre == "incorrecto"
                })

        frame_anotado = resultados[0].plot()
        return frame_anotado, detecciones