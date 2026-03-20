from docx import Document
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm
from docx.shared import Inches
from docx.shared import Pt
from datetime import datetime
import os

class WordReport:
    def __init__(self, tester_name, test_name, platform, device, logo_path=None):
        self.doc = Document()
        self.tester = tester_name
        self.test_name = test_name
        self.platform = platform
        self.device = device
        self.logo_path = logo_path
        self.status_label_cell = None
        self.status_value_cell = None
        self.test_name_value_cell = None
        self._create_header()

    def _create_header(self):
        # Logo superior derecho para dar identidad visual al reporte.
        if self.logo_path and os.path.exists(self.logo_path):
            logo_paragraph = self.doc.add_paragraph()
            logo_paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT
            logo_paragraph.add_run().add_picture(self.logo_path, width=Inches(1.2))

        # Tabla de cabecera (formato solicitado)
        table = self.doc.add_table(rows=3, cols=5)
        table.style = 'Table Grid'

        # Fila 1
        table.cell(0, 0).text = "Dispositivo"
        table.cell(0, 1).text = self.device
        self.status_label_cell = table.cell(0, 2).merge(table.cell(0, 3))
        self.status_label_cell.text = "Estado de la Prueba"

        # Fila 2
        table.cell(1, 0).merge(table.cell(1, 1)).text = "Nombre de la prueba"
        self.test_name_value_cell = table.cell(1, 2).merge(table.cell(1, 3))
        self.test_name_value_cell.text = self.test_name

        # Fila 3
        table.cell(2, 0).text = "Plataforma"
        table.cell(2, 1).text = self.platform.capitalize()
        table.cell(2, 2).text = "Fecha de ejecución"
        table.cell(2, 3).merge(table.cell(2, 4)).text = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        # Estado visual (columna derecha abarcando dos filas)
        self.status_value_cell = table.cell(0, 4).merge(table.cell(1, 4))
        self._set_cell_text_centered(self.status_value_cell, "PENDING", size=16)
        self._shade_cell(self.status_value_cell, "BFBFBF")

        # Formato base de texto
        for row in table.rows:
            for cell in row.cells:
                self._set_cell_font_size(cell, 13)

        self.doc.add_paragraph("")
        self.doc.add_paragraph("=" * 70)

    @staticmethod
    def _shade_cell(cell, fill_color):
        tc_pr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), fill_color)
        tc_pr.append(shd)

    @staticmethod
    def _set_cell_font_size(cell, size):
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(size)

    @staticmethod
    def _set_cell_text_centered(cell, text, size=13):
        cell.text = text
        if not cell.paragraphs:
            return
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        if paragraph.runs:
            paragraph.runs[0].font.size = Pt(size)

    def set_test_status(self, passed):
        if self.status_value_cell is None:
            return
        if passed:
            self._set_cell_text_centered(self.status_value_cell, "APROVED", size=18)
            self._shade_cell(self.status_value_cell, "32FF00")
        else:
            self._set_cell_text_centered(self.status_value_cell, "FALLIED", size=18)
            self._shade_cell(self.status_value_cell, "FF0000")

    def set_test_name(self, test_name):
        if self.test_name_value_cell is None:
            return
        value = str(test_name).strip() if test_name is not None else ""
        self.test_name_value_cell.text = value or "Ejecución completa Behave"

    def add_step_evidence(self, description, screenshot_path):
        """Agrega una descripción del paso y su respectiva captura de pantalla"""
        self.doc.add_heading(f"Paso: {description}", level=2)
        
        if os.path.exists(screenshot_path):
            image_paragraph = self.doc.add_paragraph()
            image_paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            image_paragraph.add_run().add_picture(
                screenshot_path,
                width=Cm(4.68),
                height=Cm(10.39)
            )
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