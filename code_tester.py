# code_tester.py
"""
Runs student python code submissions inside a secure subprocess sandbox.
Protects against infinite loops via timeouts and measures correctness.
"""
import os
import sys
import subprocess
import tempfile
from test_cases.task1_tests import run_static_tests_task1
from test_cases.task2_tests import TEST_CASES as T2_CASES, validate_task2
from config import calculate_correctness_score

# Ensure uploads folder exists
UPLOADS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
os.makedirs(UPLOADS_DIR, exist_ok=True)

def run_code_with_input(code_content, input_data, timeout=2.0):
    """
    Writes code to a temporary file, executes it in a subprocess,
    sends input_data to stdin, and returns (stdout, stderr, timed_out, error_occurred).
    """
    if not code_content or not isinstance(code_content, str) or not code_content.strip():
        return "", "No code submitted", False, True

    # Use a secure temp file in our uploads directory
    fd, temp_file_path = tempfile.mkstemp(suffix=".py", dir=UPLOADS_DIR)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(code_content)
        
        # Execute using the current python executable
        process = subprocess.Popen(
            [sys.executable, temp_file_path],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding='utf-8'
        )
        
        try:
            stdout, stderr = process.communicate(input=input_data, timeout=timeout)
            return stdout, stderr, False, (process.returncode != 0)
        except subprocess.TimeoutExpired:
            # Terminate and clean up process
            process.kill()
            stdout, stderr = process.communicate()
            return stdout, stderr + "\n[ERROR: Execution timed out (infinite loop protection)]", True, True
            
    except Exception as e:
        return "", str(e), False, True
    finally:
        # Clean up temporary file
        if os.path.exists(temp_file_path):
            try:
                os.remove(temp_file_path)
            except OSError:
                pass

def test_task_code(code_content, task_number):
    """
    Tests student code for a specific task.
    Returns:
        - correctness_score: 0 to 30 score
        - pass_rate: percentage of test cases passed (0.0 to 100.0)
        - details: list of dicts with test case status details
    """
    if task_number == 1:
        return run_static_tests_task1(code_content)
    elif task_number == 2:
        cases = T2_CASES
        validator = validate_task2
    else:
        raise ValueError("Invalid task number. Must be 1 or 2.")

    # If code is empty or missing
    if not code_content or not isinstance(code_content, str) or not code_content.strip():
        return 0.0, 0.0, [{"name": "No code submitted", "status": "Failed", "error": "Empty code field"}]

    passed_count = 0
    details = []

    for case in cases:
        case_name = case["name"]
        case_input = case["input"]
        case_expected = case["expected"]

        stdout, stderr, timed_out, error_occurred = run_code_with_input(code_content, case_input)
        
        # Check validation logic
        if timed_out:
            status = "Timeout"
            passed = False
        elif error_occurred:
            status = "Error"
            passed = False
        else:
            passed = validator(stdout, case_expected)
            status = "Passed" if passed else "Failed"

        if passed:
            passed_count += 1

        details.append({
            "name": case_name,
            "status": status,
            "input": case_input.strip(),
            "expected": str(case_expected),
            "output": stdout.strip(),
            "error": stderr.strip() if stderr else None
        })

    # Calculate pass rate
    total_cases = len(cases)
    pass_rate = (passed_count / total_cases) * 100.0 if total_cases > 0 else 0.0
    correctness_score = calculate_correctness_score(pass_rate)

    return correctness_score, pass_rate, details
