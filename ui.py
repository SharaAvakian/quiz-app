
import tkinter as tk
from tkinter import *
from tkinter import messagebox
from quiz_brain import QuizBrain
THEME_COLOR = "#375362"

class QuizUI:
    def __init__(self, quiz_brain: QuizBrain, root):
        self.quiz = quiz_brain
        self.root = root
        self.root.title("Quizzler")
        self.root.config(padx=20, pady=20, bg=THEME_COLOR)
        # Score Label
        self.score_label = tk.Label(
            text="Score: 0",
            fg="white",
            bg=THEME_COLOR,
            font=("Arial", 12, "bold")
        )
        self.score_label.grid(row=0, column=1, sticky="e")

        # Canvas for question text
        self.canvas = tk.Canvas(
            width=300,
            height=250,
            bg="white",
            highlightthickness=0
        )
        self.question_text = self.canvas.create_text(
            150, 125,
            width=280,
            text="Question text goes here",
            fill=THEME_COLOR,
            font=("Arial", 16, "italic")
        )
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        # Load button images
        self.true_image = PhotoImage(file="images/true.png")
        self.false_image = PhotoImage(file="images/false.png")

        # True button
        self.true_button = tk.Button(
            image=self.true_image,
            highlightthickness=0,
            command=self.true_pressed,
            bg=THEME_COLOR,
            bd=0,
            activebackground=THEME_COLOR
        )
        self.true_button.grid(row=2, column=0, padx=20, pady=20)

        # False button
        self.false_button = tk.Button(
            image=self.false_image,
            highlightthickness=0,
            command=self.false_pressed,
            bg=THEME_COLOR,
            bd=0,
            activebackground=THEME_COLOR
        )

        self.false_button.grid(row=2, column=1, padx=20, pady=20)

        self.get_next_question()

    def get_next_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score_label.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas.itemconfig(self.question_text, text="You've reached the end of the quiz!")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def true_pressed(self):
        self.give_feedback(self.quiz.check_answer("True"))

    def false_pressed(self):
        self.give_feedback(self.quiz.check_answer("False"))

    def give_feedback(self, is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.root.after(1000, self.get_next_question)

