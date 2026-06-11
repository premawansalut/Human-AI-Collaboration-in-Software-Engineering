# marker.py
"""
Scoring logic for the Human-AI Programming Collaboration Auto-Marking System.
Evaluates student survey answers and code quality metrics to output a final score and collaboration label.
"""
import pandas as pd
from config import assign_collaboration_level, TASK1_MAX_MARKS, TASK2_MAX_MARKS
from code_tester import test_task_code
from code_quality import calculate_readability_score, calculate_maintainability_score

def mark_single_student(row, idx):
    """
    Calculates marks for a single student row.
    Returns a dict with detailed score breakdown and test details.
    """
    student_name = row.get("student_name") or f"Student {idx + 1}"
    student_id = row.get("student_id") or f"ID-{1000 + idx}"
    
    # --- TASK 1 ---
    t1_code = str(row.get("t1_code") or "").strip()
    t1_correctness, t1_pass_rate, t1_test_details = test_task_code(t1_code, task_number=1)
    t1_readability = calculate_readability_score(t1_code)
    t1_maintainability = calculate_maintainability_score(t1_code)
    t1_cq_mark = round(t1_correctness + t1_readability + t1_maintainability, 2)
    t1_final_mark = round(min(t1_cq_mark, TASK1_MAX_MARKS), 2)
    
    # --- TASK 2 ---
    t2_code = str(row.get("t2_code") or "").strip()
    t2_correctness, t2_pass_rate, t2_test_details = test_task_code(t2_code, task_number=2)
    t2_readability = calculate_readability_score(t2_code)
    t2_maintainability = calculate_maintainability_score(t2_code)
    t2_cq_mark = round(t2_correctness + t2_readability + t2_maintainability, 2)
    t2_final_mark = round(min(t2_cq_mark, TASK2_MAX_MARKS), 2)
        
    # --- FINAL MARKS ---
    final_mark = round(t1_final_mark + t2_final_mark, 2)
    collaboration_level = assign_collaboration_level(final_mark)
    
    # Build complete record
    record = {
        "Student Name": student_name,
        "Student ID": student_id,
        "Role": row.get("student_role"),
        "Experience": row.get("student_exp"),
        "AI Used Before": row.get("student_ai_before"),
        "AI Assistant Used": row.get("student_ai_tool"),
        
        # Task 1 breakdown
        "T1 Code": t1_code,
        "T1 Correctness Mark (30)": t1_correctness,
        "T1 Readability Mark (10)": t1_readability,
        "T1 Maintainability Mark (10)": t1_maintainability,
        "T1 Code Quality Mark (50)": t1_cq_mark,
        "T1 Total Mark (50)": t1_final_mark,
        "T1 Pass Rate": t1_pass_rate,
        "T1 Test Details": t1_test_details,
        
        # Task 2 breakdown
        "T2 Code": t2_code,
        "T2 Correctness Mark (30)": t2_correctness,
        "T2 Readability Mark (10)": t2_readability,
        "T2 Maintainability Mark (10)": t2_maintainability,
        "T2 Code Quality Mark (50)": t2_cq_mark,
        "T2 Total Mark (50)": t2_final_mark,
        "T2 Pass Rate": t2_pass_rate,
        "T2 Test Details": t2_test_details,
        
        # Overall
        "Final Mark": final_mark,
        "Collaboration Level": collaboration_level
    }
    
    return record

def mark_all_students(df):
    """
    Iterates over all student survey responses, grades them,
    and returns a summary DataFrame of results.
    """
    records = []
    for idx, row in df.iterrows():
        record = mark_single_student(row, idx)
        records.append(record)
        
    return pd.DataFrame(records)
