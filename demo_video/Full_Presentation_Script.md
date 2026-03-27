# Project Demonstration Video Script
**Target Duration:** 10 Minutes
**Speaker:** Mohammed Safwan P (Roll No: 49)
**Project Title:** Real-Time Sentiment Analysis System (Project No: 19)

---

## Part 1: Introduction (1 Minute)
*(Record your webcam or show the Title Slide of the PowerPoint)*
"Hello everyone! My name is Mohammed Safwan P. My Roll Number is 49. Today, I am proud to present the demonstration for Project Number 19: The Real-Time Sentiment Analysis System.

Sentiment Analysis is an exciting subfield of Artificial Intelligence and Natural Language Processing. The goal of this project was to build an intuitive, fast, and highly accurate desktop application capable of interpreting the emotional tone—whether positive, negative, or neutral—of any given English text. This is highly useful for analyzing customer feedback, social media, and more. Let’s dive straight into how the system was built."

---

## Part 2: Code Explanation - The Backend (2.5 Minutes)
*(Open `code/sentiment.py` on your screen. Highlight the code as you talk)*
"First, let's look at the analytical engine located in `sentiment.py`. I chose to use the Python programming language because of its incredible data processing capabilities. 

Specifically, I used a library called **TextBlob**. You can see here on line 7 where `TextBlob` is imported. 
The core function is `analyze_sentiment(input_text)`. When text is passed into this function, it builds a `TextBlob` object. From there, it accesses internal NLTK corporan lexicons to compute a mathematical 'polarity' score between -1.0 and 1.0.

- If the polarity is strictly greater than 0, the code classifies the text as 'Positive'.
- If the polarity is less than 0, it classifies the text as 'Negative'.
- Exactly 0 means no emotional slant was detected, classifying it as 'Neutral'.

This keeps the backend incredibly lightweight, avoiding massive memory overheads associated with deep machine learning models, leading to instantaneous results."

---

## Part 3: Code Explanation - The Frontend (2.5 Minutes)
*(Switch your screen to `code/main.py`. Scroll through the Tkinter layout)*
"Next, to make this accessible to any user, I designed a Graphical User Interface, or GUI. I built this using the standard Python `Tkinter` framework. Here in `main.py`, you can see the architecture.

Key features of this frontend include:
1. **Responsive Text Area:** A scrollable text box that accepts large paragraphs.
2. **Word Counter:** A dynamically updating label tracking the user's input.
3. **Action Buttons:** The 'Analyze Sentiment' and 'Clear' buttons mapped directly to my python backend commands.
4. **Dynamic Output:** My `analyze_action` function seamlessly maps the TextBlob output to hex color codes. Positive results paint the UI green, Negative paints it red, and Neutral paints it gray.

At the very bottom of the script, you'll see my custom footer label ensuring authorship credit."

---

## Part 4: Running the Application (3 Minutes)
*(Run `main.py` so the GUI opens. Read your inputs clearly)*
"Now, let’s see the application in action. Let me launch the system. As you can see, the UI is very clean and padded nicely.

**Test Case 1: Positive Input**
I will type: *'This is a very happy and amazing day!'*
I click 'Analyze Sentiment'. The system immediately processes the adjectives 'happy' and 'amazing' and returns 'Positive' in bright Green. The word count updates perfectly to 8 words.

**Test Case 2: Negative Input**
Let me click 'Clear' to reset the interface. Good.
Now, I will type: *'I completely hate this terrible mistake.'*
I click analyze. The output instantly turns Red, labeling it 'Negative'. The NLP algorithm flawlessly picked up keywords like 'hate' and 'terrible'.

**Test Case 3: Neutral Input**
Finally, let's test a purely factual statement. 
*'The book is on the table.'*
As expected, the output remains Gray and states 'Neutral'. No emotional context was detected.

Let's test the error handling: if I clear the box and click Analyze while it is completely empty, you'll notice a professional warning popup asking for input, ensuring the app never crashes."

---

## Part 5: Conclusion (1 Minute)
*(Switch back to your face or the conclusion slide)*
"To conclude, this project successfully proves that we can wrap complicated mathematical linguistic algorithms inside a highly friendly desktop application. 

It fulfills all design requirements perfectly, from color-coded outputs to instantaneous processing using Python, TextBlob, and Tkinter. The system is extremely stable, and could easily be expanded in the future to read entire PDF datasets or translate multiple languages.

Thank you very much for watching my presentation of Project 19."
