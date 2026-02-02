import tkinter as tk
import re

def check_password_strength():
    password = entry.get()
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add an uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add a lowercase letter")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add a number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add a special character")

    if score <= 2:
        strength = "Weak"
        color = "red"
    elif score <= 4:
        strength = "Medium"
        color = "orange"
    else:
        strength = "Strong"
        color = "green"

    strength_label.config(text=f"Strength: {strength}", fg=color)

    if feedback:
        feedback_label.config(text="• " + "\n• ".join(feedback))
    else:
        feedback_label.config(text="Great password!")

# GUI setup
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x300")
root.resizable(False, False)

title = tk.Label(root, text="Password Strength Checker", font=("Arial", 14, "bold"))
title.pack(pady=10)

entry = tk.Entry(root, show="*", width=30)
entry.pack(pady=10)

check_button = tk.Button(root, text="Check Strength", command=check_password_strength)
check_button.pack(pady=10)

strength_label = tk.Label(root, text="Strength: ", font=("Arial", 12))
strength_label.pack(pady=5)

feedback_label = tk.Label(root, text="", justify="left")
feedback_label.pack(pady=5)

root.mainloop()
