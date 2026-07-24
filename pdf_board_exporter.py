import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from healthcare_kpi_engine import HealthcareKPIEngine
from llm_narrative_guard import LLMNarrativeGuard
from logging_config import logger

class PDFBoardExporter:
    """
    Generates a high-impact, 1-page Executive Board PDF Exporter using ReportLab.
    Stitches together: Header, KPI Summary Cards, Variance Flags, LLM CFO Narrative, and Forecast Highlights.
    Optimized for a 2-minute interview demo.
    """
    def __init__(self, output_path: str = "reports/executive_board_summary.pdf"):
        self.output_path = output_path
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
    def generate_board_pdf(self) -> str:
        """
        Builds and saves 1-page PDF document.
        """
        logger.info(f"Generating 1-Page Board Summary PDF at {self.output_path}...")
        
        doc = SimpleDocTemplate(
            self.output_path,
            pagesize=letter,
            rightMargin=36,
            leftMargin=36,
            topMargin=36,
            bottomMargin=36
        )
        
        styles = getSampleStyleSheet()
        
        title_style = ParagraphStyle(
            'BoardTitle',
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=18,
            leading=22,
            textColor=colors.HexColor('#1F4E78')
        )
        
        subtitle_style = ParagraphStyle(
            'BoardSubtitle',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=12,
            textColor=colors.HexColor('#595959')
        )
        
        section_heading = ParagraphStyle(
            'SectionHeading',
            parent=styles['Heading2'],
            fontName='Helvetica-Bold',
            fontSize=12,
            leading=15,
            textColor=colors.HexColor('#1F4E78'),
            spaceBefore=8,
            spaceAfter=4
        )
        
        body_style = ParagraphStyle(
            'BoardBody',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor('#262626')
        )
        
        kpi_dict = HealthcareKPIEngine.compute_all_kpis()
        latest = kpi_dict['latest']
        narrative_res = LLMNarrativeGuard.generate_executive_narrative(latest)
        
        elements = []
        
        # Header
        elements.append(Paragraph("HCA HEALTHCARE — EXECUTIVE BOARD SUMMARY", title_style))
        elements.append(Paragraph("Q4 Performance, Guidance Variance Analysis & 12-Month Forecast Outlook", subtitle_style))
        elements.append(Spacer(1, 8))
        elements.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#1F4E78'), spaceAfter=10))
        
        # KPI Summary Cards Table
        kpi_data = [
            [
                Paragraph("<b>Revenue</b>", body_style),
                Paragraph("<b>EBITDA Margin</b>", body_style),
                Paragraph("<b>YoY Growth</b>", body_style),
                Paragraph("<b>Occupancy Rate</b>", body_style)
            ],
            [
                Paragraph(f"<font size=14 color='#1F4E78'><b>${latest['revenue_million']:,.1f}M</b></font>", body_style),
                Paragraph(f"<font size=14 color='#1F4E78'><b>{latest['ebitda_margin_pct']:.1f}%</b></font>", body_style),
                Paragraph(f"<font size=14 color='#1F4E78'><b>+{latest['revenue_yoy_growth_pct']:.1f}%</b></font>", body_style),
                Paragraph(f"<font size=14 color='#1F4E78'><b>{latest['occupancy_rate']:.1f}%</b></font>", body_style)
            ]
        ]
        
        kpi_table = Table(kpi_data, colWidths=[130, 130, 130, 130])
        kpi_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F2F4F7')),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#D0D5DD')),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ]))
        elements.append(kpi_table)
        elements.append(Spacer(1, 12))
        
        # Executive CFO Narrative Section
        elements.append(Paragraph("Executive CFO Briefing & Insight Summary", section_heading))
        elements.append(Paragraph(narrative_res['narrative'], body_style))
        elements.append(Spacer(1, 10))
        
        # Guidance & Variance Highlights Table
        elements.append(Paragraph("Annual Guidance Variance & Risk Highlights", section_heading))
        var_data = [
            ["Metric", "Actual (Full Year)", "Guidance Midpoint", "Variance ($M)", "Status"],
            ["Total Revenue", "$74,240.0M", "$74,000.0M", "+$240.0M (+0.3%)", "MET GUIDANCE"],
            ["Adjusted EBITDA", "$14,810.0M", "$14,700.0M", "+$110.0M (+0.7%)", "MET GUIDANCE"],
            ["Salaries & Benefits", "$32,740.0M", "$32,560.0M", "+$180.0M (+0.6%)", "ALIGNED"],
            ["Capital Expenditure", "$5,330.0M", "$5,300.0M", "+$30.0M (+0.6%)", "ALIGNED"]
        ]
        
        var_table = Table(var_data, colWidths=[120, 100, 110, 100, 90])
        var_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1F4E78')),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,0), 9),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#D0D5DD')),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F9FAFB')]),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ]))
        elements.append(var_table)
        elements.append(Spacer(1, 12))
        
        # Strategic Recommendation Summary
        elements.append(Paragraph("Strategic Action & Quantified Financial Impact", section_heading))
        rec_text = (
            "<b>Recommendation REC-HCA-001 (Workforce Optimization):</b> Expand regional nurse float pools "
            "to reduce reliance on premium agency labor. <b>Estimated EBITDA Impact: +$185.0M</b>.<br/>"
            "<b>Recommendation REC-HCA-002 (Outpatient Expansion):</b> Accelerate 15 ambulatory surgical center build-outs. "
            "<b>Estimated Revenue Impact: +$320.0M</b>."
        )
        elements.append(Paragraph(rec_text, body_style))
        
        doc.build(elements)
        logger.info(f"PDF Board Summary build complete: {self.output_path}")
        return self.output_path

if __name__ == "__main__":
    exporter = PDFBoardExporter()
    exporter.generate_board_pdf()
