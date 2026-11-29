import tkinter as tk
import random
import time

# List of words
words = [
    "python", "computer", "keyboard", "coding", "window",
    "monitor", "mouse", "screen", "game", "challenge",
    "school", "science", "project", "internet", "laptop"
]

score = 0
time_left = 60

start_time = time.time()
characters_typed = 0

def new_word():
    global current_word
    current_word = random.choice(words)
    word_label.config(text=current_word)


def check_word(event=None):
    global score, characters_typed

    if entry.get().strip().lower() == current_word:
        score += 1
        characters_typed += len(current_word)

        score_label.config(text=f"Score: {score}")

        minutes = (time.time() - start_time) / 60
        if minutes > 0:
            wpm = (characters_typed / 5) / minutes
            wpm_label.config(text=f"WPM: {wpm:.1f}")

    entry.delete(0, tk.END)
    new_word()


def countdown():
    global time_left

    if time_left > 0:
        time_left -= 1
        timer_label.config(text=f"Time: {time_left}")
        root.after(1000, countdown)
    else:
        word_label.config(text="Game Over!")
        entry.config(state="disabled")

# Window
root = tk.Tk()
root.title("Typing Game")
root.geometry("500x300")
root.resizable(False, False)

title = tk.Label(root, text="Typing Game", font=("Arial", 22, "bold"))
title.pack(pady=10)

score_label = tk.Label(root, text="Score: 0", font=("Arial", 14))
score_label.pack()

timer_label = tk.Label(root, text="Time: 60", font=("Arial", 14))
timer_label.pack()

wpm_label = tk.Label(root, text="WPM: 0.0", font=("Arial", 14))
wpm_label.pack()

word_label = tk.Label(root, text="", font=("Arial", 28), fg="blue")
word_label.pack(pady=20)

entry = tk.Entry(root, font=("Arial", 18), justify="center")
entry.pack()
entry.focus()

submit = tk.Button(root, text="Submit", command=check_word)
submit.pack(pady=10)

entry.bind("<Return>", check_word)

new_word()
countdown()

root.mainloop()