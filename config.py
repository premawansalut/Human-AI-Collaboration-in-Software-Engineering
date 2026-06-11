# config.py
"""
Configuration settings for the Human-AI Programming Collaboration Auto-Marking System.
Contains column name mappings, rubrics weight allocations, and default marks.
"""

# Column mapping configuration (with keyword patterns for robust matching)
COLUMN_KEYWORDS = {
    "student_name": ["name", "student name", "full name", "first name", "participant name"],
    "student_id": ["id", "student id", "id number", "index number", "participant id"],
    
    # Participant Details
    "student_role": ["q1. current role", "current role", "role"],
    "student_exp": ["q2. programming experience", "programming experience", "experience"],
    "student_ai_before": ["q3. have you used ai coding assistants before?", "used ai coding assistants before"],
    "student_ai_tool": ["q4. which ai coding assistant will you use for these tasks?", "ai coding assistant for these tasks"],
    
    # Task 1 Columns
    "t1_completion": ["q5. did you complete task 1?", "task 1 completed", "task 1 completion", "did you complete task 1"],
    "t1_prompts": ["q6. how many prompts did you enter into the ai tool for task 1?", "task 1 prompts", "number of prompts task 1", "prompts used task 1", "prompts task 1"],
    "t1_refinement": ["q7. did you change or improve your prompt during task 1?", "task 1 prompt refinement", "did you improve your prompt task 1", "task 1 prompt improved"],
    "t1_usage": ["q8. did you use the ai-generated answer directly or modify it?", "task 1 ai usage", "did you use, modify, or reject the ai answer task 1", "task 1 ai answer usage"],
    "t1_test_runs": ["q9. how many times did you run or test the code in task 1?", "task 1 test runs", "number of test runs task 1", "task 1 test run count"],
    "t1_time": ["q10. how long did you take to complete task 1? (in minutes)", "task 1 completion time", "task 1 time", "completion time task 1", "task 1 time spent"],
    "t1_code": ["q11. upload your final task 1 code here as .py extension or text file.", "task 1 code", "task 1 submitted code", "task 1 solution", "task 1 script"],
    "t1_likert_help": ["q12. the ai assistant helped me complete task 1.", "task 1 ai helped", "ai helped me complete task 1", "task 1 helpfulness"],
    "t1_likert_trust": ["q13. i trusted the ai-generated answer for task 1", "task 1 trust", "i trusted the ai answer task 1", "task 1 trust score"],
    "t1_likert_check": ["q14. i checked the ai-generated answer before using it.", "task 1 checked", "i checked the ai answer task 1", "task 1 check score"],
    "t1_likert_conf": ["q15. i am confident that my final task 1 answer is correct.", "task 1 confidence", "i am confident final answer is correct task 1", "task 1 confidence score"],
    
    # Task 2 Columns
    "t2_completion": ["q16. did you complete task 2?", "task 2 completed", "task 2 completion", "did you complete task 2"],
    "t2_prompts": ["q17. how many prompts did you enter into the ai tool for task 2?", "task 2 prompts", "number of prompts task 2", "prompts used task 2", "prompts task 2"],
    "t2_refinement": ["q18. did you change or improve your prompt during task 2?", "task 2 prompt refinement", "did you improve your prompt task 2", "task 2 prompt improved"],
    "t2_usage": ["q19. did you use the ai-generated answer directly or modify it?", "task 2 ai usage", "did you use, modify, or reject the ai answer task 2", "task 2 ai answer usage"],
    "t2_test_runs": ["q20. how many times did you run or test the code in task 2?", "task 2 test runs", "number of test runs task 2", "task 2 test run count"],
    "t2_time": ["q21. how long did you take to complete task 2? (in minutes)", "task 2 completion time", "task 2 time", "completion time task 2", "task 2 time spent"],
    "t2_code": ["q22. upload your final task 2 code here as .py extension or text file.", "task 2 code", "task 2 submitted code", "task 2 solution", "task 2 script"],
    "t2_likert_help": ["q23. the ai assistant helped me complete task 2.", "task 2 ai helped", "ai helped me complete task 2", "task 2 helpfulness"],
    "t2_likert_trust": ["q24. i trusted the ai-generated answer for task 2.", "task 2 trust", "i trusted the ai answer task 2", "task 2 trust score"],
    "t2_likert_check": ["q25. i checked the ai-generated answer before using it.", "task 2 checked", "i checked the ai answer task 2", "task 2 check score"],
    "t2_likert_conf": ["q26. i am confident that my final task 2 answer is correct.", "task 2 confidence", "i am confident final answer is correct task 2", "task 2 confidence score"],
    
    # Legacy survey feedback column. It is read for compatibility but not scored.
    "overall_usefulness": ["q27. overall, how useful was the ai assistant during both programming tasks?", "overall ai usefulness", "overall feedback", "overall usefulness", "ai usefulness"]
}

# Marking Scheme Allocations
TASK1_MAX_MARKS = 50
TASK2_MAX_MARKS = 50
TOTAL_MAX_MARKS = 100

# Task Rubric Max Scores
TASK_RUBRIC_LIMITS = {
    "correctness": 30.0,
    "readability": 10.0,
    "maintainability": 10.0,
    "code_quality": 50.0
}

# Correctness score from pass rate (0 to 30)
def calculate_correctness_score(pass_rate):
    if pass_rate >= 90.0:
        return 30.0
    elif pass_rate >= 70.0:
        return 24.0
    elif pass_rate >= 50.0:
        return 18.0
    elif pass_rate >= 30.0:
        return 12.0
    elif pass_rate > 0.0:
        return 6.0
    else:
        return 0.0

# Collaboration Level Mapping
def assign_collaboration_level(final_mark):
    if final_mark >= 80.0:
        return "High"
    elif final_mark >= 50.0:
        return "Medium"
    else:
        return "Low"
