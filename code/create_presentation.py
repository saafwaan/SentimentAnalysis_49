"""
create_presentation.py

Enhanced script to generate the PowerPoint presentation with Images and Diagrams.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_title_slide(prs):
    slide_layout = prs.slide_layouts[0] # Title Slide
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "Real-Time Sentiment Analysis System"
    subtitle.text = "Developed by Mohammed Safwan P\nRoll No: 49\nProject No: 19\n\nDeveloped in Python using TextBlob and Tkinter"

def create_bullet_slide(prs, title, content):
    slide_layout = prs.slide_layouts[1] 
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = title
    tf = slide.placeholders[1].text_frame
    tf.text = content
    return slide

def create_image_slide(prs, title, img_path, description):
    slide_layout = prs.slide_layouts[5] # Blank / Title Only
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = title
    
    if os.path.exists(img_path):
        # Insert image centrally
        left = Inches(1.5)
        top = Inches(1.5)
        width = Inches(7)
        slide.shapes.add_picture(img_path, left, top, width=width)
        
        # Add description below (lowered slightly to fit screenshots)
        txBox = slide.shapes.add_textbox(Inches(1), Inches(6.5), Inches(8), Inches(1))
        tf = txBox.text_frame
        p = tf.add_paragraph()
        p.text = description
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(16)
        p.font.italic = True
    else:
        txBox = slide.shapes.add_textbox(Inches(2), Inches(3), Inches(6), Inches(1))
        txBox.text_frame.text = f"Image {img_path} not found. Ensure screenshots directory exists."
    return slide

def create_flow_diagram_slide(prs):
    slide_layout = prs.slide_layouts[5] # Title Only
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "Sentiment Component Flow Diagram"
    
    # Build robust flowchart using PPTX shapes
    steps = [
        ("1. Raw User Input", Inches(0.5), Inches(2.5)),
        ("➔", Inches(2.3), Inches(2.7)),
        ("2. TextBlob NLP Parsing", Inches(3.0), Inches(2.5)),
        ("➔", Inches(5.3), Inches(2.7)),
        ("3. Polarity Math (-1 to 1)", Inches(6.0), Inches(2.5)),
        ("⬇", Inches(6.8), Inches(4.0)),
        ("4. Tkinter State Eval.", Inches(6.0), Inches(5.0)),
        ("⬅", Inches(5.3), Inches(5.2)),
        ("5. RGB Layout Bound", Inches(3.0), Inches(5.0)),
        ("⬅", Inches(2.3), Inches(5.2)),
        ("6. Final Output", Inches(0.5), Inches(5.0))
    ]
    
    for text, left, top in steps:
        txBox = slide.shapes.add_textbox(left, top, Inches(2.2), Inches(1.2))
        tf = txBox.text_frame
        tf.text = text
        if "➔" not in text and "⬇" not in text and "⬅" not in text:
            # Format as stylish block
            txBox.fill.solid()
            if "Output" in text:
                txBox.fill.fore_color.rgb = RGBColor(40, 167, 69) # Green focus
            else:
                txBox.fill.fore_color.rgb = RGBColor(0, 102, 204) # Blue focus
            tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
            tf.paragraphs[0].font.bold = True
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        else:
            tf.paragraphs[0].font.size = Pt(40)
            tf.paragraphs[0].font.bold = True

def main():
    prs = Presentation()
    
    # Title
    create_title_slide(prs)
    
    # Introduction & Key Features
    create_bullet_slide(prs, "Introduction & Key Features", 
         "• Real-Time Processing: Instantly determines the emotional layout of any text.\n"
         "• Completely Lexicon Driven: Highly efficient with no heavy machine learning overhead.\n"
         "• Offline Capability: Runs securely without cloud API data transmission.\n"
         "• Distinct categorization into Positive (Green), Negative (Red), and Neutral (Gray).")

    # Flow Diagram
    create_flow_diagram_slide(prs)
    
    # GUI Design Explanation
    create_bullet_slide(prs, "GUI Design Architecture",
         "• Framework: Standard Tkinter deployed for universal desktop deployment.\n"
         "• Responsiveness: Uses component `.config()` updates, averting resource-heavy widow redraws.\n"
         "• Aesthetics: Arial 12/16 typography deployed centrally; color palettes shift dynamically by result.\n"
         "• Usability Features: Active scrollbars for large paragraphs and dual-state actionable buttons.")
         
    # Screenshots
    create_image_slide(prs, "1. Clean App State", "screenshots/1_initial_gui.png", "The cleanly styled initialization layout of the analysis application.")
    create_image_slide(prs, "2. Positive Output Detection", "screenshots/2_positive_output.png", "Application correctly classifying uplifting text and parsing the modifier math into Green output.")
    create_image_slide(prs, "3. Negative Output Detection", "screenshots/3_negative_output.png", "Proper isolation of toxic/negative sentence structures resulting in severe Red layout constraint.")
    create_image_slide(prs, "4. Absolute Neutral Result", "screenshots/4_neutral_output.png", "Factual text yields zero emotional drift, landing strictly matching an absolute Neutral Gray interface.")

    # Conclusion & Learning Outcomes
    create_bullet_slide(prs, "Conclusion & Project Journey",
         "• NLP Mastery: Achieved practical fluency utilizing the NLTK Textblob package architecture.\n"
         "• Event-Driven UI: Successfully routed deterministic analytical backend math directly to frontend visual triggers.\n"
         "• Project Scalability: Established foundational python structure modular enough to embrace Deep Learning integrations.\n"
         "• Success: Fulfills all designated project requirements for Roll No. 49 seamlessly.")
         
    os.makedirs("presentation", exist_ok=True)
    out_path = "presentation/SentimentAnalysis_Final_Presentation.pptx"
    prs.save(out_path)
    print(f"Presentation created successfully at {out_path}")

if __name__ == "__main__":
    main()
