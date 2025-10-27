import tkinter as tk
from tkinter import messagebox
import random

questions = [
    {
        "Question": "What is your name?",
        "Options": ["lol", "hm", "hhru", "fff"],
        "Answer": "<NAME>",

    },
    {
        "Question": "What is the average age?",
        "Options": ["lol", "hm", "hhru", "fff"],
        "Answer": "<AGE>"

    },
    {
        "Question": "What is the average date?",
        "Options": ["lol", "hm", "hhru", "fff"],
        "Answer": "<date>"
    },
    {
        "Question": "What is the average month?",
        "Options": ["lol", "hm", "hhru", "fff"],
        "Answer": "<month>"
    },
    {
        "Question": "What is the average year?",
        "Options": ["lol", "hm", "hhru", "fff"],
        "Answer": "<year>"
    }
]

class Quiz:
    def __init__(self, root):
        self.root = root
        self.root.title("The Fab Four")
        self.root.geometry("500x400")

        self.score = 0
        self.current_question_index = 0
        random.shuffle(questions)

        self.question_label = tk.Label(root, text="", wraplength = 480, font=("Helvetica", 14))
        self.question_label.pack(pady = 20)

        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(pady = 10)

        self.answer_buttons = []
        for i in range(5):
            button = tk.Button(self.buttons_frame, text="", font=("Helvetica", 12), width=30, command = lambda i=i: self.check_answer(i))
            button.pack(pady=5)
            self.answer_buttons.append(button)

        # Label to show feedback (Correct/Incorrect)

            self.feedback_label = tk.Label(root, text="", font=("Helvetica", 12, "bold"))
            self.feedback_label.pack(pady=10)

        # Button to go to the next question

            self.next_button = tk.Button(root, text="Next", command = self.next_question(), state = "disabled")
            self.next_button.pack(pady = 10)

        # Start the quiz by loading the first question
            self.load_question()

    def load_question (self):
        if self.current_question_index < len (questions):
            q_data = questions[self.current_question_index]
            self.question_label.config(text=q_data["question"])
            options = q_data["options"]

            for i in range(4):
                self.answer_buttons[i].config(text = options[i], state = tk.NORMAL, bg = "SystemButtonFace")
                self.feedback_label.config(text="")
                self.next_button.config(state = "disabled")

        else:
            self.show_results()

    def check_answer (self, selected_option_index):
        q_data = questions [self.current_question_index]
        selected_answer = self.answer_buttons(selected_option_index).cget("text")
        correct_answer = q_data["answer"]

        for button in self.answer_buttons:
            button.config(state = tk.DISABLED)

#Provide visual feedback

        if selected_answer == correct_answer:
            self.score += 1
            self.feedback_label.config(text="Correct!", fg="green")

            self.answer_buttons [selected_option_index].config(bg="lightgreen")
        else:
            self.feedback_label.config(text = f"Incorrect! The answer is (correct answer)", fg="red")
            self.answer_buttons = [selected_option_index].config(bg="salmon")

            self.next_button.config(state = tk.NORMAL)

def next_question(self):
    self.current_question_index += 1
    self.load_question()

def show_results(self):

    messagebox.showinfo ("Quiz Over", f"You have completed the quiz!\n\nYour final score is: {self.score}/{len(questions)}")
    self.root.destroy()

if __name__ == "__main__":
    try:
        root = tk.Tk()
        app =Quiz(root)
        root.mainloop()
    except Exception as e:
        print(f"An error has occurred: {e}")