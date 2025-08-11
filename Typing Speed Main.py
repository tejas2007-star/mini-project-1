import tkinter as tk
import time
import random

# Sample sentences to type
sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Python is a powerful and easy to learn programming language.",
    "Typing speed depends on practice and accuracy.",
    "Time waits for no one, so use it wisely.",
    "Success comes to those who work hard every day."
]

class TypingSpeedTester:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Tester")
        self.root.geometry("800x450")

        self.sentence = ""
        self.start_time = 0
        self.end_time = 0
        self.running = False

        # Title
        tk.Label(root, text="Typing Speed Tester", font=("Helvetica", 18, "bold")).pack(pady=10)

        # Choice section at top
        tk.Label(root, text="Choose: Paragraph / Sentence", font=("Helvetica", 12)).pack(pady=5)
        self.type_choice = tk.StringVar(value="Sentence")
        tk.Radiobutton(root, text="Sentence", variable=self.type_choice, value="Sentence").pack()
        tk.Radiobutton(root, text="Paragraph", variable=self.type_choice, value="Paragraph").pack()

        # Display sentence
        self.display_sentence = tk.Label(root, text="", font=("Helvetica", 14), wraplength=700)
        self.display_sentence.pack(pady=10)

        # Input box
        self.input_entry = tk.Entry(root, width=80, font=("Helvetica", 14), state="disabled")
        self.input_entry.pack(pady=10)
        self.input_entry.bind("<Return>", self.check_result)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Start", command=self.start_test,
                  font=("Helvetica", 12, "bold"), fg="white", bg="green").grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="Stop", command=self.check_result,
                  font=("Helvetica", 12, "bold"), fg="white", bg="red").grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="Reset", command=self.reset_test,
                  font=("Helvetica", 12, "bold"), fg="white", bg="black").grid(row=0, column=2, padx=10)

        # Results
        self.result_label = tk.Label(root, text="", font=("Helvetica", 14))
        self.result_label.pack(pady=10)

        self.feedback_label = tk.Label(root, text="", font=("Helvetica", 14, "bold"), fg="blue")
        self.feedback_label.pack(pady=5)

    def start_test(self):
        if self.type_choice.get() == "Sentence":
            self.sentence = random.choice(sentences)
        else:
            self.sentence = " ".join(random.choices(sentences, k=3))

        self.display_sentence.config(text=self.sentence)
        self.input_entry.delete(0, tk.END)
        self.result_label.config(text="")
        self.feedback_label.config(text="")
        self.start_time = time.time()
        self.running = True
        self.input_entry.config(state="normal")
        self.input_entry.focus()

    def check_result(self, event=None):
        if not self.running:
            return
        self.running = False
        self.end_time = time.time()

        typed_text = self.input_entry.get()
        elapsed_time = self.end_time - self.start_time
        elapsed_time = max(elapsed_time, 0.01)  # avoid division by zero

        # WPM
        word_count = len(typed_text.split())
        wpm = round((word_count / elapsed_time) * 60, 2)

        # Accuracy
        correct_chars = sum(1 for i, c in enumerate(typed_text) if i < len(self.sentence) and c == self.sentence[i])
        accuracy = round((correct_chars / len(self.sentence)) * 100, 2)

        # Show results
        self.result_label.config(text=f"Time: {elapsed_time:.2f}s | Speed: {wpm} WPM | Accuracy: {accuracy}%")

        # Feedback
        if accuracy >= 90 and wpm >= 50:
            feedback = "Excellent! 🚀"
        elif accuracy >= 80 and wpm >= 40:
            feedback = "Good! 👍"
        elif accuracy >= 60:
            feedback = "Average 😐"
        else:
            feedback = "Bad 😢 Keep practicing!"
        self.feedback_label.config(text=feedback)

        self.input_entry.config(state="disabled")

    def reset_test(self):
        """Reset everything to start over"""
        self.display_sentence.config(text="")
        self.input_entry.config(state="normal")  
        self.input_entry.delete(0, tk.END)      
        self.input_entry.config(state="disabled")  
        self.result_label.config(text="")
        self.feedback_label.config(text="")
        self.start_time = 0
        self.end_time = 0
        self.running = False

        
root = tk.Tk()
app = TypingSpeedTester(root)
root.mainloop()
