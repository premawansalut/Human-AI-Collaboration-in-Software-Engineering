# report_generator.py
"""
Generates a styled Excel report for student markings using Pandas and OpenPyXL.
Includes a Summary dashboard sheet and a detailed Student Marks sheet.
"""
import os
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Ensure outputs folder exists
OUTPUTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUTS_DIR, exist_ok=True)

def generate_excel_report(results_df, filename="marked_results.xlsx"):
    """
    Creates a styled multi-sheet Excel spreadsheet from marking results.
    Sheet 1: Summary (KPI cards & level distribution table)
    Sheet 2: Student Marks (detailed mark breakdown)
    """
    output_path = os.path.join(OUTPUTS_DIR, filename)
    
    # 1. Clean Data for Excel Export (remove complex objects like test details)
    export_df = results_df.copy()
    if "T1 Test Details" in export_df.columns:
        export_df = export_df.drop(columns=["T1 Test Details"])
    if "T2 Test Details" in export_df.columns:
        export_df = export_df.drop(columns=["T2 Test Details"])
        
    # Reorder columns for clean presentation in Student Marks sheet
    ordered_cols = [
        "Student Name", "Student ID", "Role", "Experience", "AI Used Before", "AI Assistant Used",
        "T1 Completion Mark (5)", "T1 Behaviour Mark (8)", "T1 Testing Mark (5)", 
        "T1 Time Mark (5)", "T1 Experience Mark (7)", "T1 Correctness Score", 
        "T1 Readability Score", "T1 Maintainability Score", "T1 Code Quality Mark (15)", "T1 Total Mark (45)",
        "T2 Completion Mark (5)", "T2 Behaviour Mark (8)", "T2 Testing Mark (5)", 
        "T2 Time Mark (5)", "T2 Experience Mark (7)", "T2 Correctness Score", 
        "T2 Readability Score", "T2 Maintainability Score", "T2 Code Quality Mark (15)", "T2 Total Mark (45)",
        "Overall Feedback Mark (10)", "Final Mark", "Collaboration Level", "T1 Code", "T2 Code"
    ]
    
    # Only keep columns that exist in export_df and reorder
    present_cols = [c for c in ordered_cols if c in export_df.columns]
    remaining_cols = [c for c in export_df.columns if c not in present_cols]
    export_df = export_df[present_cols + remaining_cols]

    # Create Workbook
    wb = Workbook()
    
    # --- SHEET 1: SUMMARY ---
    ws_summary = wb.active
    ws_summary.title = "Summary Dashboard"
    ws_summary.views.sheetView[0].showGridLines = True
    
    # Colors
    navy_fill = PatternFill(start_color="1B365D", end_color="1B365D", fill_type="solid")
    gold_fill = PatternFill(start_color="D9A441", end_color="D9A441", fill_type="solid")
    light_blue_fill = PatternFill(start_color="F2F4F7", end_color="F2F4F7", fill_type="solid")
    border_fill = PatternFill(start_color="D2D7DF", end_color="D2D7DF", fill_type="solid")
    
    # Styles
    title_font = Font(name="Segoe UI", size=16, bold=True, color="FFFFFF")
    subtitle_font = Font(name="Segoe UI", size=11, italic=True, color="E0E6ED")
    header_font = Font(name="Segoe UI", size=11, bold=True, color="1B365D")
    table_header_font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    normal_font = Font(name="Segoe UI", size=11)
    bold_font = Font(name="Segoe UI", size=11, bold=True)
    card_title_font = Font(name="Segoe UI", size=9, bold=True, color="7F8C8D")
    card_value_font = Font(name="Segoe UI", size=18, bold=True, color="1B365D")
    
    thin_border = Border(
        left=Side(style='thin', color='BDC3C7'),
        right=Side(style='thin', color='BDC3C7'),
        top=Side(style='thin', color='BDC3C7'),
        bottom=Side(style='thin', color='BDC3C7')
    )
    
    # Header Banner
    ws_summary.merge_cells("A1:G1")
    ws_summary["A1"] = "Human-AI Programming Collaboration Marking System"
    ws_summary["A1"].font = title_font
    ws_summary["A1"].fill = navy_fill
    ws_summary["A1"].alignment = Alignment(horizontal="center", vertical="center")
    
    ws_summary.merge_cells("A2:G2")
    ws_summary["A2"] = "Summary & Analytics Dashboard"
    ws_summary["A2"].font = subtitle_font
    ws_summary["A2"].fill = navy_fill
    ws_summary["A2"].alignment = Alignment(horizontal="center", vertical="center")
    
    ws_summary.row_dimensions[1].height = 30
    ws_summary.row_dimensions[2].height = 20
    
    # KPI Calculations
    num_students = len(results_df)
    avg_final = results_df["Final Mark"].mean() if num_students > 0 else 0
    max_final = results_df["Final Mark"].max() if num_students > 0 else 0
    min_final = results_df["Final Mark"].min() if num_students > 0 else 0
    
    # Level distribution counts
    collab_counts = results_df["Collaboration Level"].value_counts()
    high_count = collab_counts.get("High", 0)
    med_count = collab_counts.get("Medium", 0)
    low_count = collab_counts.get("Low", 0)
    
    # Draw KPI Cards (Row 4 to 6)
    kpi_definitions = [
        {"col": "B", "title": "Total Students", "val": num_students, "fmt": "0"},
        {"col": "C", "title": "Average Mark", "val": avg_final, "fmt": "0.0"},
        {"col": "D", "title": "Highest Mark", "val": max_final, "fmt": "0.0"},
        {"col": "E", "title": "Lowest Mark", "val": min_final, "fmt": "0.0"}
    ]
    
    for kpi in kpi_definitions:
        c = kpi["col"]
        # Card title
        ws_summary[f"{c}4"] = kpi["title"].upper()
        ws_summary[f"{c}4"].font = card_title_font
        ws_summary[f"{c}4"].alignment = Alignment(horizontal="center", vertical="center")
        ws_summary[f"{c}4"].fill = light_blue_fill
        ws_summary[f"{c}4"].border = thin_border
        
        # Card value
        ws_summary[f"{c}5"] = kpi["val"]
        ws_summary[f"{c}5"].font = card_value_font
        ws_summary[f"{c}5"].alignment = Alignment(horizontal="center", vertical="center")
        ws_summary[f"{c}5"].fill = light_blue_fill
        ws_summary[f"{c}5"].border = thin_border
        ws_summary[f"{c}5"].number_format = kpi["fmt"]
        
    ws_summary.row_dimensions[4].height = 18
    ws_summary.row_dimensions[5].height = 32
    
    # Table 1: Collaboration Level Distribution
    ws_summary["B8"] = "Collaboration Level"
    ws_summary["B8"].font = table_header_font
    ws_summary["B8"].fill = navy_fill
    ws_summary["B8"].alignment = Alignment(horizontal="center")
    ws_summary["B8"].border = thin_border
    
    ws_summary["C8"] = "Student Count"
    ws_summary["C8"].font = table_header_font
    ws_summary["C8"].fill = navy_fill
    ws_summary["C8"].alignment = Alignment(horizontal="center")
    ws_summary["C8"].border = thin_border
    
    ws_summary["D8"] = "Percentage"
    ws_summary["D8"].font = table_header_font
    ws_summary["D8"].fill = navy_fill
    ws_summary["D8"].alignment = Alignment(horizontal="center")
    ws_summary["D8"].border = thin_border
    
    levels = [
        ("High (>=80)", high_count),
        ("Medium (50-79)", med_count),
        ("Low (<50)", low_count)
    ]
    
    row_idx = 9
    for lvl, count in levels:
        ws_summary[f"B{row_idx}"] = lvl
        ws_summary[f"B{row_idx}"].font = normal_font
        ws_summary[f"B{row_idx}"].border = thin_border
        
        ws_summary[f"C{row_idx}"] = count
        ws_summary[f"C{row_idx}"].font = normal_font
        ws_summary[f"C{row_idx}"].alignment = Alignment(horizontal="right")
        ws_summary[f"C{row_idx}"].border = thin_border
        ws_summary[f"C{row_idx}"].number_format = "0"
        
        pct = (count / num_students) if num_students > 0 else 0
        ws_summary[f"D{row_idx}"] = pct
        ws_summary[f"D{row_idx}"].font = normal_font
        ws_summary[f"D{row_idx}"].alignment = Alignment(horizontal="right")
        ws_summary[f"D{row_idx}"].border = thin_border
        ws_summary[f"D{row_idx}"].number_format = "0.0%"
        
        row_idx += 1
        
    # Table 1 Total
    ws_summary[f"B{row_idx}"] = "Total"
    ws_summary[f"B{row_idx}"].font = bold_font
    ws_summary[f"B{row_idx}"].border = thin_border
    
    ws_summary[f"C{row_idx}"] = num_students
    ws_summary[f"C{row_idx}"].font = bold_font
    ws_summary[f"C{row_idx}"].alignment = Alignment(horizontal="right")
    ws_summary[f"C{row_idx}"].border = thin_border
    
    ws_summary[f"D{row_idx}"] = 1.0
    ws_summary[f"D{row_idx}"].font = bold_font
    ws_summary[f"D{row_idx}"].alignment = Alignment(horizontal="right")
    ws_summary[f"D{row_idx}"].border = thin_border
    ws_summary[f"D{row_idx}"].number_format = "0.0%"
    
    # Table 2: Topic Averages (Task 1 vs Task 2)
    ws_summary["B14"] = "Evaluation Sub-Metric"
    ws_summary["B14"].font = table_header_font
    ws_summary["B14"].fill = navy_fill
    ws_summary["B14"].border = thin_border
    
    ws_summary["C14"] = "Task 1 Avg (Max 45)"
    ws_summary["C14"].font = table_header_font
    ws_summary["C14"].fill = navy_fill
    ws_summary["C14"].alignment = Alignment(horizontal="center")
    ws_summary["C14"].border = thin_border
    
    ws_summary["D14"] = "Task 2 Avg (Max 45)"
    ws_summary["D14"].font = table_header_font
    ws_summary["D14"].fill = navy_fill
    ws_summary["D14"].alignment = Alignment(horizontal="center")
    ws_summary["D14"].border = thin_border
    
    metrics = [
        ("Completion Mark (Max 5)", "T1 Completion Mark (5)", "T2 Completion Mark (5)"),
        ("Behaviour Mark (Max 8)", "T1 Behaviour Mark (8)", "T2 Behaviour Mark (8)"),
        ("Testing Mark (Max 5)", "T1 Testing Mark (5)", "T2 Testing Mark (5)"),
        ("Time Mark (Max 5)", "T1 Time Mark (5)", "T2 Time Mark (5)"),
        ("Experience Mark (Max 7)", "T1 Experience Mark (7)", "T2 Experience Mark (7)"),
        ("Code Quality Mark (Max 15)", "T1 Code Quality Mark (15)", "T2 Code Quality Mark (15)"),
        ("Overall Task Total (Max 45)", "T1 Total Mark (45)", "T2 Total Mark (45)")
    ]
    
    metrics_row = 15
    for title, col1, col2 in metrics:
        ws_summary[f"B{metrics_row}"] = title
        ws_summary[f"B{metrics_row}"].font = bold_font if "Total" in title else normal_font
        ws_summary[f"B{metrics_row}"].border = thin_border
        
        avg1 = results_df[col1].mean() if num_students > 0 else 0
        ws_summary[f"C{metrics_row}"] = avg1
        ws_summary[f"C{metrics_row}"].font = bold_font if "Total" in title else normal_font
        ws_summary[f"C{metrics_row}"].alignment = Alignment(horizontal="right")
        ws_summary[f"C{metrics_row}"].border = thin_border
        ws_summary[f"C{metrics_row}"].number_format = "0.0"
        
        avg2 = results_df[col2].mean() if num_students > 0 else 0
        ws_summary[f"D{metrics_row}"] = avg2
        ws_summary[f"D{metrics_row}"].font = bold_font if "Total" in title else normal_font
        ws_summary[f"D{metrics_row}"].alignment = Alignment(horizontal="right")
        ws_summary[f"D{metrics_row}"].border = thin_border
        ws_summary[f"D{metrics_row}"].number_format = "0.0"
        
        metrics_row += 1

    # Adjust widths for summary sheet
    for col in ws_summary.columns:
        max_len = max(len(str(cell.value or '')) for cell in col)
        col_letter = get_column_letter(col[0].column)
        ws_summary.column_dimensions[col_letter].width = max(max_len + 3, 12)
    ws_summary.column_dimensions['A'].width = 4
    ws_summary.column_dimensions['B'].width = 30
    
    # --- SHEET 2: STUDENT MARKS ---
    ws_marks = wb.create_sheet(title="Student Marks")
    ws_marks.views.sheetView[0].showGridLines = True
    
    # Write Table Headers
    for c_idx, col_name in enumerate(export_df.columns, 1):
        cell = ws_marks.cell(row=1, column=c_idx, value=col_name)
        cell.font = table_header_font
        cell.fill = navy_fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
        
    ws_marks.row_dimensions[1].height = 28
    
    # Write Student Rows
    for r_idx, row in export_df.iterrows():
        excel_row = r_idx + 2
        for c_idx, col_name in enumerate(export_df.columns, 1):
            val = row[col_name]
            cell = ws_marks.cell(row=excel_row, column=c_idx, value=val)
            cell.font = normal_font
            cell.border = thin_border
            
            # Alignments & Formatting
            if isinstance(val, (int, float)):
                cell.alignment = Alignment(horizontal="right")
                # Format score values
                if "Mark" in col_name or "Score" in col_name or "Rate" in col_name:
                    cell.number_format = "0.0"
            elif col_name == "Collaboration Level":
                cell.alignment = Alignment(horizontal="center")
                # Highlight Collaboration Level
                if val == "High":
                    cell.fill = PatternFill(start_color="E2F0D9", end_color="E2F0D9", fill_type="solid")  # soft green
                    cell.font = Font(name="Segoe UI", size=11, bold=True, color="385723")
                elif val == "Medium":
                    cell.fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")  # soft orange
                    cell.font = Font(name="Segoe UI", size=11, bold=True, color="7F6000")
                else:
                    cell.fill = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")  # soft red
                    cell.font = Font(name="Segoe UI", size=11, bold=True, color="C65911")
            elif col_name in {"T1 Code", "T2 Code"}:
                cell.alignment = Alignment(horizontal="left", vertical="top")
                # Don't let huge code fields break the row layout
                cell.font = Font(name="Consolas", size=9)
            else:
                cell.alignment = Alignment(horizontal="left")
                
        ws_marks.row_dimensions[excel_row].height = 22

    # Auto-adjust column widths for Marks sheet
    for col in ws_marks.columns:
        col_letter = get_column_letter(col[0].column)
        col_name = str(col[0].value)
        # Skip Code columns for auto width to keep them readable without spreading out too far
        if col_name in {"T1 Code", "T2 Code"}:
            ws_marks.column_dimensions[col_letter].width = 30
            continue
            
        max_len = 0
        for cell in col:
            val_str = str(cell.value or '')
            if cell.row > 1 and len(val_str) > 25:
                val_str = val_str[:25] # cap at 25 for spacing
            max_len = max(max_len, len(val_str))
            
        ws_marks.column_dimensions[col_letter].width = max(max_len + 3, 10)
        
    # Save file
    wb.save(output_path)
    return output_path
