"""
main.py

Upgraded GUI application for the Sentiment Analysis App using Tkinter.
"""

import tkinter as tk
from tkinter import messagebox
from sentiment import analyze_sentiment

def analyze_action():
    """
    Event handler for the 'Analyze Sentiment' button click.
    """
    input_text = text_area.get("1.0", tk.END).strip()
    
    if not input_text:
        messagebox.showwarning("Input Error", "Please enter some text to analyze.")
        result_label.config(text="Result: -", bg="#cfcfcf", fg="#333333")
        word_count_label.config(text="Word Count: 0")
        return
        
    try:
        words = input_text.split()
        word_count = len(words)
        word_count_label.config(text=f"Word Count: {word_count}")

        sentiment_result = analyze_sentiment(input_text)
        
        # 4. Result display: Add background color based on sentiment
        if "Positive" in sentiment_result:
            bg_color = "#d4edda" # Light Green
            fg_color = "#155724" # Dark Green
        elif "Negative" in sentiment_result:
            bg_color = "#f8d7da" # Light Red
            fg_color = "#721c24" # Dark Red
        else:
            bg_color = "#e2e3e5" # Light Gray
            fg_color = "#383d41" # Dark Gray
            
        # Result shown in bold as defined via its component (Arial 16 bold)
        result_label.config(text=f"Result: {sentiment_result}", bg=bg_color, fg=fg_color)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to analyze text:\n{str(e)}")

def clear_action():
    """
    Clears the text area, result label, and word count label.
    """
    text_area.delete("1.0", tk.END)
    result_label.config(text="Result: -", bg="#cfcfcf", fg="#333333")
    word_count_label.config(text="Word Count: 0")

# Create the main application window
root = tk.Tk()
# 2. Add heading/title
root.title("Real-Time Sentiment Analysis System")
# 1. Increase window size
root.geometry("650x670") 
# 1. Add padding and alignment to root
root.configure(padx=20, pady=20, bg="#f4f4f4") 

# 2. Add Heading to screen
title_label = tk.Label(root, text="Real-Time Sentiment Analysis System", font=("Arial", 16, "bold"), bg="#f4f4f4", fg="#333333")
title_label.pack(pady=(10, 5))

# 3. Add Subtitle
subtitle_label = tk.Label(root, text="Enter text below to analyze sentiment", font=("Arial", 12, "italic"), bg="#f4f4f4", fg="#666666")
subtitle_label.pack(pady=(0, 15))

# 6. Frame for Text Area and Scrollbar
text_frame = tk.Frame(root, bg="#f4f4f4")
text_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 5))

scrollbar = tk.Scrollbar(text_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# 1. Use better fonts (Arial 12)
text_area = tk.Text(text_frame, height=12, width=60, wrap=tk.WORD, font=("Arial", 12), yscrollcommand=scrollbar.set, bd=2, relief=tk.GROOVE)
text_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar.config(command=text_area.yview)

# Word Count Label
word_count_label = tk.Label(root, text="Word Count: 0", font=("Arial", 10), bg="#f4f4f4", fg="#6c757d")
word_count_label.pack(anchor="e", pady=(0, 15))

# Buttons Frame
buttons_frame = tk.Frame(root, bg="#f4f4f4")
buttons_frame.pack(pady=(0, 20))

# Analyze Button
analyze_button = tk.Button(
    buttons_frame, 
    text="Analyze Sentiment", 
    font=("Arial", 12, "bold"), 
    bg="#007BFF", 
    fg="white", 
    activebackground="#0056b3",
    activeforeground="white",
    command=analyze_action,
    cursor="hand2",
    relief=tk.FLAT,
    width=18,
    padx=10, 
    pady=8
)
analyze_button.grid(row=0, column=0, padx=10)

# Clear Button
clear_button = tk.Button(
    buttons_frame, 
    text="Clear", 
    font=("Arial", 12, "bold"), 
    bg="#6c757d", 
    fg="white", 
    activebackground="#5a6268",
    activeforeground="white",
    command=clear_action,
    cursor="hand2",
    relief=tk.FLAT,
    width=10,
    padx=10, 
    pady=8
)
clear_button.grid(row=0, column=1, padx=10)

# 4. Result Display Frame with dynamic background Color
result_frame = tk.Frame(root, bg="#f4f4f4", pady=10)
result_frame.pack(fill=tk.X, expand=False, pady=(0, 20))

result_label = tk.Label(
    result_frame, 
    text="Result: -", 
    font=("Arial", 16, "bold"), 
    bg="#cfcfcf", # Default gray 
    fg="#333333",
    width=35,
    height=2,
    relief=tk.RIDGE,
    bd=2
)
result_label.pack(pady=10)

# 5. Footer
footer_label = tk.Label(root, text="Developed by Mohammed Safwan P (Roll No: 49)", font=("Arial", 10, "italic"), bg="#f4f4f4", fg="#888888")
footer_label.pack(side=tk.BOTTOM, pady=(10, 0))

if __name__ == "__main__":
    # Run the Tkinter event loop
    root.mainloop()
