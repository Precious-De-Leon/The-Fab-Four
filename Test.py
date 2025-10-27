import tkinter as tk
from tkinter import messagebox
import random

questions = [
    {
        "question": "What is your name?",
        "options": ["lol", "hm", "hhru", "fff"],
        "answer": "<NAME>",
    },
    {
        "question": "What is the average age?",
        "options": ["lol", "hm", "hhru", "fff"],
        "answer": "<AGE>",
    },
    {
        "question": "What is the average date?",
        "options": ["lol", "hm", "hhru", "fff"],
        "answer": "<date>",
    },
    {
        "question": "What is the average month?",
        "options": ["lol", "hm", "hhru", "fff"],
        "answer": "<month>",
    },
    {
        "question": "What is the average year?",
        "options": ["lol", "hm", "hhru", "fff"],
        "answer": "<year>",
    },
]

main_window = tk.Tk()
main_window.title("The Fab Four")
main_window.geometry("500x400")
main_window.resizable(False, False)

title_label = tk.Label(main_window, text="Welcome to the Titan Quiz Trivia", wraplength=480, font=("Helvetica", 20, "bold"))
title_label.pack(pady=20)

desc_label = tk.Label(main_window, text="Choose on the selected topics below to begin:", wraplength=480, font=("Helvetica", 15))
desc_label.pack(pady=10)

button = tk.Button(main_window, text="Movie", command=main_window.deiconify)
button.pack(pady=10, padx=10)

button = tk.Button(main_window, text="Quit", command=main_window.destroy)
button.pack(pady=10, padx=10)



class Quiz:
    def __init__(self, root):
        root.withdraw()
        self.root = root
        self.root.title("The Fab Four")
        self.root.geometry("500x400")

        self.score = 0
        self.current_question_index = 0
        random.shuffle(questions)

        # Question label
        self.question_label = tk.Label(
            root, text="", wraplength=480, font=("Helvetica", 14)
        )
        self.question_label.pack(pady=20)

        # Frame for answer buttons
        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(pady=10)

        self.answer_buttons = []
        for i in range(4):
            button = tk.Button(
                self.buttons_frame,
                text="",
                font=("Helvetica", 12),
                width=30,
                command=lambda i=i: self.check_answer(i),
            )
            button.pack(pady=5)
            self.answer_buttons.append(button)

        # Feedback label
        self.feedback_label = tk.Label(root, text="", font=("Helvetica", 12, "bold"))
        self.feedback_label.pack(pady=10)

        # Next button
        self.next_button = tk.Button(root, text="Next", command=self.next_question, state="disabled")
        self.next_button.pack(pady=10)

        # Start quiz
        self.load_question()

    def load_question(self):
        if self.current_question_index < len(questions):
            q_data = questions[self.current_question_index]
            self.question_label.config(text=q_data["question"])
            options = q_data["options"]

            for i in range(4):
                self.answer_buttons[i].config(
                    text=options[i], state=tk.NORMAL, bg="SystemButtonFace"
                )

            self.feedback_label.config(text="")
            self.next_button.config(state="disabled")
        else:
            self.show_results()

    def check_answer(self, selected_option_index):
        q_data = questions[self.current_question_index]
        selected_answer = self.answer_buttons[selected_option_index].cget("text")
        correct_answer = q_data["answer"]

        # Disable all buttons
        for button in self.answer_buttons:
            button.config(state=tk.DISABLED)

        # Provide feedback
        if selected_answer == correct_answer:
            self.score += 1
            self.feedback_label.config(text="Correct!", fg="green")
            self.answer_buttons[selected_option_index].config(bg="lightgreen")
        else:
            self.feedback_label.config(
                text=f"Incorrect! The correct answer is {correct_answer}", fg="red"
            )
            self.answer_buttons[selected_option_index].config(bg="salmon")

        self.next_button.config(state="normal")

    def next_question(self):
        self.current_question_index += 1
        self.load_question()

    def show_results(self):
        result_window = tk.Tk()
        main_window.title("The Fab Four")
        main_window.geometry("500x400")
        main_window.resizable(False, False)
        quiz_label = tk.Label(text="Quiz Over", wraplength=480, font=("Helvetica", 14))
        quiz_label.pack(pady=20)
        result_label = tk.Label(text=f"You have completed the quiz!\n\nYour final score is: {self.score}/{len(questions)}", wraplength=480, font=("Helvetica", 14))
        result_label.pack(pady=20)
        submit_button = tk.Button(result_window, text="Submit", command=main_window.deiconify)
        submit_button.pack(pady=10, padx=10)

        self.root.destroy()


if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = Quiz(root)
        root.mainloop()
    except Exception as e:
        print(f"An error has occurred: {e}")