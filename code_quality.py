# code_quality.py
"""
Calculates Readability and Maintainability scores for Python submissions.
Uses AST static analysis and string analysis to perform a rule-based code review.
"""
import ast

def calculate_readability_score(code_content):
    """
    Evaluates readability of student code based on:
    - Syntactic correctness (fails with 2 if there is a SyntaxError)
    - Comment lines/docstrings presence
    - Line length limit (avoiding long lines > 100 chars)
    - Avoiding generic variable names (a, b, x, y, z, temp, data)
    - Spacing (at least 2 blank lines in the script)
    """
    if not code_content or not isinstance(code_content, str) or not code_content.strip():
        return 0.0

    score = 10.0
    lines = code_content.splitlines()

    # 1. Syntax Check
    try:
        tree = ast.parse(code_content)
    except SyntaxError:
        return 2.0

    # 2. Line Length Check
    long_lines = [line for line in lines if len(line) > 100]
    if len(long_lines) > 3:
        score -= 2.0

    # 3. Comment & Docstring Check
    has_comments = False
    for line in lines:
        if line.strip().startswith("#"):
            has_comments = True
            break
            
    # Check for docstrings in AST if no comments were found
    if not has_comments:
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Module)):
                if ast.get_docstring(node):
                    has_comments = True
                    break
                    
    if not has_comments:
        score -= 2.0

    # 4. Variable Naming Check
    bad_names = {"a", "b", "x", "y", "z", "temp", "data"}
    bad_name_count = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            # We want to check name nodes in Store (defining) context, but 
            # to remain consistent with the rubric, we check all occurrences.
            if node.id in bad_names:
                bad_name_count += 1
                
    if bad_name_count > 10:
        score -= 2.0

    # 5. Empty Lines (Spacing) Check
    empty_lines = [line for line in lines if line.strip() == ""]
    if len(empty_lines) < 2:
        score -= 2.0

    return max(score, 2.0)


def calculate_maintainability_score(code_content):
    """
    Evaluates maintainability of student code based on:
    - Syntactic correctness (fails with 2 if there is a SyntaxError)
    - Modularity (encourages using functions/methods)
    - Code repetition (duplicate lines)
    - Hardcoded constants (avoiding repeated raw numbers other than 0, 1, 2)
    - Script length limit (avoiding long scripts > 120 non-empty lines)
    """
    if not code_content or not isinstance(code_content, str) or not code_content.strip():
        return 0.0

    score = 10.0

    # 1. Syntax Check
    try:
        tree = ast.parse(code_content)
    except SyntaxError:
        return 2.0

    # 2. Modularity Check (Function Definition Count)
    function_count = sum(isinstance(node, ast.FunctionDef) for node in ast.walk(tree))
    if function_count == 0:
        score -= 4.0
    elif function_count == 1:
        score -= 2.0

    # 3. Duplicate Lines Check
    non_empty_lines = [line.strip() for line in code_content.splitlines() if line.strip()]
    if non_empty_lines:
        duplicate_lines = len(non_empty_lines) - len(set(non_empty_lines))
        if duplicate_lines > 5:
            score -= 2.0

    # 4. Hardcoded Constants Check
    # Looks for integer constants other than 0, 1, 2
    numeric_constants = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, int) and node.value not in {0, 1, 2}:
                numeric_constants += 1
        elif hasattr(ast, "Num") and isinstance(node, getattr(ast, "Num")):  # compatibility for older AST
            if isinstance(node.n, int) and node.n not in {0, 1, 2}:
                numeric_constants += 1

    if numeric_constants > 10:
        score -= 2.0

    # 5. Length Check (Total non-empty lines)
    if len(non_empty_lines) > 120:
        score -= 2.0

    return max(score, 2.0)
