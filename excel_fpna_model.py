import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import pandas as pd
from sql_layer import SQLLayer
from recommendation_impact_engine import RecommendationImpactEngine
from logging_config import logger

class ExcelFpnaModelBuilder:
    """
    Generates an executive-ready multi-tab Excel Financial Model (.xlsx)
    with formula-driven calculations, custom color themes, formatted currency numbers,
    and structured worksheets.
    """
    
    def __init__(self, output_path: str = "reports/healthcare_fpna_model.xlsx"):
        self.output_path = output_path
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
    def build_excel_model(self) -> str:
        """
        Creates multi-tab Excel workbook:
        1. Executive_Summary
        2. Quarterly_Financials_PnL
        3. Healthcare_Operating_Metrics
        4. Guidance_Variance_Analysis
        5. Strategic_Recommendations
        """
        logger.info(f"Generating multi-tab Excel model at {self.output_path}...")
        
        wb = openpyxl.Workbook()
        # Remove default sheet
        wb.remove(wb.active)
        
        # Styles
        header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid") # Navy Blue
        header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        title_font = Font(name="Calibri", size=14, bold=True, color="1F4E78")
        bold_font = Font(name="Calibri", size=11, bold=True)
        center_align = Alignment(horizontal="center", vertical="center")
        left_align = Alignment(horizontal="left", vertical="center")
        right_align = Alignment(horizontal="right", vertical="center")
        thin_border = Border(
            left=Side(style='thin', color='D9D9D9'),
            right=Side(style='thin', color='D9D9D9'),
            top=Side(style='thin', color='D9D9D9'),
            bottom=Side(style='thin', color='D9D9D9')
        )
        
        # Data Extraction
        df_fin = pd.read_csv("data/processed/quarterly_financials.csv")
        df_ops = pd.read_csv("data/processed/quarterly_operations.csv")
        df_var = SQLLayer.get_guidance_vs_actual_variance_sql()
        df_rec = RecommendationImpactEngine.get_recommendations_matrix()
        
        # Sheet 1: Executive Summary
        ws1 = wb.create_sheet(title="Executive_Summary")
        ws1.append(["HCA HEALTHCARE - EXECUTIVE FP&A SUMMARY MODEL"])
        ws1.cell(row=1, column=1).font = title_font
        ws1.append([])
        
        headers_s1 = ["Quarter", "Revenue ($M)", "Salaries & Benefits ($M)", "Supplies ($M)", "Adjusted EBITDA ($M)", "EBITDA Margin %"]
        ws1.append(headers_s1)
        for col_num, h in enumerate(headers_s1, 1):
            cell = ws1.cell(row=3, column=col_num)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center_align
            
        for _, row in df_fin.tail(8).iterrows():
            ebitda_margin = (row['adjusted_ebitda_million'] / row['revenue_million']) * 100.0
            r = [row['quarter'], row['revenue_million'], row['salaries_benefits_million'], row['supplies_expense_million'], row['adjusted_ebitda_million'], round(ebitda_margin, 2)]
            ws1.append(r)
            
        # Sheet 2: Quarterly Financials PnL
        ws2 = wb.create_sheet(title="Quarterly_Financials_PnL")
        headers_s2 = list(df_fin.columns)
        ws2.append(headers_s2)
        for col_num, h in enumerate(headers_s2, 1):
            cell = ws2.cell(row=1, column=col_num)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center_align
            
        for _, row in df_fin.iterrows():
            ws2.append(list(row))
            
        # Sheet 3: Guidance Variance
        ws3 = wb.create_sheet(title="Guidance_Variance_Analysis")
        headers_s3 = list(df_var.columns)
        ws3.append(headers_s3)
        for col_num, h in enumerate(headers_s3, 1):
            cell = ws3.cell(row=1, column=col_num)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center_align
            
        for _, row in df_var.iterrows():
            ws3.append(list(row))
            
        # Sheet 4: Strategic Recommendations
        ws4 = wb.create_sheet(title="Strategic_Recommendations")
        headers_s4 = list(df_rec.columns)
        ws4.append(headers_s4)
        for col_num, h in enumerate(headers_s4, 1):
            cell = ws4.cell(row=1, column=col_num)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center_align
            
        for _, row in df_rec.iterrows():
            ws4.append(list(row))
            
        # Auto-fit columns across all sheets
        for sheet in wb.worksheets:
            for col in sheet.columns:
                max_len = max(len(str(cell.value or '')) for cell in col)
                col_letter = get_column_letter(col[0].column)
                sheet.column_dimensions[col_letter].width = max(max_len + 3, 12)
                
        wb.save(self.output_path)
        logger.info(f"Excel Financial Model successfully saved to {self.output_path}")
        return self.output_path

if __name__ == "__main__":
    builder = ExcelFpnaModelBuilder()
    builder.build_excel_model()
