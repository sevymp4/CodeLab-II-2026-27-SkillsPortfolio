import random
import tkinter as tk
from pathlib import Path


BACKGROUND = "#F9F4D3"
CARD = "#FFFFFF"
INK = "#797979"
BUTTON = "#C0B8A7"


root = tk.Tk()
root.title("Alexa Tell Me a Joke")
root.geometry("600x500")
root.resizable(False, False)
root.configure(bg=BACKGROUND)

card = tk.Canvas(
    root,
    width=560,
    height=460,
    bg=BACKGROUND,
    highlightthickness=0,
)
card.pack(expand=True)
card.create_rectangle(10, 10, 550, 450, fill="#D8D2BE", outline="#D8D2BE")
card.create_rectangle(0, 0, 540, 440, fill=CARD, outline=CARD)

content = tk.Frame(card, bg=CARD)
card.create_window(270, 220, width=510, height=410, window=content)

setup_text = tk.StringVar(value="Alexa is ready.")
punchline_text = tk.StringVar(value="")
jokes = []


def load_jokes():
    joke_file = Path(__file__).resolve().parent.parent / "randomJokes.txt"
    with joke_file.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if "?" in line:
                setup, punchline = line.split("?", 1)
                jokes.append((setup + "?", punchline))


class RoundedButton(tk.Canvas):
    def __init__(self, parent, text, command, width=220, height=52, color=BUTTON):
        super().__init__(
            parent,
            width=width,
            height=height,
            bg=CARD,
            highlightthickness=0,
            cursor="hand2",
        )
        self.command = command
        self.width = width
        self.height = height
        self.text = text
        self.draw(color)
        self.bind("<Enter>", lambda event: self.draw(color))
        self.bind("<Leave>", lambda event: self.draw(color))
        self.bind("<Button-1>", lambda event: command())

    def draw(self, color):
        radius = 14
        w = self.width
        h = self.height
        self.delete("all")
        self.create_rectangle(radius, 0, w - radius, h, fill=color, outline=color)
        self.create_rectangle(0, radius, w, h - radius, fill=color, outline=color)
        for x1, y1, x2, y2 in (
            (0, 0, radius * 2, radius * 2),
            (w - radius * 2, 0, w, radius * 2),
            (0, h - radius * 2, radius * 2, h),
            (w - radius * 2, h - radius * 2, w, h),
        ):
            self.create_oval(x1, y1, x2, y2, fill=color, outline=color)
        self.create_text(
            w / 2,
            h / 2,
            text=self.text,
            fill="white",
            font=("Arial", 16, "bold"),
        )


def clear_punchline():
    punchline_text.set("")


def tell_joke():
    if not jokes:
        setup_text.set("No jokes could be loaded.")
        clear_punchline()
        return

    setup, punchline = random.choice(jokes)
    setup_text.set(setup)
    punchline_text.set(punchline)
    clear_punchline()


def show_punchline():
    if setup_text.get() == "Alexa is ready.":
        punchline_text.set("Ask Alexa for a joke first.")
    elif setup_text.get() == "No jokes could be loaded.":
        return
    else:
        for setup, punchline in jokes:
            if setup == setup_text.get():
                punchline_text.set(punchline)
                break


setup_label = tk.Label(
    content,
    textvariable=setup_text,
    bg=CARD,
    fg=INK,
    font=("Arial", 21, "bold"),
    wraplength=450,
    justify="center",
)
setup_label.pack(pady=(42, 16))

punchline_label = tk.Label(
    content,
    textvariable=punchline_text,
    bg=CARD,
    fg=INK,
    font=("Arial", 19),
    wraplength=450,
    justify="center",
)
punchline_label.pack(pady=(0, 16))

buttons = tk.Frame(content, bg=CARD)
buttons.pack()

RoundedButton(
    buttons,
    "Alexa tell me a Joke",
    tell_joke,
    250,
    52,
).pack(pady=6)
RoundedButton(
    buttons,
    "Show Punchline",
    show_punchline,
    250,
    52,
).pack(pady=6)

bottom_buttons = tk.Frame(content, bg=CARD)
bottom_buttons.pack(pady=8)
RoundedButton(
    bottom_buttons,
    "Next Joke",
    tell_joke,
    180,
    46,
).pack(side="left", padx=8)
RoundedButton(
    bottom_buttons,
    "Quit",
    root.destroy,
    180,
    46,
).pack(side="left", padx=8)

load_jokes()
root.mainloop()
