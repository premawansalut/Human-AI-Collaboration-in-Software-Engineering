# test_cases/task2_tests.py
"""
Test cases for Task 2: Custom Sequence Generator.
Sequence: a_0=1, a_1=3, a_n = a_{n-1} + a_{n-2} + 2^{n-2} for n >= 2.
Expected series: [1, 3, 5, 10, 19, 37, 72, 141, 277, 546, 1079, 2137]
The student's code is expected to take an integer 'n' on stdin and print the first 'n' elements of the sequence.
"""
import re

EXPECTED_SERIES = [1, 3, 5, 10, 19, 37, 72, 141, 277, 546, 1079, 2137]

TEST_CASES = [
    {
        "name": "Generate 1 element",
        "input": "1\n0\n",
        "expected": [1]
    },
    {
        "name": "Generate 3 elements",
        "input": "3\n0\n",
        "expected": [1, 3, 5]
    },
    {
        "name": "Generate 5 elements",
        "input": "5\n0\n",
        "expected": [1, 3, 5, 10, 19]
    },
    {
        "name": "Generate 8 elements",
        "input": "8\n0\n",
        "expected": [1, 3, 5, 10, 19, 37, 72, 141]
    },
    {
        "name": "Generate 12 elements",
        "input": "12\n0\n",
        "expected": [1, 3, 5, 10, 19, 37, 72, 141, 277, 546, 1079, 2137]
    }
]

def validate_task2(student_output, expected_list):
    """
    Validates the student's output for Task 2.
    Extracts all integers and checks if expected_list is a consecutive sublist.
    This is robust to prompts containing numbers (like "0 to exit") and prompts echoing.
    """
    # Find all integers in the student's output
    numbers = [int(x) for x in re.findall(r'\b\d+\b', student_output)]
    
    # Check if expected_list is a consecutive sublist of numbers
    n_sub, n_main = len(expected_list), len(numbers)
    if n_sub > n_main:
        return False
        
    for i in range(n_main - n_sub + 1):
        if numbers[i:i+n_sub] == expected_list:
            return True
            
    return False
