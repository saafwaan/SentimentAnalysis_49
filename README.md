# 🌟 Sentiment Analysis Application

**Author:** Mohammed Safwan P  
**Project Number:** 19  
**Roll Number:** 49  

---

<p align="center">
  <img src="screenshots/1_initial_gui.png" alt="Sentiment Analysis Initial GUI" width="650"/>
</p>

## 📖 Description

The **Sentiment Analysis Application** is a Python-based graphical software tool designed to evaluate the precise emotional tone of your English text strings. By simply pasting or typing a sentence, paragraph, or review into the application, you instantly receive a real-time sentiment reading determining if the content is **Positive 😊**, **Negative 😡**, or **Neutral 😐**. 

It features a modern, clean, and highly responsive `Tkinter` interface that dynamically adapts its color scheme—shifting the result background from Green to Red to Gray—to strictly provide immediate visual cues referencing the text's mood.

---

## 📸 Core Functionality

### 1. Positive Sentiment Analysis 🟩
When inputting an uplifting statement, the system flawlessly extracts the positive modifiers and outputs a success evaluation in vibrant Green.
<br>
<img src="screenshots/2_positive_output.png" alt="Positive Output" width="450"/>

### 2. Negative Sentiment Analysis 🟥
Words carrying harsh, critical, or upset tones instantly trigger the lower-bound polarity calculations, resulting in a dark Red negative evaluation block.
<br>
<img src="screenshots/3_negative_output.png" alt="Negative Output" width="450"/>

### 3. Neutral Sentiment Analysis ⬜
Purely descriptive or factual sentences that entirely lack emotional bias hit absolute zero polarity, leaving the background in its default Neutral Gray layout.
<br>
<img src="screenshots/4_neutral_output.png" alt="Neutral Output" width="450"/>

---

## 🧠 Detailed Explanation of Sentiment Logic

This application drives its core functionality by completely sidestepping heavy, memory-intensive Machine Learning Models in favor of lightning-fast **Lexicon-based evaluation**.

1. **Tokenization:** When the user successfully triggers `Analyze Sentiment`, the entire input string is stripped and broken down into individual token words using the `TextBlob` library.
2. **Lexicon Matching:** Every token is meticulously analyzed against a predefined English Natural Language Processing (NLP) dictionary (built natively upon the foundational `NLTK` corpora lexicons).
3. **Polarity Calculation:**
   - Inherently "good" words (e.g., *happy, amazing, wonderful*) assign decimal values exponentially closer to `+1.0`.
   - Inherently "bad" words (e.g., *terrible, hate, mistake*) drag the sum exponentially closer to `-1.0`.
   - Modifiers (like *very* or *barely*) are inherently accounted for to automatically scale the intensity quotient of the adjacent word.
4. **Final Aggregation:** The pure mathematical mean ($P$) is strictly aggregated and evaluated:
   - If $P > 0.0 \rightarrow$ **Positive**
   - If $P < 0.0 \rightarrow$ **Negative**
   - If $P == 0.0 \rightarrow$ **Neutral**

---

## ⚙️ Clear Installation Steps

To deploy this application safely on your local machine, strictly execute the following terminal commands:

1. **Verify Python Configuration:** Ensure you have Python v3.8+ properly mapped to your OS environment variables.
2. **Open the Project Directory:**
   ```bash
   cd path/to/SentimentAnalysis_49
   ```
3. **Establish a Dedicated Virtual Environment** *(Highly Recommended)*:
   ```bash
   python -m venv venv
   # On Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   # On standard Windows CMD:
   .\venv\Scripts\activate.bat
   # On macOS/Linux:
   source venv/bin/activate
   ```
4. **Install all Required Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
5. **Download NLTK Corpora Packs (Required for the NLP Lexicon logic):**
   ```bash
   python -m textblob.download_corpora
   ```

---

## 🚀 Execution Commands

Once setup is perfectly complete, launching the application takes exactly one standard terminal execution:

1. **Activate the Virtual Environment** *(if not currently active)*.
2. **Run the Interface Script:**
   ```bash
   python code/main.py
   ```
3. The interactive Tkinter application will automatically open on your desktop!

---

## 🌟 Future Improvements

While this project successfully bridges highly accessible desktop scaling with complex raw NLP lexicon calculations, there is always room to scale. Future updates could implement:
- **Multi-lingual Support:** Funneling external translation APIs (like Google Translate or DeepL) before passing text to the Lexicon logic, effortlessly allowing for cross-border input testing.
- **Batch File Parsing:** Instead of heavily relying on a single manual text box overlay, integrating the systemic ability to upload entire `.pdf`, `.csv`, or `.txt` review logs to quickly generate an automated emotional trend metric report.
- **Advanced Neural Transformers:** Completely upgrading the backend lexical polarity logic towards contextual deep machine learning structures (e.g., HuggingFace BERT) to better interpret nuanced, highly complex human sarcasm online.

---
*Developed by Mohammed Safwan P (Roll No: 49) | Project No: 19*
