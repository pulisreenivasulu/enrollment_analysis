from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import docx

doc = Document()

# ── Helper functions ──────────────────────────────────────────────────────────

def set_page_margins(doc, top=1.0, bottom=1.0, left=1.2, right=1.2):
    section = doc.sections[0]
    section.top_margin    = Inches(top)
    section.bottom_margin = Inches(bottom)
    section.left_margin   = Inches(left)
    section.right_margin  = Inches(right)

def add_heading(doc, text, level=1, color=RGBColor(0x1F, 0x49, 0x7D), size=18):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(size)
    run.font.color.rgb = color
    return p

def add_subheading(doc, text, color=RGBColor(0x2E, 0x74, 0xB5), size=14):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(size)
    run.font.color.rgb = color
    return p

def add_body(doc, text, size=12, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    return p

def add_step(doc, emoji, title, detail, step_num=None):
    p = doc.add_paragraph()
    label = f"  {emoji}  Step {step_num}: {title}" if step_num else f"  {emoji}  {title}"
    run = p.add_run(label)
    run.bold = True
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
    p2 = doc.add_paragraph()
    run2 = p2.add_run("        " + detail)
    run2.font.size = Pt(12)
    run2.font.color.rgb = RGBColor(0x40, 0x40, 0x40)

def add_code_block(doc, code_text):
    p = doc.add_paragraph()
    run = p.add_run(code_text)
    run.font.name = "Courier New"
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0xC7, 0x25, 0x4E)
    p.paragraph_format.left_indent = Inches(0.5)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "F2F2F2")
    p._p.get_or_add_pPr().append(shd)
    return p

def add_divider(doc):
    p = doc.add_paragraph("─" * 70)
    run = p.runs[0]
    run.font.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)
    run.font.size = Pt(9)

def add_tip_box(doc, text):
    p = doc.add_paragraph()
    run = p.add_run("💡  TIP:  " + text)
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x10, 0x6B, 0x0E)
    run.italic = True
    p.paragraph_format.left_indent = Inches(0.3)

def add_warning_box(doc, text):
    p = doc.add_paragraph()
    run = p.add_run("⚠️  NOTE:  " + text)
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0xAA, 0x55, 0x00)
    run.italic = True
    p.paragraph_format.left_indent = Inches(0.3)

# ── Page setup ────────────────────────────────────────────────────────────────
set_page_margins(doc)

# ── COVER / TITLE AREA ────────────────────────────────────────────────────────
doc.add_paragraph("")
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("📊  School Enrollment Prediction Project")
r.bold = True
r.font.size = Pt(24)
r.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

t2 = doc.add_paragraph()
t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = t2.add_run("A Super-Easy Guide — Even a 5-Year-Old Can Follow It! 🎈")
r2.font.size = Pt(14)
r2.font.color.rgb = RGBColor(0x2E, 0x74, 0xB5)

t3 = doc.add_paragraph()
t3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r3 = t3.add_run("Version 1.0  |  May 2026")
r3.font.size = Pt(11)
r3.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

doc.add_paragraph("")
add_divider(doc)
doc.add_paragraph("")

# ── SECTION 1: WHAT IS THIS? ─────────────────────────────────────────────────
add_heading(doc, "🌟  What Is This Project?", size=16)
add_body(doc,
    "Imagine you have a MAGICAL crystal ball 🔮 that can look at how many children "
    "went to school in India from 2006 to 2024, and then GUESS how many will go in 2026!\n\n"
    "That is exactly what this project does — but instead of magic, it uses MATH and a COMPUTER "
    "to make very smart guesses (called predictions) about school enrollment numbers.\n\n"
    "Think of it like this:\n"
    "   🍎  You see that every day you eat 1 apple. Tomorrow you will probably eat 1 apple too.\n"
    "   📚  The computer sees school numbers going up every year, so it predicts they keep going up!\n\n"
    "This project was built by scientists (researchers) and produces a colorful dashboard "
    "(like a fancy scoreboard 🏆) that anyone can look at on their computer screen.", size=12)

doc.add_paragraph("")
add_divider(doc)
doc.add_paragraph("")

# ── SECTION 2: BEFORE YOU START ──────────────────────────────────────────────
add_heading(doc, "🧰  Things You Need First (Ingredients!)", size=16)
add_body(doc,
    "Just like baking a cake needs flour, eggs, and sugar — this project needs a few "
    "things installed on your computer first. Don't worry — they are all FREE!", size=12)

doc.add_paragraph("")
add_subheading(doc, "Ingredient 1 — Python 🐍", size=13)
add_body(doc,
    "Python is a free computer language. The project is written in Python.\n"
    "Think of Python as the language the computer uses to understand our instructions.", size=12)
add_body(doc, "👉  Where to get it:", size=12, bold=True)
add_code_block(doc, "https://www.python.org/downloads/")
add_body(doc,
    "Download the version that says 'Python 3.8' or newer.\n"
    "VERY IMPORTANT: During installation, tick the box that says ✅ 'Add Python to PATH'", size=12)
add_tip_box(doc, "If you already have Python, open Command Prompt and type: python --version")

doc.add_paragraph("")
add_subheading(doc, "Ingredient 2 — The Project Folder 📁", size=13)
add_body(doc,
    "You already have this! It is the ZIP file you received.\n"
    "Unzip (extract) it to a simple place on your computer, for example:\n"
    "   C:\\MyProjects\\school_project\\", size=12)
add_tip_box(doc, "Right-click the ZIP file → 'Extract All' → choose a folder → Click Extract.")

doc.add_paragraph("")
add_divider(doc)
doc.add_paragraph("")

# ── SECTION 3: STEP BY STEP ──────────────────────────────────────────────────
add_heading(doc, "🚀  Let's Run It! (Step-by-Step Like a Recipe)", size=16)
add_body(doc,
    "Follow these steps one by one. Do not skip any step!\n"
    "It is like following LEGO instructions — each piece matters. 🧱", size=12)
doc.add_paragraph("")

add_step(doc, "🖥️", "Open the Black Command Window", 
    "Press the Windows key (⊞) on your keyboard. Type 'cmd' and press Enter.\n"
    "        A black window appears — this is called the Command Prompt or Terminal.\n"
    "        Do not be scared! It is just a way to talk to your computer by typing.", 1)

doc.add_paragraph("")
add_step(doc, "📂", "Go Into the Project Folder",
    "In the black window, type the command below and press Enter.\n"
    "        (Change the path to wherever YOU unzipped the folder)", 2)
add_code_block(doc, "cd C:\\MyProjects\\school_project")
add_body(doc, "        'cd' means 'Change Directory' — like walking into a room. 🚪", size=11)

doc.add_paragraph("")
add_step(doc, "🏠", "Create a Safe Workspace (Virtual Environment)",
    "Type the command below and press Enter. This creates a private space for our project\n"
    "        so it does not mess up other programs on your computer.", 3)
add_code_block(doc, "python -m venv venv")
add_body(doc, "        Then activate it (turn it on) by typing:", size=11)
add_code_block(doc, "venv\\Scripts\\activate")
add_body(doc, "        You will see (venv) appear at the start of the line — that means it worked! ✅", size=11)
add_tip_box(doc, "On Mac/Linux, use: source venv/bin/activate")

doc.add_paragraph("")
add_step(doc, "📦", "Install All the Tools (Libraries)",
    "The project needs special tools (like apps on a phone). Install them all at once:", 4)
add_code_block(doc, "pip install -r requirements.txt")
add_body(doc,
    "        This will automatically download and install everything the project needs.\n"
    "        It may take 3–5 minutes. You will see lots of text scrolling — that is normal! 😊", size=11)
add_warning_box(doc, "If you see any RED error about LightGBM, run: pip install lightgbm --prefer-binary")

doc.add_paragraph("")
add_step(doc, "🌈", "Start the Dashboard (The Fun Part!)",
    "Now type this magic command and press Enter:", 5)
add_code_block(doc, "streamlit run app_dashboard_updated.py")
add_body(doc,
    "        After a few seconds, your web browser (like Chrome or Edge) will AUTOMATICALLY open\n"
    "        and show the beautiful colorful dashboard! 🎉\n\n"
    "        If the browser does not open automatically, look for a line like:\n"
    "        'Local URL: http://localhost:8501'\n"
    "        Copy that address and paste it into your browser.", size=11)

doc.add_paragraph("")
add_step(doc, "🛑", "Stop the Dashboard When Done",
    "Go back to the black Command window and press Ctrl + C on your keyboard.\n"
    "        This stops the dashboard safely.", 6)

doc.add_paragraph("")
add_divider(doc)
doc.add_paragraph("")

# ── SECTION 4: WHAT CAN I SEE? ───────────────────────────────────────────────
add_heading(doc, "🎨  What Will I See on the Dashboard?", size=16)
add_body(doc,
    "The dashboard is like a magical storybook with many pages (called tabs). Here is what each page shows:", size=12)
doc.add_paragraph("")

rows = [
    ("📊", "Overview",          "Big numbers and a quick summary of the whole project"),
    ("📈", "Enrollment Trends", "Beautiful line charts showing how school enrollment changed year by year"),
    ("🤖", "Model Performance", "How accurate the computer's predictions are (like a test score for the AI!)"),
    ("🔮", "2026 Predictions",  "The main result — predicted school enrollment for every Indian state in 2026"),
    ("⭐", "Feature Importance","Which factors (like poverty, population) matter most for enrollment"),
    ("🗺️", "State Comparison",  "Compare different states side by side"),
]

for emoji, tab, desc in rows:
    p = doc.add_paragraph()
    r = p.add_run(f"   {emoji}  {tab:<22}")
    r.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
    r2 = p.add_run(f"→  {desc}")
    r2.font.size = Pt(12)
    r2.font.color.rgb = RGBColor(0x40, 0x40, 0x40)

doc.add_paragraph("")
add_divider(doc)
doc.add_paragraph("")

# ── SECTION 5: FOLDER MAP ────────────────────────────────────────────────────
add_heading(doc, "🗂️  What Is Inside the Project Folder?", size=16)
add_body(doc,
    "Think of the project folder like a house with many rooms. Each room holds different things:", size=12)
doc.add_paragraph("")

folder_items = [
    ("📁 data/",                "Raw CSV files — the school numbers from 2006 to 2024"),
    ("📁 models/",              "Saved AI models and their predictions (already computed!)"),
    ("📁 notebooks/",           "Step-by-step Jupyter notebooks for scientists to explore"),
    ("📁 scripts/",             "Python scripts that run each step of the analysis"),
    ("📁 visualizations/",      "Pre-made interactive HTML charts (open in browser directly!)"),
    ("📄 app_dashboard_updated.py", "The MAIN file — this runs the dashboard"),
    ("📄 requirements.txt",     "The shopping list of all tools needed"),
    ("📄 setup_windows.bat",    "One-click setup for Windows (double-click to run!)"),
    ("📄 README.md",            "Full technical documentation for researchers"),
]

for name, desc in folder_items:
    p = doc.add_paragraph()
    r = p.add_run(f"   {name:<35}")
    r.bold = True
    r.font.name = "Courier New"
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0x2E, 0x74, 0xB5)
    r2 = p.add_run(f"→  {desc}")
    r2.font.size = Pt(11)
    r2.font.color.rgb = RGBColor(0x40, 0x40, 0x40)

doc.add_paragraph("")
add_divider(doc)
doc.add_paragraph("")

# ── SECTION 6: TROUBLESHOOTING ───────────────────────────────────────────────
add_heading(doc, "🔧  Oops! Something Went Wrong? (Fix-It Guide)", size=16)
add_body(doc, "Do not panic! Here are solutions to the most common problems:", size=12)
doc.add_paragraph("")

problems = [
    ("❌ 'python' is not recognized",
     "Python is not installed or not added to PATH.\n"
     "        Fix: Reinstall Python from python.org and check 'Add Python to PATH'."),
    ("❌ 'pip install' fails with errors",
     "Try installing with extra permissions:\n"
     "        Fix: Run:  pip install -r requirements.txt --user"),
    ("❌ LightGBM fails to install",
     "LightGBM needs a pre-built version on Windows.\n"
     "        Fix: Run:  pip install lightgbm --prefer-binary"),
    ("❌ 'streamlit' is not recognized",
     "Streamlit did not install correctly.\n"
     "        Fix: Run:  pip install streamlit"),
    ("❌ Browser does not open automatically",
     "Manually open your browser and go to:\n"
     "        Address:  http://localhost:8501"),
    ("❌ Port 8501 already in use",
     "Another program is using that port.\n"
     "        Fix: Run:  streamlit run app_dashboard_updated.py --server.port 8502"),
    ("❌ 'venv\\Scripts\\activate' fails",
     "Windows security may block scripts.\n"
     "        Fix: Run this first:  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned"),
]

for problem, solution in problems:
    p = doc.add_paragraph()
    r = p.add_run(f"   {problem}")
    r.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)
    p2 = doc.add_paragraph()
    r2 = p2.add_run(f"        ✅  {solution}")
    r2.font.size = Pt(11)
    r2.font.color.rgb = RGBColor(0x10, 0x6B, 0x0E)
    doc.add_paragraph("")

add_divider(doc)
doc.add_paragraph("")

# ── SECTION 7: SHORTCUT (WINDOWS BAT FILE) ───────────────────────────────────
add_heading(doc, "⚡  Super Easy Shortcut for Windows!", size=16)
add_body(doc,
    "If all the steps above feel like too much — use the one-click shortcut!\n\n"
    "Just find the file called  setup_windows.bat  inside the project folder.\n"
    "Double-click it! It will automatically:\n"
    "   ✅  Check if Python is installed\n"
    "   ✅  Create the virtual environment\n"
    "   ✅  Install all libraries\n"
    "   ✅  Launch the dashboard in your browser\n\n"
    "It is like pressing ONE button and everything happens like magic! 🪄", size=12)

doc.add_paragraph("")
add_divider(doc)
doc.add_paragraph("")

# ── SECTION 8: QUICK SUMMARY ─────────────────────────────────────────────────
add_heading(doc, "📋  Quick Summary (The Cheat Sheet)", size=16)
add_body(doc, "Remember just these 4 commands and you are good to go!", size=12)
doc.add_paragraph("")

summary_steps = [
    ("1️⃣", "Go into folder",       "cd C:\\path\\to\\school_project"),
    ("2️⃣", "Activate workspace",   "venv\\Scripts\\activate"),
    ("3️⃣", "Install tools (once)", "pip install -r requirements.txt"),
    ("4️⃣", "Run dashboard",        "streamlit run app_dashboard_updated.py"),
]

for num, label, cmd in summary_steps:
    p = doc.add_paragraph()
    r = p.add_run(f"   {num}  {label:<25}")
    r.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
    r2 = p.add_run(cmd)
    r2.font.name = "Courier New"
    r2.font.size = Pt(12)
    r2.font.color.rgb = RGBColor(0xC7, 0x25, 0x4E)

doc.add_paragraph("")
add_tip_box(doc, "After the first time, you only need Steps 2️⃣ and 4️⃣ every time you want to use it!")

doc.add_paragraph("")
add_divider(doc)
doc.add_paragraph("")

# ── FOOTER ───────────────────────────────────────────────────────────────────
f = doc.add_paragraph()
f.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = f.add_run("🎉  Congratulations! You are now ready to explore school enrollment predictions for India!  🎉")
fr.bold = True
fr.font.size = Pt(12)
fr.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

f2 = doc.add_paragraph()
f2.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr2 = f2.add_run("Questions? Read README.md or check GETTING_STARTED.md inside the project folder.")
fr2.font.size = Pt(10)
fr2.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

# ── SAVE ─────────────────────────────────────────────────────────────────────
output_path = r"d:\BitsPhD\nagaraju_04_may_2026\HOW_TO_RUN_EASY_GUIDE.docx"
doc.save(output_path)
print(f"SUCCESS: Document saved to {output_path}")
