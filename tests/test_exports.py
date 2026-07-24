import pytest
import os
from excel_fpna_model import ExcelFpnaModelBuilder
from pdf_board_exporter import PDFBoardExporter

def test_excel_export_generation():
    builder = ExcelFpnaModelBuilder("reports/test_fpna_model.xlsx")
    path = builder.build_excel_model()
    assert os.path.exists(path)
    assert os.path.getsize(path) > 0

def test_pdf_export_generation():
    exporter = PDFBoardExporter("reports/test_board_summary.pdf")
    path = exporter.generate_board_pdf()
    assert os.path.exists(path)
    assert os.path.getsize(path) > 0
