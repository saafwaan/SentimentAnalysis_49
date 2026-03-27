import os
import tkinter as tk
from tkinter import messagebox
from sentiment import analyze_sentiment
from PIL import ImageGrab

def analyze_action():
    input_text = text_area.get("1.0", tk.END).strip()
    if not input_text:
        return
    try:
        words = input_text.split()
        word_count = len(words)
        word_count_label.config(text=f"Word Count: {word_count}")

        sentiment_result = analyze_sentiment(input_text)
        if "Positive" in sentiment_result:
            bg_color = "#d4edda"
            fg_color = "#155724"
        elif "Negative" in sentiment_result:
            bg_color = "#f8d7da"
            fg_color = "#721c24"
        else:
            bg_color = "#e2e3e5"
            fg_color = "#383d41"
            
        result_label.config(text=f"Result: {sentiment_result}", bg=bg_color, fg=fg_color)
        root.update_idletasks() # Force color change rendering
    except Exception as e:
        print(f"Error: {e}")

root = tk.Tk()
root.title("Real-Time Sentiment Analysis System")
root.geometry("650x670") 
root.configure(padx=20, pady=20, bg="#f4f4f4") 

title_label = tk.Label(root, text="Real-Time Sentiment Analysis System", font=("Arial", 16, "bold"), bg="#f4f4f4", fg="#333333")
title_label.pack(pady=(10, 5))

subtitle_label = tk.Label(root, text="Enter text below to analyze sentiment", font=("Arial", 12, "italic"), bg="#f4f4f4", fg="#666666")
subtitle_label.pack(pady=(0, 15))

text_frame = tk.Frame(root, bg="#f4f4f4")
text_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 5))

scrollbar = tk.Scrollbar(text_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text_area = tk.Text(text_frame, height=12, width=60, wrap=tk.WORD, font=("Arial", 12), yscrollcommand=scrollbar.set, bd=2, relief=tk.GROOVE)
text_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar.config(command=text_area.yview)

word_count_label = tk.Label(root, text="Word Count: 0", font=("Arial", 10), bg="#f4f4f4", fg="#6c757d")
word_count_label.pack(anchor="e", pady=(0, 15))

buttons_frame = tk.Frame(root, bg="#f4f4f4")
buttons_frame.pack(pady=(0, 20))

analyze_button = tk.Button(buttons_frame, text="Analyze Sentiment", font=("Arial", 12, "bold"), bg="#007BFF", fg="white", activebackground="#0056b3", activeforeground="white", command=analyze_action, cursor="hand2", relief=tk.FLAT, width=18, padx=10, pady=8)
analyze_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(buttons_frame, text="Clear", font=("Arial", 12, "bold"), bg="#6c757d", fg="white", activebackground="#5a6268", activeforeground="white", cursor="hand2", relief=tk.FLAT, width=10, padx=10, pady=8)
clear_button.grid(row=0, column=1, padx=10)

result_frame = tk.Frame(root, bg="#f4f4f4", pady=10)
result_frame.pack(fill=tk.X, expand=False, pady=(0, 20))

result_label = tk.Label(result_frame, text="Result: -", font=("Arial", 16, "bold"), bg="#cfcfcf", fg="#333333", width=35, height=2, relief=tk.RIDGE, bd=2)
result_label.pack(pady=10)

footer_label = tk.Label(root, text="Developed by Mohammed Safwan P (Roll No: 49)", font=("Arial", 10, "italic"), bg="#f4f4f4", fg="#888888")
footer_label.pack(side=tk.BOTTOM, pady=(10, 0))

def take_screenshot(filename):
    # Ensure window is updated
    root.update_idletasks()
    root.update()
    
    # Calculate screen coordinates for the window
    x = root.winfo_rootx()
    y = root.winfo_rooty()
    w = root.winfo_width()
    h = root.winfo_height()
    
    # Optional offset for Windows Borders
    img = ImageGrab.grab(bbox=(x-5, y-30, x+w+5, y+h+5))
    os.makedirs("../screenshots", exist_ok=True)
    img.save(f"../screenshots/{filename}")

def auto_capture():
    # 1. Initial GUI window
    take_screenshot("1_initial_gui.png")
    
    import time
    time.sleep(0.2)
    
    # 2. Positive
    text_area.delete("1.0", tk.END)
    text_area.insert("1.0", "This is a very happy and amazing day!")
    analyze_action()
    take_screenshot("2_positive_output.png")
    
    time.sleep(0.2)
    
    # 3. Negative
    text_area.delete("1.0", tk.END)
    text_area.insert("1.0", "I completely hate this terrible mistake.")
    analyze_action()
    take_screenshot("3_negative_output.png")
    
    time.sleep(0.2)
    
    # 4. Neutral
    text_area.delete("1.0", tk.END)
    text_area.insert("1.0", "The box is sitting completely empty on the table.")
    analyze_action()
    take_screenshot("4_neutral_output.png")
    
    root.destroy()

root.after(1000, auto_capture)
root.mainloop()
