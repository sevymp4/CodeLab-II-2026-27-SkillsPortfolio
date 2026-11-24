import random
import tkinter as tk


QUESTION_COUNT = 10
DIFFICULTIES = {
    "Easy": (1, 9),
    "Moderate": (10, 99),
    "Advanced": (1000, 9999),
}

BACKGROUND = "#F9F4D3"
CARD = "#FFFFFF"
INK = "#797979"
BUTTON = "#C0B8A7"

score = 0
question_number = 0
attempts = 0
difficulty = ""
correct_answer = 0
accepting_answer = True
score_history = []
score_recorded = False


root = tk.Tk()
root.title("Math Quiz")
root.geometry("560x430")
root.resizable(False, False)
root.configure(bg=BACKGROUND)


card = tk.Canvas(
    root, width=520, height=390, bg=BACKGROUND, highlightthickness=0
)
card.pack(expand=True)
card.create_rectangle(10, 10, 510, 380, fill="#D8D2BE", outline="#D8D2BE")
card.create_rectangle(0, 0, 500, 370, fill=CARD, outline=CARD)

content = tk.Frame(card, bg=CARD)
card.create_window(250, 185, width=470, height=340, window=content)


class Button(tk.Canvas):
    def __init__(self, parent, text, command, width=220, height=52, color=BUTTON):
        super().__init__(
            parent, width=width, height=height, bg=CARD,
            highlightthickness=0, cursor="hand2"
        )
        self.command = command
        self.width = width
        self.height = height
        self.color = color
        self.text = text
        self.draw(color)
        self.bind("<Enter>", lambda event: self.draw(color))
        self.bind("<Leave>", lambda event: self.draw(color))
        self.bind("<Button-1>", lambda event: command())

    def draw(self, color):
        radius = 14
        w, h = self.width, self.height
        self.delete("all")
        self.create_rectangle(radius, 0, w - radius, h, fill=color, outline=color)
        self.create_rectangle(0, radius, w, h - radius, fill=color, outline=color)
        self.create_oval(0, 0, radius * 2, radius * 2, fill=color, outline=color)
        self.create_oval(w - radius * 2, 0, w, radius * 2, fill=color, outline=color)
        self.create_oval(0, h - radius * 2, radius * 2, h, fill=color, outline=color)
        self.create_oval(w - radius * 2, h - radius * 2, w, h, fill=color, outline=color)
        self.create_text(w / 2, h / 2, text=self.text, fill="white",
                          font=("Arial", 16, "bold"))


def clear():
    for widget in content.winfo_children():
        widget.destroy()


def label(text, size=16, bold=False):
    weight = "bold" if bold else "normal"
    return tk.Label(content, text=text, bg=CARD, fg=INK,
                    font=("Arial", size, weight))


def displayMainMenu():
    clear()
    label("Maths Quiz", 28, True).pack(pady=(30, 28))
    Button(content, "Start Quiz", displayMenu, 260, 56).pack(pady=7)
    Button(content, "Final Scores", displayScoreHistory, 260, 56).pack(pady=7)
    Button(content, "Quit", root.destroy, 260, 56).pack(pady=7)


def displayMenu():
    """Display the difficulty level menu."""
    clear()
    label("Choose a Difficulty", 24, True).pack(pady=(12, 18))

    colors = {
        "Easy": "#78B86A",
        "Moderate": "#E5C84B",
        "Advanced": "#D86C6C",
    }
    for level in ("Easy", "Moderate", "Advanced"):
        minimum, maximum = DIFFICULTIES[level]
        text = f"{level} ({minimum}-{maximum})"
        Button(
            content, text, lambda choice=level: start_quiz(choice),
            280, 58, colors[level]
        ).pack(pady=5)

    Button(content, "Main Menu", displayMainMenu, 220, 48).pack(pady=(10, 0))


def displayScoreHistory():
    clear()
    label("Final Scores", 26, True).pack(pady=(20, 24))

    if not score_history:
        label("No completed quizzes yet.", 15).pack(pady=12)
    else:
        for index, result in enumerate(score_history, 1):
            label(
                f"Test {index}: {result['difficulty']} - "
                f"{result['score']}/100 ({result['rank']})",
                15,
            ).pack(pady=5)

    Button(content, "Main Menu", displayMainMenu, 240, 52).pack(pady=20)


def randomInt(minimum, maximum):
    """Return a random integer within the requested range."""
    return random.randint(minimum, maximum)


def decideOperation():
    """Randomly return an addition or subtraction symbol."""
    return random.choice(("+", "-"))


def displayProblem(number1, number2, operation):
    """Display a problem and accept the player's answer."""
    global correct_answer, answer_entry, feedback_label, accepting_answer

    clear()
    accepting_answer = True
    correct_answer = number1 + number2 if operation == "+" else number1 - number2

    label(f"Question {question_number + 1} of {QUESTION_COUNT}", 15).pack(pady=(8, 10))
    label(f"{number1} {operation} {number2} =", 34, True).pack(pady=(12, 12))

    answer_entry = tk.Entry(content, font=("Arial", 22), justify="center", width=12)
    answer_entry.pack(pady=6)
    answer_entry.bind("<Return>", submitAnswer)

    feedback_label = label("", 14)
    feedback_label.pack(pady=6)

    Button(content, "Submit Answer", submitAnswer, 180, 46).pack(pady=5)
    label(f"Score: {score}/100", 14).pack(pady=(8, 2))
    Button(content, "Main Menu", displayMainMenu, 180, 46).pack(pady=4)
    answer_entry.focus_set()


def isCorrect(user_answer, correct_answer_value):
    """Check an answer and display a short response."""
    if user_answer == correct_answer_value:
        feedback_label.config(text="Correct!", fg="#4D8F41")
        return True
    feedback_label.config(text="Incorrect. You have one more chance.", fg="#B86A32")
    return False


def start_quiz(selected_difficulty):
    global difficulty, score, question_number, attempts, score_recorded
    difficulty = selected_difficulty
    score = 0
    question_number = 0
    attempts = 0
    score_recorded = False
    next_problem()


def next_problem():
    if question_number >= QUESTION_COUNT:
        displayResults(score)
        return

    global attempts
    attempts = 0
    minimum, maximum = DIFFICULTIES[difficulty]
    number1 = randomInt(minimum, maximum)
    number2 = randomInt(minimum, maximum)
    displayProblem(number1, number2, decideOperation())


def submitAnswer(event=None):
    global score, question_number, attempts, accepting_answer

    if not accepting_answer:
        return

    try:
        answer = int(answer_entry.get().strip())
    except ValueError:
        feedback_label.config(text="Please enter a whole number.", fg="#B86A32")
        return

    if isCorrect(answer, correct_answer):
        accepting_answer = False
        score += 10 if attempts == 0 else 5
        question_number += 1
        root.after(500, next_problem)
        return

    attempts += 1
    if attempts == 1:
        answer_entry.delete(0, tk.END)
        answer_entry.focus_set()
        return

    accepting_answer = False
    feedback_label.config(
        text=f"Out of tries. The answer was {correct_answer}.",
        fg="#B86A32",
    )
    question_number += 1
    root.after(900, next_problem)


def displayResults(final_score):
    """Display the final score and rank."""
    global score_recorded
    clear()

    if final_score > 90:
        rank = "A+"
    elif final_score >= 80:
        rank = "A"
    elif final_score >= 70:
        rank = "B"
    elif final_score >= 60:
        rank = "C"
    elif final_score >= 50:
        rank = "D"
    else:
        rank = "F"

    if not score_recorded:
        score_history.append({
            "difficulty": difficulty,
            "score": final_score,
            "rank": rank,
        })
        score_recorded = True

    label("Quiz Complete", 26, True).pack(pady=(22, 16))
    label(f"Your score: {final_score}/100", 20, True).pack(pady=8)
    label(f"Rank: {rank}", 20, True).pack(pady=8)
    label("Would you like to play again?", 15).pack(pady=(18, 10))

    buttons = tk.Frame(content, bg=CARD)
    buttons.pack()
    Button(buttons, "Final Scores", displayScoreHistory, 150, 52).pack(side="left", padx=5)
    Button(buttons, "Play Again", displayMenu, 150, 52).pack(side="left", padx=5)
    Button(buttons, "Exit", root.destroy, 150, 52).pack(side="left", padx=5)


if __name__ == "__main__":
    displayMainMenu()
    root.mainloop()
