from ultralytics import YOLO

class Detector:
    def __init__(self, model_path: str, confidence: float = 0.5):
        self.model = YOLO(model_path)
        self.confidence = confidence

    def detectar(self, frame):
        resultados = self.model(frame, verbose=False, conf=self.confidence)
        detecciones = []

        for result in resultados:
            for box in result.boxes:
                clase_id = int(box.cls[0])
                clase_nombre = self.model.names[clase_id]
                confianza = float(box.conf[0])
                coordenadas = box.xyxy[0].tolist()  # [x1, y1, x2, y2]

                detecciones.append({
                    "clase": clase_nombre,
                    "confianza": confianza,
                    "coordenadas": coordenadas
                })

        frame_anotado = resultados[0].plot()
        return frame_anotado, detecciones