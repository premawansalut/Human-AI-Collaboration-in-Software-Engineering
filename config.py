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
    
    # Overall Feedback Columns
    "overall_usefulness": ["q27. overall, how useful was the ai assistant during both programming tasks?", "overall ai usefulness", "overall feedback", "overall usefulness", "ai usefulness"]
}

# Marking Scheme Allocations
TASK1_MAX_MARKS = 45
TASK2_MAX_MARKS = 45
OVERALL_FEEDBACK_MAX_MARKS = 10
TOTAL_MAX_MARKS = 100

# Task Rubric Max Scores
TASK_RUBRIC_LIMITS = {
    "completion": 5.0,
    "behaviour": 8.0,
    "testing": 5.0,
    "time": 5.0,
    "experience": 7.0,
    "code_quality": 15.0
}

# 1. Completion Scoring Rules
# Completion: Yes = 5, Partially = 3, No = 0
COMPLETION_SCORING = {
    "yes": 5.0,
    "partially": 3.0,
    "no": 0.0
}

# 2. Behavioural Interaction Scoring Rules
# Prompt refinement: Yes = 3, No = 1
# AI answer usage: Modified = 5, Used directly = 4, Rejected = 2, Could not use = 1
# (Note: Sum is max 3 + 5 = 8, matching behavioural max score of 8)
PROMPT_REFINEMENT_SCORING = {
    "yes": 3.0,
    "no": 1.0
}

AI_USAGE_SCORING = {
    "modified before using": 5.0,
    "modified": 5.0,
    "used directly": 4.0,
    "rejected and wrote my own answer": 2.0,
    "rejected": 2.0,
    "could not use the ai answer": 1.0,
    "could not use": 1.0
}

# 3. Testing Behaviour Scoring Rules
# 3 or more runs = 5, 2 runs = 4, 1 run = 2, 0 runs = 0
TESTING_RUNS_SCORING = {
    "3 or more": 5.0,
    "3+": 5.0,
    "2": 4.0,
    "1": 2.0,
    "0": 0.0
}

# 4. Time Efficiency Scoring Rules
# 0 to 20 minutes = 5
# 21 to 30 minutes = 4
# 31 to 45 minutes = 3
# 46 to 60 minutes = 2
# More than 60 mins = 1
def calculate_time_score(minutes):
    try:
        mins = float(minutes)
    except (ValueError, TypeError):
        return 1.0  # Default low score for invalid or empty time
    
    if mins <= 20.0:
        return 5.0
    elif mins <= 30.0:
        return 4.0
    elif mins <= 45.0:
        return 3.0
    elif mins <= 60.0:
        return 2.0
    else:
        return 1.0

# 5. Experience Likert Scaling (Max: 7 marks)
# Equation: round((average_likert / 5) * 7, 2)
def calculate_experience_score(scores, max_marks=7.0):
    valid_scores = []
    for s in scores:
        try:
            val = float(s)
            if 1.0 <= val <= 5.0:
                valid_scores.append(val)
        except (ValueError, TypeError):
            continue
            
    if not valid_scores:
        return 0.0
        
    average = sum(valid_scores) / len(valid_scores)
    return round((average / 5.0) * max_marks, 2)

# 6. Correctness Score from pass rate (1 to 5)
def calculate_correctness_score(pass_rate):
    if pass_rate >= 90.0:
        return 5.0
    elif pass_rate >= 70.0:
        return 4.0
    elif pass_rate >= 50.0:
        return 3.0
    elif pass_rate >= 30.0:
        return 2.0
    else:
        return 1.0

# 7. Collaboration Level Mapping
def assign_collaboration_level(final_mark):
    if final_mark >= 80.0:
        return "High"
    elif final_mark >= 50.0:
        return "Medium"
    else:
        return "Low"
