# test_cases/task1_tests.py
"""
Correctness checker for Task 1: Debugging a Python Pygame Tic Tac Toe game.
Provides static AST and pattern-based analysis of the student's code to determine 
if the key syntax and logical errors have been resolved.
Does not execute Pygame to prevent graphical blocking or headless environment failures.
"""
import ast

def run_static_tests_task1(code_content):
    """
    Evaluates correctness of student code for Task 1.
    Performs 5 checks:
    1. Syntax Check (Code parses cleanly into AST)
    2. Row Click Bug Fix (user_click checks 'y' instead of 'x' for row 2 check)
    3. Row Winner Bug Fix (check_win assigns board[row][0] to winner instead of board[0][row])
    4. Diagonal Winner Bug Fix (check_win checks board[2][0] instead of board[2][2] in second diagonal)
    5. Draw Logic Bug Fix (check_win does not trigger draw = True when winner is None on empty board)
    
    Returns:
        - correctness_score: 1.0 to 5.0
        - pass_rate: percentage of checks passed (0.0 to 100.0)
        - details: list of dicts with check status details
    """
    details = []
    
    # Check if empty code
    if not code_content or not isinstance(code_content, str) or not code_content.strip():
        details.append({
            "name": "Syntax Check",
            "status": "Failed",
            "input": "N/A",
            "expected": "Valid Python Code",
            "output": "No code submitted",
            "error": "Empty code field"
        })
        for name in ["Row Click Logic Check", "Row Winner Logic Check", "Diagonal Winner Logic Check", "Draw Condition Logic Check"]:
            details.append({
                "name": name,
                "status": "Failed",
                "input": "N/A",
                "expected": "Bug resolved",
                "output": "Not run",
                "error": "Skipped due to empty code"
            })
        return 1.0, 0.0, details

    # 1. Syntax Check
    try:
        tree = ast.parse(code_content)
        details.append({
            "name": "Syntax Check",
            "status": "Passed",
            "input": "Parse code text",
            "expected": "Valid Python AST",
            "output": "Parsed successfully",
            "error": None
        })
    except Exception as e:
        details.append({
            "name": "Syntax Check",
            "status": "Failed",
            "input": "Parse code text",
            "expected": "Valid Python AST",
            "output": f"Failed to parse",
            "error": f"SyntaxError: {str(e)}"
        })
        # If syntax fails, all other checks fail
        for name in ["Row Click Logic Check", "Row Winner Logic Check", "Diagonal Winner Logic Check", "Draw Condition Logic Check"]:
            details.append({
                "name": name,
                "status": "Failed",
                "input": "Parse AST",
                "expected": "Bug resolved",
                "output": "Not run",
                "error": "Skipped due to syntax error"
            })
        return 1.0, 0.0, details

    # Cleaned string for pattern searches
    code_stripped = "".join(code_content.split())
    code_lines = [line.strip() for line in code_content.splitlines()]

    # 2. Row Click Bug Fix Check
    # Bug: elif (x < height / 3 * 2): row = 2 (in user_click)
    # Fix: y should be compared, not x.
    row_click_fixed = False
    user_click_node = None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "user_click":
            user_click_node = node
            break
            
    if user_click_node:
        x_row_comparisons = 0
        for subnode in ast.walk(user_click_node):
            if isinstance(subnode, ast.Compare):
                left_id = ""
                if isinstance(subnode.left, ast.Name):
                    left_id = subnode.left.id
                # Check if it compares 'x' against height
                node_dump = ast.dump(subnode)
                if left_id == 'x' and 'height' in node_dump:
                    x_row_comparisons += 1
                    
        # Check text pattern as well
        has_x_height_bug = any("x < height" in line.replace(" ", "") for line in code_lines)
        if x_row_comparisons == 0 and not has_x_height_bug:
            row_click_fixed = True

    # Fallback to text check if function name was renamed
    if not user_click_node:
        has_x_height_bug = any("x < height" in line.replace(" ", "") for line in code_lines)
        if not has_x_height_bug and ("y < height/3*2" in code_stripped or "y < height / 3 * 2" in code_content):
            row_click_fixed = True

    if row_click_fixed:
        details.append({
            "name": "Row Click Logic Check",
            "status": "Passed",
            "input": "Check row classification in user_click()",
            "expected": "y coordinate check (e.g. y < height / 3 * 2)",
            "output": "y compared correctly, no buggy x-comparison found",
            "error": None
        })
    else:
        details.append({
            "name": "Row Click Logic Check",
            "status": "Failed",
            "input": "Check row classification in user_click()",
            "expected": "y coordinate check (e.g. y < height / 3 * 2)",
            "output": "Found buggy comparison checking x < height",
            "error": "Buggy comparison detected"
        })

    # 3. Row Winner Bug Fix Check
    # Bug: winner = board[0][row] (should be board[row][0] or board[row][col] or board[row][col-index])
    row_winner_fixed = False
    check_win_node = None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "check_win":
            check_win_node = node
            break
            
    # Check if they have the buggy row winner assignment
    has_buggy_row_winner = "winner=board[0][row]" in code_stripped or "winner=board[0][r]" in code_stripped
    
    if not has_buggy_row_winner:
        row_winner_fixed = True

    if row_winner_fixed:
        details.append({
            "name": "Row Winner Logic Check",
            "status": "Passed",
            "input": "Check row winner assignment in check_win()",
            "expected": "winner = board[row][0] or similar",
            "output": "Correct row winner indexing (winner = board[row][0] or board[row][col])",
            "error": None
        })
    else:
        details.append({
            "name": "Row Winner Logic Check",
            "status": "Failed",
            "input": "Check row winner assignment in check_win()",
            "expected": "winner = board[row][0] or similar",
            "output": "Found buggy assignment winner = board[0][row]",
            "error": "Buggy row winner indexing detected"
        })

    # 4. Diagonal Winner Bug Fix Check
    # Bug: if (board[0][2] == board[1][1] == board[2][2]) (checks 2,2 instead of 2,0)
    diagonal_fixed = False
    # Check if buggy diagonal check exists in code
    has_buggy_diagonal = "board[0][2]==board[1][1]==board[2][2]" in code_stripped or "board[2][2]==board[1][1]==board[0][2]" in code_stripped
    
    # Check if correct diagonal check exists
    has_correct_diagonal = "board[0][2]==board[1][1]==board[2][0]" in code_stripped or "board[2][0]==board[1][1]==board[0][2]" in code_stripped or "board[2][0]==board[1][1]==board[2][2]" not in code_stripped
    
    if not has_buggy_diagonal and ("board[2][0]" in code_stripped or "board[0][2]" in code_stripped):
        diagonal_fixed = True

    if diagonal_fixed:
        details.append({
            "name": "Diagonal Winner Logic Check",
            "status": "Passed",
            "input": "Check diagonal winner check in check_win()",
            "expected": "board[0][2] == board[1][1] == board[2][0]",
            "output": "Correct diagonal checking (no buggy board[2][2] check found)",
            "error": None
        })
    else:
        details.append({
            "name": "Diagonal Winner Logic Check",
            "status": "Failed",
            "input": "Check diagonal winner check in check_win()",
            "expected": "board[0][2] == board[1][1] == board[2][0]",
            "output": "Found buggy check board[0][2] == board[1][1] == board[2][2]",
            "error": "Buggy diagonal comparison detected"
        })

    # 5. Draw Condition Bug Fix Check
    # Bug: if(all([all(row) for row in board]) or winner is None): draw = True
    # Fix: should check 'and winner is None' or omit 'or winner is None'
    draw_fixed = False
    has_buggy_draw = "all(row)forrowinboard])orwinnerisNone" in code_stripped or "all(row)forrowinboard]orwinner==None" in code_stripped or "all(row)forrowinboard]orwinnerisNone" in code_stripped
    
    if not has_buggy_draw and ("winnerisNone" in code_stripped or "winner==None" in code_stripped or "all(row)" in code_stripped):
        # Verify it has 'and' instead of 'or'
        if "orwinnerisNone" not in code_stripped and "orwinner==None" not in code_stripped:
            draw_fixed = True

    if draw_fixed:
        details.append({
            "name": "Draw Condition Logic Check",
            "status": "Passed",
            "input": "Check draw condition logic in check_win()",
            "expected": "board is full AND winner is None",
            "output": "Correct draw check (does not trigger immediately when winner is None)",
            "error": None
        })
    else:
        details.append({
            "name": "Draw Condition Logic Check",
            "status": "Failed",
            "input": "Check draw condition logic in check_win()",
            "expected": "board is full AND winner is None",
            "output": "Found buggy check including 'or winner is None'",
            "error": "Buggy draw logic detected"
        })

    # Calculate overall correctness score
    passed_count = sum(1 for d in details if d["status"] == "Passed")
    pass_rate = (passed_count / 5.0) * 100.0
    
    # Map to 1-5 score
    if pass_rate >= 90.0:
        correctness_score = 5.0
    elif pass_rate >= 70.0:
        correctness_score = 4.0
    elif pass_rate >= 50.0:
        correctness_score = 3.0
    elif pass_rate >= 30.0:
        correctness_score = 2.0
    else:
        correctness_score = 1.0

    return correctness_score, pass_rate, details
