from docx import Document
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm
from docx.shared import Pt
from docx.shared import RGBColor
from datetime import datetime
import os
import re

from framework.core import config

class WordReport:
    def __init__(self, tester_name, test_name, platform, device, logo_path=None):
        self.doc = Document()
        self.tester = tester_name
        self.test_name = test_name
        self.test_id = "N/A"
        self.platform = platform
        self.device = device
        self.logo_path = logo_path
        self.status_label_cell = None
        self.status_value_cell = None
        self.test_name_value_cell = None
        self._create_header()

    def _create_header(self):
        # Layout superior con tabla invisible: logo (izquierda) + titulo (derecha)
        top_table = self.doc.add_table(rows=1, cols=2)
        self._remove_table_borders(top_table)

        left_cell = top_table.cell(0, 0)
        if self.logo_path and os.path.exists(self.logo_path):
            logo_paragraph = left_cell.paragraphs[0]
            logo_paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
            logo_paragraph.add_run().add_picture(self.logo_path, width=Cm(3.5))

        right_cell = top_table.cell(0, 1)
        title_paragraph = right_cell.paragraphs[0]
        title_paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT
        title_run = title_paragraph.add_run("REPORTE DE EVIDENCIA DE QA")
        title_run.bold = True
        title_run.font.size = Pt(18)

        self.doc.add_paragraph("")

        # Tabla de datos principal
        table = self.doc.add_table(rows=4, cols=4)
        table.style = 'Table Grid'

        # Fila 1: ID Escenario | Valor ID | Estado (combinado)
        label_id_cell = table.cell(0, 0)
        self._set_cell_text_left(label_id_cell, "ID Escenario")
        self._set_cell_text_left(table.cell(0, 1), str(self.test_id))
        self.status_value_cell = table.cell(0, 2).merge(table.cell(0, 3))
        self._set_cell_text_centered(self.status_value_cell, "ESTADO DE LA PRUEBA: PENDING", size=16)
        self._set_status_run_bold(self.status_value_cell)
        self._shade_cell(self.status_value_cell, "D9D9D9")

        # Fila 2: Nombre de Prueba | valor combinado
        label_test_name_cell = table.cell(1, 0)
        self._set_cell_text_left(label_test_name_cell, "Nombre de Prueba")
        self.test_name_value_cell = table.cell(1, 1).merge(table.cell(1, 3))
        self._set_cell_text_left(self.test_name_value_cell, self.test_name)

        # Fila 3: Dispositivo | self.device | Plataforma | self.platform.upper()
        label_device_cell = table.cell(2, 0)
        self._set_cell_text_left(label_device_cell, "Dispositivo")
        self._set_cell_text_left(table.cell(2, 1), str(self.device))
        label_platform_cell = table.cell(2, 2)
        self._set_cell_text_left(label_platform_cell, "Plataforma")
        self._set_cell_text_left(table.cell(2, 3), str(self.platform).upper())

        # Fila 4: QA Responsable | self.tester | Fecha / Hora | datetime actual
        label_qa_cell = table.cell(3, 0)
        self._set_cell_text_left(label_qa_cell, "QA Responsable")
        self._set_cell_text_left(table.cell(3, 1), str(self.tester))
        label_datetime_cell = table.cell(3, 2)
        self._set_cell_text_left(label_datetime_cell, "Fecha / Hora")
        self._set_cell_text_left(table.cell(3, 3), datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

        # Sombreado solo para celdas de etiqueta
        for label_cell in (
            label_id_cell,
            label_test_name_cell,
            label_device_cell,
            label_platform_cell,
            label_qa_cell,
            label_datetime_cell,
        ):
            self._shade_cell(label_cell, "F2F2F2")

        self.doc.add_paragraph("")

    @staticmethod
    def _remove_table_borders(table):
        tbl_pr = table._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for border_name in ("top", "left", "bottom", "right", "insideH", "insideV"):
            border = OxmlElement(f"w:{border_name}")
            border.set(qn("w:val"), "nil")
            borders.append(border)
        tbl_pr.append(borders)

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

    @staticmethod
    def _set_cell_text_left(cell, text, size=10):
        cell.text = str(text)
        if not cell.paragraphs:
            return
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
        if paragraph.runs:
            paragraph.runs[0].font.size = Pt(size)

    @staticmethod
    def _set_status_run_bold(cell):
        if not cell.paragraphs:
            return
        paragraph = cell.paragraphs[0]
        if paragraph.runs:
            paragraph.runs[0].bold = True

    def set_test_status(self, passed):
        if self.status_value_cell is None:
            return
        if passed:
            self._set_cell_text_centered(self.status_value_cell, "APPROVED", size=16)
            self._set_status_run_bold(self.status_value_cell)
            self._shade_cell(self.status_value_cell, "92D050")
        else:
            self._set_cell_text_centered(self.status_value_cell, "FAILED", size=16)
            self._set_status_run_bold(self.status_value_cell)
            self._shade_cell(self.status_value_cell, "FF0000")

    def set_test_name(self, test_name):
        if self.test_name_value_cell is None:
            return
        value = str(test_name).strip() if test_name is not None else ""
        self._set_cell_text_left(self.test_name_value_cell, value or "Ejecución completa Behave")

    def set_test_id(self, test_id):
        self.test_id = str(test_id).strip() if test_id is not None else "N/A"

    def add_step_evidence(self, description, screenshot_path):
        """Agrega un paso con formato enriquecido y su captura centrada."""
        clean_description = str(description).strip()
        paragraph = self.doc.add_paragraph()

        # Timestamp en gris oscuro y negrita.
        timestamp_run = paragraph.add_run(datetime.now().strftime("[%H:%M:%S]"))
        timestamp_run.bold = True
        timestamp_run.font.size = Pt(11)
        timestamp_run.font.color.rgb = RGBColor(0x59, 0x59, 0x59)

        separator_run = paragraph.add_run(" - ")
        separator_run.font.size = Pt(11)

        # Resalta keyword BDD y deja el resto del texto en formato normal.
        match = re.search(r"\b(GIVEN|WHEN|THEN|AND)\b", clean_description, flags=re.IGNORECASE)
        if match:
            before_text = clean_description[:match.start()]
            keyword_text = clean_description[match.start():match.end()].upper()
            after_text = clean_description[match.end():]

            if before_text:
                before_run = paragraph.add_run(before_text)
                before_run.font.size = Pt(11)

            keyword_run = paragraph.add_run(keyword_text)
            keyword_run.bold = True
            keyword_run.font.size = Pt(11)
            keyword_run.font.color.rgb = RGBColor(0x00, 0x00, 0x8B)

            if after_text:
                after_run = paragraph.add_run(after_text)
                after_run.font.size = Pt(11)
        else:
            description_run = paragraph.add_run(clean_description)
            description_run.font.size = Pt(11)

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

    def add_text_evidence(self, title, content):
        """Agrega evidencia textual (logs/validaciones técnicas) al reporte."""
        self.doc.add_heading(f"Evidencia: {title}", level=2)
        self.doc.add_paragraph(content)
        

    def save_report(self, filename):
        """Guarda el archivo .docx en la carpeta report/"""
        # Aseguramos que la carpeta exista en la ruta del proyecto
        output_dir = config.REPORT_DIR
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        path = os.path.join(output_dir, f"{filename}.docx")
        self.doc.save(path)
        print(f"Reporte generado exitosamente: {path}")