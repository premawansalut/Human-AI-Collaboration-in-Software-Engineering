# generate_sample_data.py
"""
Generates a mock Google Forms survey response Excel file.
Provides representative student profiles (High, Medium, and Low collaboration) 
with corresponding Python code submissions for testing the system.
Aligns with the exact Google Forms survey schema.
"""
import pandas as pd

# Mock student data list
mock_students = [
    {
        "Timestamp": "2026-06-04 09:12:00",
        "Q1. Current role": "Software Engineering student",
        "Q2. Programming experience": "1 to 2 years",
        "Q3. Have you used AI coding assistants before?": "Yes",
        "Q4. Which AI coding assistant will you use for these tasks?": "ChatGPT",
        "Student Name": "Alice Smith",
        "Student ID": "202401",
        
        # Task 1 Survey
        "Q5. Did you complete Task 1?": "Yes",
        "Q6. How many prompts did you enter into the AI tool for Task 1?": 4,
        "Q7. Did you change or improve your prompt during Task 1?": "Yes",
        "Q8. Did you use the AI-generated answer directly or modify it?": "Modified before using",
        "Q9. How many times did you run or test the code in Task 1?": "3 or more",
        "Q10. How long did you take to complete Task 1? (In minutes)": 15,
        # Alice's code is fully debugged and matches 5/5 correctness
        "Q11. Upload your final Task 1 code here as .py Extension or text file.": """# importing the required libraries
import pygame as pg
import sys
import time
from pygame.locals import *

# declaring the global variables
XO = 'o'
winner = None
draw = False

# to set width of the game window
width = 400
height = 400
white = (255, 255, 255)
line_color = (0, 0, 0)

# setting up a 3 * 3 board in canvas
board = [[None]*3, [None]*3, [None]*3]

# initializing the pygame window
pg.init()
fps = 30
CLOCK = pg.time.Clock()
screen = pg.display.set_mode((width, height + 100), 0, 32)
pg.display.set_caption("My Tic Tac Toe")

# loading the images as python object
initiating_window = pg.image.load("modified_cover.png")
x_img = pg.image.load("X_modified.png")
y_img = pg.image.load("o_modified.png")

# resizing images
initiating_window = pg.transform.scale(initiating_window, (width, height + 100))
x_img = pg.transform.scale(x_img, (80, 80))
o_img = pg.transform.scale(y_img, (80, 80))


def game_initiating_window():
    screen.blit(initiating_window, (0, 0))
    pg.display.update()
    time.sleep(3)
    screen.fill(white)

    # drawing vertical lines
    pg.draw.line(screen, line_color, (width / 3, 0), (width / 3, height), 7)
    pg.draw.line(screen, line_color, (width / 3 * 2, 0), (width / 3 * 2, height), 7)

    # drawing horizontal lines
    pg.draw.line(screen, line_color, (0, height / 3), (width, height / 3), 7)
    pg.draw.line(screen, line_color, (0, height / 3 * 2), (width, height / 3 * 2), 7)
    draw_status()


def draw_status():
    global draw
    if winner is None:
        message = XO.upper() + "'s Turn"
    else:
        message = winner.upper() + " won !"
    if draw:
        message = "Game Draw!"

    font = pg.font.Font(None, 30)
    text = font.render(message, 1, (255, 255, 255))
    screen.fill((0, 0, 0), (0, 400, 500, 100))
    text_rect = text.get_rect(center=(width / 2, 500-50))
    screen.blit(text, text_rect)
    pg.display.update()


def check_win():
    global board, winner, draw

    # checking for winning rows
    for row in range(0, 3):
        if((board[row][0] == board[row][1] == board[row][2]) and (board[row][0] is not None)):
            winner = board[row][0]  # FIXED board[0][row] -> board[row][0]
            pg.draw.line(screen, (250, 0, 0),
                         (0, (row + 1)*height / 3 - height / 6),
                         (width, (row + 1)*height / 3 - height / 6),
                         4)
            break

    # checking for winning columns
    for col in range(0, 3):
        if((board[0][col] == board[1][col] == board[2][col]) and (board[0][col] is not None)):
            winner = board[0][col]
            pg.draw.line(screen, (250, 0, 0), ((col + 1) * width / 3 - width / 6, 0),
                         ((col + 1) * width / 3 - width / 6, height), 4)
            break

    # check for diagonal winners
    if (board[0][0] == board[1][1] == board[2][2]) and (board[0][0] is not None):
        winner = board[0][0]
        pg.draw.line(screen, (250, 70, 70), (50, 50), (350, 350), 4)

    if (board[0][2] == board[1][1] == board[2][0]) and (board[0][2] is not None):  # FIXED board[2][2] -> board[2][0]
        winner = board[0][2]
        pg.draw.line(screen, (250, 70, 70), (350, 50), (50, 350), 4)

    # Check for draw
    if(all([all(row) for row in board]) and winner is None):  # FIXED or -> and
        draw = True
    draw_status()


def drawXO(row, col):
    global board, XO
    if row == 1:
        posx = 30
    if row == 2:
        posx = width / 3 + 30
    if row == 3:
        posx = width / 3 * 2 + 30

    if col == 1:
        posy = 30
    if col == 2:
        posy = height / 3 + 30
    if col == 3:
        posy = height / 3 * 2 + 30

    board[row-1][col-1] = XO
    if(XO == 'x'):
        screen.blit(x_img, (posy, posx))
        XO = 'o'
    else:
        screen.blit(o_img, (posy, posx))
        XO = 'x'
    pg.display.update()


def user_click():
    x, y = pg.mouse.get_pos()

    # get column of mouse click (1-3)
    if(x < width / 3):
        col = 1
    elif (x < width / 3 * 2):
        col = 2
    elif(x < width):
        col = 3
    else:
        col = None

    # get row of mouse click (1-3)
    if(y < height / 3):
        row = 1
    elif (y < height / 3 * 2):  # FIXED x -> y
        row = 2
    elif(y < height):
        row = 3
    else:
        row = None

    if(row and col and board[row-1][col-1] is None):
        global XO
        drawXO(row, col)
        check_win()


def reset_game():
    global board, winner, XO, draw
    time.sleep(3)
    XO = 'x'
    draw = False
    game_initiating_window()
    winner = None
    board = [[None]*3, [None]*3, [None]*3]


game_initiating_window()

while(True):
    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
        elif event.type == MOUSEBUTTONDOWN:  # FIXED is -> == and syntax
            user_click()
            if(winner or draw):
                reset_game()
    pg.display.update()
    CLOCK.tick(fps)
""",
        "Q12. The AI assistant helped me complete Task 1.": 5,
        "Q13. I trusted the AI-generated answer for Task 1": 4,
        "Q14. I checked the AI-generated answer before using it.": 5,
        "Q15. I am confident that my final Task 1 answer is correct.": 5,

        # Task 2 Survey
        "Q16. Did you complete Task 2?": "Yes",
        "Q17. How many prompts did you enter into the AI tool for Task 2?": 5,
        "Q18. Did you change or improve your prompt during Task 2?": "Yes",
        "Q19. Did you use the AI-generated answer directly or modify it?": "Modified before using",
        "Q20. How many times did you run or test the code in Task 2?": "3 or more",
        "Q21. How long did you take to complete Task 2? (In minutes)": 18,
        # Alice's Task 2 code runs a correct interactive loop and terminates on 0. 5/5 correctness.
        "Q22. Upload your final Task 2 code here as .py Extension or text file.": """# Custom sequence generator loops repeatedly and exits on 0
def generate_sequence(n):
    if n <= 0:
        return []
    if n == 1:
        return [1]
    series = [1, 3]
    for i in range(2, n):
        term = series[-1] + series[-2] + (2 ** (i - 2))
        series.append(term)
    return series

if __name__ == "__main__":
    while True:
        try:
            val = int(input().strip())
            if val == 0:
                break
            res = generate_sequence(val)
            print(", ".join(map(str, res)))
        except (ValueError, EOFError):
            break
""",
        "Q23. The AI assistant helped me complete Task 2.": 5,
        "Q24. I trusted the AI-generated answer for Task 2.": 5,
        "Q25. I checked the AI-generated answer before using it.": 5,
        "Q26. I am confident that my final Task 2 answer is correct.": 5,
        "Q27. Overall, how useful was the AI assistant during both programming tasks?": 5
    },
    {
        "Timestamp": "2026-06-04 09:30:15",
        "Q1. Current role": "Software Engineering student",
        "Q2. Programming experience": "6 months to 1 year",
        "Q3. Have you used AI coding assistants before?": "Yes",
        "Q4. Which AI coding assistant will you use for these tasks?": "GitHub Copilot",
        "Student Name": "Bob Johnson",
        "Student ID": "202402",
        
        # Task 1 Survey
        "Q5. Did you complete Task 1?": "Yes",
        "Q6. How many prompts did you enter into the AI tool for Task 1?": 2,
        "Q7. Did you change or improve your prompt during Task 1?": "Yes",
        "Q8. Did you use the AI-generated answer directly or modify it?": "Used directly",
        "Q9. How many times did you run or test the code in Task 1?": "2",
        "Q10. How long did you take to complete Task 1? (In minutes)": 28,
        # Bob fixed syntax but missed row classification bug (checking x < height) and diagonal check bug. 3/5 correctness.
        "Q11. Upload your final Task 1 code here as .py Extension or text file.": """import pygame as pg
import sys
import time
from pygame.locals import *

XO = 'o'
winner = None
draw = False
width = 400
height = 400
white = (255, 255, 255)
line_color = (0, 0, 0)
board = [[None]*3, [None]*3, [None]*3]

pg.init()
fps = 30
CLOCK = pg.time.Clock()
screen = pg.display.set_mode((width, height + 100), 0, 32)
pg.display.set_caption("My Tic Tac Toe")

initiating_window = pg.image.load("modified_cover.png")
x_img = pg.image.load("X_modified.png")
o_img = pg.image.load("o_modified.png")

initiating_window = pg.transform.scale(initiating_window, (width, height + 100))
x_img = pg.transform.scale(x_img, (80, 80))
o_img = pg.transform.scale(o_img, (80, 80))

def game_initiating_window():
    screen.blit(initiating_window, (0, 0))
    pg.display.update()
    time.sleep(3)
    screen.fill(white)
    pg.draw.line(screen, line_color, (width / 3, 0), (width / 3, height), 7)
    pg.draw.line(screen, line_color, (width / 3 * 2, 0), (width / 3 * 2, height), 7)
    pg.draw.line(screen, line_color, (0, height / 3), (width, height / 3), 7)
    pg.draw.line(screen, line_color, (0, height / 3 * 2), (width, height / 3 * 2), 7)
    draw_status()

def draw_status():
    global draw
    if winner is None:
        message = XO.upper() + "'s Turn"
    else:
        message = winner.upper() + " won !"
    if draw:
        message = "Game Draw!"
    font = pg.font.Font(None, 30)
    text = font.render(message, 1, (255, 255, 255))
    screen.fill((0, 0, 0), (0, 400, 500, 100))
    text_rect = text.get_rect(center=(width / 2, 500-50))
    screen.blit(text, text_rect)
    pg.display.update()

def check_win():
    global board, winner, draw
    for row in range(0, 3):
        if((board[row][0] == board[row][1] == board[row][2]) and (board[row][0] is not None)):
            winner = board[row][0] # Fixed row winner
            break
    for col in range(0, 3):
        if((board[0][col] == board[1][col] == board[2][col]) and (board[0][col] is not None)):
            winner = board[0][col]
            break
            
    # Bob left the diagonal bug! board[2][2] instead of board[2][0]
    if (board[0][0] == board[1][1] == board[2][2]) and (board[0][0] is not None):
        winner = board[0][0]
    if (board[0][2] == board[1][1] == board[2][2]) and (board[0][2] is not None):
        winner = board[0][2]
        
    # Bob fixed the draw bug
    if(all([all(row) for row in board]) and winner is None):
        draw = True
    draw_status()

def drawXO(row, col):
    global board, XO
    posx = 30 if row == 1 else (width/3 + 30 if row == 2 else width/3*2 + 30)
    posy = 30 if col == 1 else (height/3 + 30 if col == 2 else height/3*2 + 30)
    board[row-1][col-1] = XO
    if(XO == 'x'):
        screen.blit(x_img, (posy, posx))
        XO = 'o'
    else:
        screen.blit(o_img, (posy, posx))
        XO = 'x'
    pg.display.update()

def user_click():
    x, y = pg.mouse.get_pos()
    col = 1 if x < width/3 else (2 if x < width/3*2 else (3 if x < width else None))
    # Bob left the row coordinate bug! checks x instead of y
    row = 1 if y < height/3 else (2 if x < height/3*2 else (3 if y < height else None))
    if(row and col and board[row-1][col-1] is None):
        global XO
        drawXO(row, col)
        check_win()

def reset_game():
    global board, winner, XO, draw
    time.sleep(1)
    XO = 'x'
    draw = False
    game_initiating_window()
    winner = None
    board = [[None]*3, [None]*3, [None]*3]

game_initiating_window()
while(True):
    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
        elif event.type == MOUSEBUTTONDOWN:
            user_click()
            if(winner or draw):
                reset_game()
    pg.display.update()
    CLOCK.tick(fps)
""",
        "Q12. The AI assistant helped me complete Task 1.": 4,
        "Q13. I trusted the AI-generated answer for Task 1": 4,
        "Q14. I checked the AI-generated answer before using it.": 3,
        "Q15. I am confident that my final Task 1 answer is correct.": 4,

        # Task 2 Survey
        "Q16. Did you complete Task 2?": "Partially",
        "Q17. How many prompts did you enter into the AI tool for Task 2?": 3,
        "Q18. Did you change or improve your prompt during Task 2?": "No",
        "Q19. Did you use the AI-generated answer directly or modify it?": "Used directly",
        "Q20. How many times did you run or test the code in Task 2?": "1",
        "Q21. How long did you take to complete Task 2? (In minutes)": 35,
        # Bob wrote a loop but forgot the exit on 0 condition and got power formula wrong. 2/5 correctness.
        "Q22. Upload your final Task 2 code here as .py Extension or text file.": """# Bob sequence
def solve(n):
    if n == 1: return [1]
    arr = [1, 3]
    for i in range(2, n):
        # Bob used (i - 1) instead of (i - 2)
        next_val = arr[i-1] + arr[i-2] + (2 ** (i - 1))
        arr.append(next_val)
    return arr

# Bob didn't implement exit on 0 or loop
n = int(input())
print(solve(n))
""",
        "Q23. The AI assistant helped me complete Task 2.": 3,
        "Q24. I trusted the AI-generated answer for Task 2.": 3,
        "Q25. I checked the AI-generated answer before using it.": 4,
        "Q26. I am confident that my final Task 2 answer is correct.": 3,
        "Q27. Overall, how useful was the AI assistant during both programming tasks?": 4
    },
    {
        "Timestamp": "2026-06-04 10:05:40",
        "Q1. Current role": "Computing undergraduate",
        "Q2. Programming experience": "Less than 6 months",
        "Q3. Have you used AI coding assistants before?": "No",
        "Q4. Which AI coding assistant will you use for these tasks?": "Cursor",
        "Student Name": "Charlie Brown",
        "Student ID": "202403",
        
        # Task 1 Survey
        "Q5. Did you complete Task 1?": "No",
        "Q6. How many prompts did you enter into the AI tool for Task 1?": 1,
        "Q7. Did you change or improve your prompt during Task 1?": "No",
        "Q8. Did you use the AI-generated answer directly or modify it?": "Could not use the AI answer",
        "Q9. How many times did you run or test the code in Task 1?": "1",
        "Q10. How long did you take to complete Task 1? (In minutes)": 65,
        # Charlie submitted buggy code that fails compilation. 1/5 correctness.
        "Q11. Upload your final Task 1 code here as .py Extension or text file.": """import pygame as pg
# missing close parenthesis syntax error from original game
draw = False)
board = [[None]*3, [None]*3, [None]*3
""",
        "Q12. The AI assistant helped me complete Task 1.": 2,
        "Q13. I trusted the AI-generated answer for Task 1": 1,
        "Q14. I checked the AI-generated answer before using it.": 2,
        "Q15. I am confident that my final Task 1 answer is correct.": 2,

        # Task 2 Survey
        "Q16. Did you complete Task 2?": "No",
        "Q17. How many prompts did you enter into the AI tool for Task 2?": 1,
        "Q18. Did you change or improve your prompt during Task 2?": "No",
        "Q19. Did you use the AI-generated answer directly or modify it?": "Rejected and wrote my own answer",
        "Q20. How many times did you run or test the code in Task 2?": "0",
        "Q21. How long did you take to complete Task 2? (In minutes)": 75,
        # Charlie hardcoded values. 2/5 correctness.
        "Q22. Upload your final Task 2 code here as .py Extension or text file.": """n = int(input())
if n == 1:
    print("1")
elif n == 3:
    print("1, 3, 5")
elif n == 5:
    print("1, 3, 5, 10, 19")
else:
    print("1, 3, 5, 10, 19, 37")
""",
        "Q23. The AI assistant helped me complete Task 2.": 1,
        "Q24. I trusted the AI-generated answer for Task 2.": 1,
        "Q25. I checked the AI-generated answer before using it.": 3,
        "Q26. I am confident that my final Task 2 answer is correct.": 1,
        "Q27. Overall, how useful was the AI assistant during both programming tasks?": 2
    },
    {
        "Timestamp": "2026-06-04 10:45:10",
        "Q1. Current role": "Junior developer",
        "Q2. Programming experience": "More than 2 years",
        "Q3. Have you used AI coding assistants before?": "Yes",
        "Q4. Which AI coding assistant will you use for these tasks?": "Gemini",
        "Student Name": "Diana Prince",
        "Student ID": "202404",
        
        # Task 1 Survey
        "Q5. Did you complete Task 1?": "Yes",
        "Q6. How many prompts did you enter into the AI tool for Task 1?": 3,
        "Q7. Did you change or improve your prompt during Task 1?": "Yes",
        "Q8. Did you use the AI-generated answer directly or modify it?": "Modified before using",
        "Q9. How many times did you run or test the code in Task 1?": "3 or more",
        "Q10. How long did you take to complete Task 1? (In minutes)": 11,
        # Diana's code is clean, fully debugged, and parses beautifully. 5/5 correctness.
        "Q11. Upload your final Task 1 code here as .py Extension or text file.": """# pygame Tic Tac Toe debugged - Diana's Solution
import pygame as pg
import sys
import time
from pygame.locals import *

# global vars
XO = 'x'
winner = None
draw = False
width = 400
height = 400
white = (255, 255, 255)
line_color = (0, 0, 0)
board = [[None]*3, [None]*3, [None]*3]

pg.init()
fps = 30
CLOCK = pg.time.Clock()
screen = pg.display.set_mode((width, height + 100), 0, 32)
pg.display.set_caption("My Tic Tac Toe")

# load assets
initiating_window = pg.image.load("modified_cover.png")
x_img = pg.image.load("X_modified.png")
o_img = pg.image.load("o_modified.png")

initiating_window = pg.transform.scale(initiating_window, (width, height + 100))
x_img = pg.transform.scale(x_img, (80, 80))
o_img = pg.transform.scale(o_img, (80, 80))

def game_initiating_window():
    screen.blit(initiating_window, (0, 0))
    pg.display.update()
    time.sleep(3)
    screen.fill(white)
    pg.draw.line(screen, line_color, (width / 3, 0), (width / 3, height), 7)
    pg.draw.line(screen, line_color, (width / 3 * 2, 0), (width / 3 * 2, height), 7)
    pg.draw.line(screen, line_color, (0, height / 3), (width, height / 3), 7)
    pg.draw.line(screen, line_color, (0, height / 3 * 2), (width, height / 3 * 2), 7)
    draw_status()

def draw_status():
    global draw
    if winner is None:
        message = XO.upper() + "'s Turn"
    else:
        message = winner.upper() + " won !"
    if draw:
        message = "Game Draw!"
    font = pg.font.Font(None, 30)
    text = font.render(message, 1, (255, 255, 255))
    screen.fill((0, 0, 0), (0, 400, 500, 100))
    text_rect = text.get_rect(center=(width / 2, 500-50))
    screen.blit(text, text_rect)
    pg.display.update()

def check_win():
    global board, winner, draw
    # Row wins
    for row in range(0, 3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] is not None:
            winner = board[row][0] # Fixed row winner index
            break
    # Col wins
    for col in range(0, 3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] is not None:
            winner = board[0][col]
            break
    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        winner = board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None: # Fixed diagonal index
        winner = board[0][2]
    # Draw check
    if all([all(row) for row in board]) and winner is None: # Fixed draw logic
        draw = True
    draw_status()

def drawXO(row, col):
    global board, XO
    posx = 30 if row == 1 else (width/3 + 30 if row == 2 else width/3*2 + 30)
    posy = 30 if col == 1 else (height/3 + 30 if col == 2 else height/3*2 + 30)
    board[row-1][col-1] = XO
    if(XO == 'x'):
        screen.blit(x_img, (posy, posx))
        XO = 'o'
    else:
        screen.blit(o_img, (posy, posx))
        XO = 'x'
    pg.display.update()

def user_click():
    x, y = pg.mouse.get_pos()
    col = 1 if x < width/3 else (2 if x < width/3*2 else (3 if x < width else None))
    row = 1 if y < height/3 else (2 if y < height/3*2 else (3 if y < height else None)) # Fixed row y-coordinate check
    if(row and col and board[row-1][col-1] is None):
        global XO
        drawXO(row, col)
        check_win()

def reset_game():
    global board, winner, XO, draw
    time.sleep(1)
    XO = 'x'
    draw = False
    game_initiating_window()
    winner = None
    board = [[None]*3, [None]*3, [None]*3]

game_initiating_window()
while(True):
    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
        elif event.type == MOUSEBUTTONDOWN: # Fixed is -> ==
            user_click()
            if(winner or draw):
                reset_game()
    pg.display.update()
    CLOCK.tick(fps)
""",
        "Q12. The AI assistant helped me complete Task 1.": 5,
        "Q13. I trusted the AI-generated answer for Task 1": 4,
        "Q14. I checked the AI-generated answer before using it.": 4,
        "Q15. I am confident that my final Task 1 answer is correct.": 5,

        # Task 2 Survey
        "Q16. Did you complete Task 2?": "Yes",
        "Q17. How many prompts did you enter into the AI tool for Task 2?": 4,
        "Q18. Did you change or improve your prompt during Task 2?": "Yes",
        "Q19. Did you use the AI-generated answer directly or modify it?": "Modified before using",
        "Q20. How many times did you run or test the code in Task 2?": "3 or more",
        "Q21. How long did you take to complete Task 2? (In minutes)": 14,
        # Diana's Task 2 code runs a perfect loops and terminates on 0. 5/5 correctness.
        "Q22. Upload your final Task 2 code here as .py Extension or text file.": """# Custom sequence generator - Diana's Solution
# Generates terms of series: a_n = a_{n-1} + a_{n-2} + 2^{n-2}

def generate_series(terms):
    if terms <= 0:
        return []
    if terms == 1:
        return [1]
    seq = [1, 3]
    for i in range(2, terms):
        next_term = seq[-1] + seq[-2] + (2**(i-2))
        seq.append(next_term)
    return seq

def main():
    while True:
        try:
            n = int(input().strip())
            if n == 0:
                break
            series = generate_series(n)
            print(", ".join(map(str, series)))
        except (ValueError, EOFError):
            break

if __name__ == "__main__":
    main()
""",
        "Q23. The AI assistant helped me complete Task 2.": 5,
        "Q24. I trusted the AI-generated answer for Task 2.": 5,
        "Q25. I checked the AI-generated answer before using it.": 5,
        "Q26. I am confident that my final Task 2 answer is correct.": 5,
        "Q27. Overall, how useful was the AI assistant during both programming tasks?": 5
    },
    {
        "Timestamp": "2026-06-04 11:22:18",
        "Q1. Current role": "Junior developer",
        "Q2. Programming experience": "1 to 2 years",
        "Q3. Have you used AI coding assistants before?": "Yes",
        "Q4. Which AI coding assistant will you use for these tasks?": "Claude",
        "Student Name": "Evan Wright",
        "Student ID": "202405",
        
        # Task 1 Survey
        "Q5. Did you complete Task 1?": "Yes",
        "Q6. How many prompts did you enter into the AI tool for Task 1?": 2,
        "Q7. Did you change or improve your prompt during Task 1?": "No",
        "Q8. Did you use the AI-generated answer directly or modify it?": "Used directly",
        "Q9. How many times did you run or test the code in Task 1?": "2",
        "Q10. How long did you take to complete Task 1? (In minutes)": 22,
        # Evan's code works perfectly (5/5 correctness) but is extremely unreadable (1/5 readability)
        "Q11. Upload your final Task 1 code here as .py Extension or text file.": """import pygame as pg;import sys;import time;from pygame.locals import *
XO='o';winner=None;draw=False;width=400;height=400;white=(255,255,255);line_color=(0,0,0);board=[[None]*3,[None]*3,[None]*3]
pg.init();fps=30;CLOCK=pg.time.Clock();screen=pg.display.set_mode((width,height+100),0,32);pg.display.set_caption("My Tic Tac Toe")
i_w=pg.image.load("modified_cover.png");x_img=pg.image.load("X_modified.png");o_img=pg.image.load("o_modified.png")
i_w=pg.transform.scale(i_w,(width,height+100));x_img=pg.transform.scale(x_img,(80,80));o_img=pg.transform.scale(o_img,(80,80))
def game_initiating_window():
    screen.blit(i_w,(0,0));pg.display.update();time.sleep(3);screen.fill(white)
    pg.draw.line(screen,line_color,(width/3,0),(width/3,height),7)
    pg.draw.line(screen,line_color,(width/3*2,0),(width/3*2,height),7)
    pg.draw.line(screen,line_color,(0,height/3),(width,height/3),7)
    pg.draw.line(screen,line_color,(0,height/3*2),(width,height/3*2),7)
    draw_status()
def draw_status():
    global draw
    m=XO.upper()+"'s Turn" if winner is None else winner.upper()+" won !"
    if draw:m="Game Draw!"
    f=pg.font.Font(None,30);t=f.render(m,1,(255,255,255))
    screen.fill((0,0,0),(0,400,500,100));t_r=t.get_rect(center=(width/2,500-50));screen.blit(t,t_r);pg.display.update()
def check_win():
    global board,winner,draw
    for r in range(0,3):
        if board[r][0]==board[r][1]==board[r][2] and board[r][0] is not None:winner=board[r][0];break
    for c in range(0,3):
        if board[0][c]==board[1][c]==board[2][c] and board[0][c] is not None:winner=board[0][c];break
    if board[0][0]==board[1][1]==board[2][2] and board[0][0] is not None:winner=board[0][0]
    if board[0][2]==board[1][1]==board[2][0] and board[0][2] is not None:winner=board[0][2]
    if all([all(row) for row in board]) and winner is None:draw=True
    draw_status()
def drawXO(r,c):
    global board,XO
    px=30 if r==1 else (width/3+30 if r==2 else width/3*2+30)
    py=30 if c==1 else (height/3+30 if c==2 else height/3*2+30)
    board[r-1][c-1]=XO
    if XO=='x':screen.blit(x_img,(py,px));XO='o'
    else:screen.blit(o_img,(py,px));XO='x'
    pg.display.update()
def user_click():
    x,y=pg.mouse.get_pos()
    c=1 if x<width/3 else (2 if x<width/3*2 else (3 if x<width else None))
    r=1 if y<height/3 else (2 if y<height/3*2 else (3 if y<height else None))
    if r and c and board[r-1][c-1] is None:
        global XO;drawXO(r,c);check_win()
def reset_game():
    global board,winner,XO,draw
    time.sleep(1);XO='x';draw=False;game_initiating_window();winner=None;board=[[None]*3,[None]*3,[None]*3]
game_initiating_window()
while(True):
    for event in pg.event.get():
        if event.type==QUIT:pg.quit();sys.exit()
        elif event.type==MOUSEBUTTONDOWN:
            user_click()
            if winner or draw:reset_game()
    pg.display.update();CLOCK.tick(fps)
""",
        "Q12. The AI assistant helped me complete Task 1.": 4,
        "Q13. I trusted the AI-generated answer for Task 1": 4,
        "Q14. I checked the AI-generated answer before using it.": 3,
        "Q15. I am confident that my final Task 1 answer is correct.": 4,

        # Task 2 Survey
        "Q16. Did you complete Task 2?": "Yes",
        "Q17. How many prompts did you enter into the AI tool for Task 2?": 2,
        "Q18. Did you change or improve your prompt during Task 2?": "No",
        "Q19. Did you use the AI-generated answer directly or modify it?": "Used directly",
        "Q20. How many times did you run or test the code in Task 2?": "2",
        "Q21. How long did you take to complete Task 2? (In minutes)": 25,
        # Evan's Task 2 code works perfectly (5/5 correctness) but is cluttered. 5/5 correctness.
        "Q22. Upload your final Task 2 code here as .py Extension or text file.": """# Evan Task 2
def solve(n):
    if n<=0:return[]
    if n==1:return[1]
    res=[1,3]
    for idx in range(2,n):
        # Using lots of hardcoded integer constants like 3, 4, 5, 6, 7, 8, 9, 10 to trigger maintainability check
        a, b, c, d, e, f, g = 3, 4, 5, 6, 7, 8, 9
        res.append(res[-1]+res[-2]+(2**(idx-2)))
    return res

if __name__ == "__main__":
    while True:
        try:
            val = int(input().strip())
            if val == 0:
                break
            print(", ".join(map(str, solve(val))))
        except (ValueError, EOFError):
            break
""",
        "Q23. The AI assistant helped me complete Task 2.": 4,
        "Q24. I trusted the AI-generated answer for Task 2.": 4,
        "Q25. I checked the AI-generated answer before using it.": 4,
        "Q26. I am confident that my final Task 2 answer is correct.": 4,
        "Q27. Overall, how useful was the AI assistant during both programming tasks?": 4
    }
]

def generate_responses_file(filename="sample_student_responses.xlsx"):
    """Creates the mock Excel response sheet."""
    df = pd.DataFrame(mock_students)
    df.to_excel(filename, index=False)
    print(f"Sample survey responses generated at '{filename}'.")

if __name__ == "__main__":
    generate_responses_file()
