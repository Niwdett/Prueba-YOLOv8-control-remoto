import cv2

COLORES = {
    "correcto": (0, 255, 0),    # Verde
    "incorrecto": (0, 0, 255),  # Rojo
    "default": (255, 255, 0)    # Amarillo
}

class Interface:
    def __init__(self, ancho: int = 640, alto: int = 480):
        self.ancho = ancho
        self.alto = alto

    def _get_color(self, clase: str):
        clase_lower = clase.lower()
        if "correcto" in clase_lower and "in" not in clase_lower:
            return COLORES["correcto"]
        elif "incorrecto" in clase_lower:
            return COLORES["incorrecto"]
        return COLORES["default"]

    def dibujar(self, frame, detecciones: list):
        overlay = frame.copy()

        if not detecciones:
            cv2.putText(overlay, "Sin deteccion", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (200, 200, 200), 2)
            return overlay

        for det in detecciones:
            clase = det["clase"]
            confianza = det["confianza"]
            x1, y1, x2, y2 = [int(c) for c in det["coordenadas"]]
            color = self._get_color(clase)

            # Caja de detección
            cv2.rectangle(overlay, (x1, y1), (x2, y2), color, 3)

            # Etiqueta con clase y confianza
            etiqueta = f"{clase}: {confianza:.0%}"
            cv2.rectangle(overlay, (x1, y1 - 30), (x1 + len(etiqueta) * 13, y1), color, -1)
            cv2.putText(overlay, etiqueta, (x1, y1 - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

            # Banner superior con estado
            estado = "✔ CORRECTO" if "correcto" in clase.lower() and "in" not in clase.lower() else "✘ INCORRECTO"
            color_banner = self._get_color(clase)
            cv2.rectangle(overlay, (0, 0), (self.ancho, 60), color_banner, -1)
            cv2.putText(overlay, estado, (20, 42),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)

        return overlay

    def mostrar(self, frame, nombre_ventana: str = "Proyecto Kaizen"):
        cv2.imshow(nombre_ventana, frame)

    def cerrar(self):
        cv2.destroyAllWindows()