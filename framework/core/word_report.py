from docx import Document
from docx.shared import Inches
from datetime import datetime
import os

class WordReport:
    def __init__(self, tester_name, test_name, platform, device):
        self.doc = Document()
        self.tester = tester_name
        self.test_name = test_name
        self.platform = platform
        self.device = device
        self._create_header()

    def _create_header(self):
        # Título principal
        self.doc.add_heading('Reporte de Evidencia de Automatización', 0)
        
        # Tabla de información general
        table = self.doc.add_table(rows=4, cols=2)
        table.style = 'Table Grid'
        
        table.cell(0, 0).text = "QA Responsable:"
        table.cell(0, 1).text = self.tester
        
        table.cell(1, 0).text = "Escenario de Prueba:"
        table.cell(1, 1).text = self.test_name
        
        table.cell(2, 0).text = "Plataforma / Dispositivo:"
        table.cell(2, 1).text = f"{self.platform.upper()} - {self.device}"
        
        table.cell(3, 0).text = "Fecha de Ejecución:"
        table.cell(3, 1).text = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        self.doc.add_paragraph("\n" + "="*50 + "\n")

    def add_step_evidence(self, description, screenshot_path):
        """Agrega una descripción del paso y su respectiva captura de pantalla"""
        self.doc.add_heading(f"Paso: {description}", level=2)
        
        if os.path.exists(screenshot_path):
            self.doc.add_picture(screenshot_path, width=Inches(3.0))
        else:
            self.doc.add_paragraph(f"⚠️ Error: No se encontró la captura en {screenshot_path}")
            
        self.doc.add_paragraph("-" * 30)

    def add_text_evidence(self, title, content):
        """Agrega evidencia textual (logs/validaciones técnicas) al reporte."""
        self.doc.add_heading(f"Evidencia: {title}", level=2)
        self.doc.add_paragraph(content)
        self.doc.add_paragraph("-" * 30)

    def save_report(self, filename):
        """Guarda el archivo .docx en la carpeta report/"""
        # Aseguramos que la carpeta exista
        output_dir = "report"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        path = os.path.join(output_dir, f"{filename}.docx")
        self.doc.save(path)
        print(f"Reporte generado exitosamente: {path}")