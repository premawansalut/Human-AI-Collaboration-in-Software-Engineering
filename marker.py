# marker.py
"""
Scoring logic for the Human-AI Programming Collaboration Auto-Marking System.
Evaluates student survey answers and code quality metrics to output a final score and collaboration label.
"""
import pandas as pd
import numpy as np
from config import (
    COMPLETION_SCORING, PROMPT_REFINEMENT_SCORING, AI_USAGE_SCORING,
    TESTING_RUNS_SCORING, calculate_time_score, calculate_experience_score,
    assign_collaboration_level, TASK1_MAX_MARKS, TASK2_MAX_MARKS,
    OVERALL_FEEDBACK_MAX_MARKS
)
from code_tester import test_task_code
from code_quality import calculate_readability_score, calculate_maintainability_score

def normalize_completion(val):
    """Maps a completion survey answer to a score out of 5."""
    if pd.isna(val):
        return 0.0
    s_val = str(val).strip().lower()
    if "yes" in s_val:
        return COMPLETION_SCORING["yes"]
    elif "partially" in s_val or "partial" in s_val:
        return COMPLETION_SCORING["partially"]
    else:
        return COMPLETION_SCORING["no"]

def normalize_refinement(val):
    """Maps a prompt refinement survey answer to a score out of 3."""
    if pd.isna(val):
        return 1.0
    s_val = str(val).strip().lower()
    if "yes" in s_val:
        return PROMPT_REFINEMENT_SCORING["yes"]
    else:
        return PROMPT_REFINEMENT_SCORING["no"]

def normalize_ai_usage(val):
    """Maps an AI usage survey answer to a score out of 5."""
    if pd.isna(val):
        return 3.0  # Default to moderate
    s_val = str(val).strip().lower()
    
    if "modify" in s_val or "modified" in s_val:
        return AI_USAGE_SCORING["modified before using"]
    elif "directly" in s_val or "used directly" in s_val or "copied" in s_val:
        return AI_USAGE_SCORING["used directly"]
    elif "reject" in s_val or "own" in s_val or "wrote my own" in s_val:
        return AI_USAGE_SCORING["rejected and wrote my own answer"]
    elif "could not" in s_val or "unable" in s_val or "cannot" in s_val:
        return AI_USAGE_SCORING["could not use the ai answer"]
    else:
        # Fallback keyword checking
        for key, score in AI_USAGE_SCORING.items():
            if key in s_val:
                return score
        return 3.0  # Default fallback score

def normalize_test_runs(val):
    """Maps test runs survey answer to a score out of 5."""
    if pd.isna(val):
        return 0.0
    s_val = str(val).strip().lower()
    
    # Try parsing as raw digit
    digits = [int(s) for s in s_val.split() if s.isdigit()]
    if digits:
        count = digits[0]
        if count >= 3:
            return 5.0
        elif count == 2:
            return 4.0
        elif count == 1:
            return 2.0
        else:
            return 0.0
            
    # String mapping fallback
    if "3" in s_val or "more" in s_val or "plus" in s_val:
        return TESTING_RUNS_SCORING["3 or more"]
    elif "2" in s_val:
        return TESTING_RUNS_SCORING["2"]
    elif "1" in s_val:
        return TESTING_RUNS_SCORING["1"]
    else:
        return TESTING_RUNS_SCORING["0"]

def mark_single_student(row, idx):
    """
    Calculates marks for a single student row.
    Returns a dict with detailed score breakdown and test details.
    """
    student_name = row.get("student_name") or f"Student {idx + 1}"
    student_id = row.get("student_id") or f"ID-{1000 + idx}"
    
    # --- TASK 1 ---
    t1_code = str(row.get("t1_code") or "").strip()
    # Code quality and correctness checks
    t1_correctness, t1_pass_rate, t1_test_details = test_task_code(t1_code, task_number=1)
    t1_readability = calculate_readability_score(t1_code)
    t1_maintainability = calculate_maintainability_score(t1_code)
    
    # Survey metrics
    t1_comp_mark = normalize_completion(row.get("t1_completion"))
    t1_refine_score = normalize_refinement(row.get("t1_refinement"))
    t1_usage_score = normalize_ai_usage(row.get("t1_usage"))
    t1_behaviour_mark = min(t1_refine_score + t1_usage_score, 8.0)
    
    t1_testing_mark = normalize_test_runs(row.get("t1_test_runs"))
    t1_time_mark = calculate_time_score(row.get("t1_time"))
    
    # Experience scores (help, trust, check, confidence)
    t1_exp_vals = [row.get("t1_likert_help"), row.get("t1_likert_trust"), row.get("t1_likert_check"), row.get("t1_likert_conf")]
    t1_exp_mark = calculate_experience_score(t1_exp_vals, max_marks=7.0)
    
    t1_cq_mark = t1_correctness + t1_readability + t1_maintainability
    
    t1_final_mark = round(t1_comp_mark + t1_behaviour_mark + t1_testing_mark + t1_time_mark + t1_exp_mark + t1_cq_mark, 2)
    
    # --- TASK 2 ---
    t2_code = str(row.get("t2_code") or "").strip()
    # Code quality and correctness checks
    t2_correctness, t2_pass_rate, t2_test_details = test_task_code(t2_code, task_number=2)
    t2_readability = calculate_readability_score(t2_code)
    t2_maintainability = calculate_maintainability_score(t2_code)
    
    # Survey metrics
    t2_comp_mark = normalize_completion(row.get("t2_completion"))
    t2_refine_score = normalize_refinement(row.get("t2_refinement"))
    t2_usage_score = normalize_ai_usage(row.get("t2_usage"))
    t2_behaviour_mark = min(t2_refine_score + t2_usage_score, 8.0)
    
    t2_testing_mark = normalize_test_runs(row.get("t2_test_runs"))
    t2_time_mark = calculate_time_score(row.get("t2_time"))
    
    # Experience scores
    t2_exp_vals = [row.get("t2_likert_help"), row.get("t2_likert_trust"), row.get("t2_likert_check"), row.get("t2_likert_conf")]
    t2_exp_mark = calculate_experience_score(t2_exp_vals, max_marks=7.0)
    
    t2_cq_mark = t2_correctness + t2_readability + t2_maintainability
    
    t2_final_mark = round(t2_comp_mark + t2_behaviour_mark + t2_testing_mark + t2_time_mark + t2_exp_mark + t2_cq_mark, 2)
    
    # --- OVERALL FEEDBACK ---
    overall_val = row.get("overall_usefulness")
    try:
        val = float(overall_val)
        if 1.0 <= val <= 5.0:
            overall_feedback_mark = round((val / 5.0) * OVERALL_FEEDBACK_MAX_MARKS, 2)
        else:
            overall_feedback_mark = 6.0  # default moderate value
    except (ValueError, TypeError):
        overall_feedback_mark = 6.0  # default moderate value
        
    # --- FINAL MARKS ---
    final_mark = round(t1_final_mark + t2_final_mark + overall_feedback_mark, 2)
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
        "T1 Correctness Score": t1_correctness,
        "T1 Readability Score": t1_readability,
        "T1 Maintainability Score": t1_maintainability,
        "T1 Code Quality Mark (15)": t1_cq_mark,
        "T1 Completion Mark (5)": t1_comp_mark,
        "T1 Behaviour Mark (8)": t1_behaviour_mark,
        "T1 Testing Mark (5)": t1_testing_mark,
        "T1 Time Mark (5)": t1_time_mark,
        "T1 Experience Mark (7)": t1_exp_mark,
        "T1 Total Mark (45)": t1_final_mark,
        "T1 Pass Rate": t1_pass_rate,
        "T1 Test Details": t1_test_details,
        
        # Task 2 breakdown
        "T2 Code": t2_code,
        "T2 Correctness Score": t2_correctness,
        "T2 Readability Score": t2_readability,
        "T2 Maintainability Score": t2_maintainability,
        "T2 Code Quality Mark (15)": t2_cq_mark,
        "T2 Completion Mark (5)": t2_comp_mark,
        "T2 Behaviour Mark (8)": t2_behaviour_mark,
        "T2 Testing Mark (5)": t2_testing_mark,
        "T2 Time Mark (5)": t2_time_mark,
        "T2 Experience Mark (7)": t2_exp_mark,
        "T2 Total Mark (45)": t2_final_mark,
        "T2 Pass Rate": t2_pass_rate,
        "T2 Test Details": t2_test_details,
        
        # Overall
        "Overall Feedback Mark (10)": overall_feedback_mark,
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
