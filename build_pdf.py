#!/usr/bin/env python3
"""
Generative AI Master Program — branded PDF generator (PyMuPDF).
16:9 landscape pages, same design language as the PPTX.
"""
import fitz  # PyMuPDF

# ---- page geometry (16:9, in points) ----
W, H = 960, 540

# ---- palette (RGB 0-1) ----
def rgb(hexv):
    return (((hexv >> 16) & 255)/255, ((hexv >> 8) & 255)/255, (hexv & 255)/255)

NAVY   = rgb(0x1A2744)
NAVY2  = rgb(0x23335C)
NAVYGR = rgb(0x253A66)
ORANGE = rgb(0xF58220)
ORANGE_D = rgb(0xD96A0E)
BLUE   = rgb(0x2E6FD6)
TEAL   = rgb(0x1F9E8F)
GREEN  = rgb(0x2E7D5B)
RED    = rgb(0xB03A3A)
WHITE  = rgb(0xFFFFFF)
LIGHT  = rgb(0xF4F6FA)
LINE   = rgb(0xD5DCE6)
INK    = rgb(0x1B2233)
GREY   = rgb(0x626B7A)
MUTED  = rgb(0xC9D2E0)
FOOT   = rgb(0x9AA4B2)

HELV   = "helv"
HELVB  = "hebo"

doc = fitz.open()

def page():
    return doc.new_page(width=W, height=H)

def rrect(p, x, y, w, h, fill=None, stroke=None, lw=1, radius=8):
    r = fitz.Rect(x, y, x+w, y+h)
    shape = p.new_shape()
    if radius > 0:
        rad = min(radius/(min(w, h)), 0.5) if min(w, h) > 0 else 0
        shape.draw_rect(r, radius=rad)
    else:
        shape.draw_rect(r)
    shape.finish(fill=fill, color=stroke, width=lw if stroke else 0)
    shape.commit()

def circle(p, cx, cy, rad, fill=None, stroke=None, lw=1):
    shape = p.new_shape()
    shape.draw_circle(fitz.Point(cx, cy), rad)
    shape.finish(fill=fill, color=stroke, width=lw if stroke else 0)
    shape.commit()

def grad_band(p, x, y, w, h, c1, c2, steps=60, radius=0):
    """Simple horizontal gradient by strips."""
    for i in range(steps):
        t = i/(steps-1)
        col = tuple(c1[j] + (c2[j]-c1[j])*t for j in range(3))
        sx = x + w*i/steps
        sw = w/steps + 1
        r = fitz.Rect(sx, y, sx+sw, y+h)
        shape = p.new_shape()
        shape.draw_rect(r)
        shape.finish(fill=col, width=0)
        shape.commit()

def text(p, x, y, s, size, color, bold=False, align=0, width=None, font=None):
    """align: 0 left, 1 center, 2 right. y is TOP of text box."""
    fname = font or (HELVB if bold else HELV)
    if width is None:
        width = W - x
    rect = fitz.Rect(x, y, x+width, y+size*2.2)
    p.insert_textbox(rect, s, fontsize=size, fontname=fname, color=color,
                     align=align, lineheight=1.15)

def text_wrapped(p, x, y, w, h, s, size, color, bold=False, align=0, lh=1.2):
    fname = HELVB if bold else HELV
    rect = fitz.Rect(x, y, x+w, y+h)
    p.insert_textbox(rect, s, fontsize=size, fontname=fname, color=color,
                     align=align, lineheight=lh)

def measure(s, size, bold=False):
    fname = HELVB if bold else HELV
    return fitz.get_text_length(s, fontname=fname, fontsize=size)

# ---- components ----
def brand_mark(p, x, y, size=22):
    circle(p, x+size/2, y+size/2, size/2, fill=ORANGE)
    circle(p, x+size/2, y+size/2, size/2*0.5, fill=WHITE)

def kicker(p, x, y, s, color=ORANGE):
    rrect(p, x, y+2, 22, 10, fill=color, radius=5)
    text(p, x+30, y-2, s.upper(), 9, color, bold=True)

def title(p, x, y, s, color=NAVY):
    text(p, x, y, s, 26, color, bold=True)

def footer(p, num):
    text(p, 40, 512, "Upskill Foundry Institute", 8, FOOT, bold=True)
    circle(p, 190, 519, 1.5, fill=FOOT)
    text(p, 200, 512, "Generative AI Master Program", 8, FOOT)
    text(p, W-95, 512, f"{num:02d}", 8, ORANGE, bold=True, align=0)
    text(p, W-72, 512, "/ 16", 8, FOOT)

def flow_chip(p, x, y, w, label, sub=None, fill=NAVY, tcol=WHITE, highlight=False):
    h = 46 if sub else 34
    rrect(p, x, y, w, h, fill=fill, radius=9)
    if highlight:
        rrect(p, x, y, w, h, stroke=ORANGE, lw=2, radius=9)
    if sub:
        text_wrapped(p, x, y+6, w, 16, label, 10.5, tcol, bold=True, align=1)
        text_wrapped(p, x, y+24, w, 14, sub, 8, MUTED if tcol==WHITE else GREY, align=1)
    else:
        text_wrapped(p, x, y+h/2-7, w, 16, label, 10.5, tcol, bold=True, align=1)
    return h

def connector(p, x, y, w, color=ORANGE):
    rrect(p, x, y, w, 3, fill=color, radius=1.5)


# ============================================================================
# PAGE 1 — Cover
# ============================================================================
p = page()
grad_band(p, 0, 0, W, H, rgb(0x141E38), rgb(0x253A66))
# decorative blocks
rrect(p, 820, -90, 250, 250, fill=NAVY2, radius=40)
rrect(p, 875, 390, 230, 230, fill=ORANGE, radius=40)
rrect(p, -70, 430, 190, 190, fill=NAVY2, radius=40)
# logo
brand_mark(p, 62, 55, 34)
text(p, 108, 58, "UPSKILL", 15, WHITE, bold=True)
text(p, 108+measure("UPSKILL ", 15, True)+4, 58, "FOUNDRY", 15, ORANGE, bold=True)
text(p, 108, 76, "I N S T I T U T E", 7.5, MUTED, bold=True)
# badge
bw = measure("COMPLETE CURRICULUM", 10, True) + 44
rrect(p, 62, 170, bw, 30, fill=ORANGE, radius=15)
text(p, 62, 178, "COMPLETE CURRICULUM", 10, WHITE, bold=True, align=1, width=bw)
# title
text(p, 60, 218, "Generative AI", 52, WHITE, bold=True)
text(p, 60, 278, "Master Program", 52, ORANGE, bold=True)
# subtitle
text_wrapped(p, 62, 358, 700, 60,
    "A comprehensive 10-week, industry-grade journey - from Python foundations to "
    "LLMs, RAG pipelines, AI agents, and production deployment.", 13.5, MUTED, lh=1.3)
# meta strip
metas = [("10 Weeks", 62), ("24 Live Modules", 240), ("Hands-on Capstones", 445), ("Placement Support", 690)]
for label, mx in metas:
    circle(p, mx+5, 452, 4, fill=ORANGE)
    text(p, mx+16, 445, label, 12, WHITE, bold=True)


# ============================================================================
# PAGE 2 — Program at a Glance
# ============================================================================
p = page()
rrect(p, 0, 0, W, 10, fill=ORANGE, radius=0)
kicker(p, 44, 38, "Curriculum Architecture")
title(p, 44, 58, "Program at a Glance")

stats = [("10", "Structured Weeks", ORANGE), ("24", "Class Modules", BLUE),
         ("10+", "Frameworks & Tools", TEAL), ("100%", "Industry Aligned", GREEN)]
sw, gap, sx, sy, sh = 210, 14, 44, 118, 92
for i, (b, l, c) in enumerate(stats):
    x = sx + i*(sw+gap)
    rrect(p, x, sy, sw, sh, fill=WHITE, stroke=LINE, lw=1, radius=8)
    rrect(p, x, sy+12, 6, sh-24, fill=c, radius=3)
    text(p, x+22, sy+16, b, 30, NAVY, bold=True)
    text(p, x+23, sy+62, l, 10.5, GREY, bold=True)

# two stacks
stack_y, stack_h, stack_w = 232, 236, 432
def stack(x, ttl, items, accent):
    rrect(p, x, stack_y, stack_w, stack_h, fill=LIGHT, stroke=LINE, lw=1, radius=8)
    rrect(p, x, stack_y, stack_w, 50, fill=accent, radius=8)
    rrect(p, x, stack_y+25, stack_w, 25, fill=accent, radius=0)  # square off bottom of header
    text(p, x+24, stack_y+16, ttl, 14, WHITE, bold=True)
    yy = stack_y + 68
    for it in items:
        circle(p, x+30, yy+7, 3, fill=accent)
        text_wrapped(p, x+42, yy, stack_w-60, 20, it, 11.5, INK)
        yy += 38
stack(44, "Foundation Stack  ·  Weeks 1-3",
      ["Python masterclass & advanced data structures",
       "Statistics, probability & data analysis",
       "Core ML concepts, metrics & workflows",
       "NLP fundamentals, embeddings & TF-IDF"], NAVY)
stack(44+432+8, "Generative AI Stack  ·  Weeks 4-10",
      ["Transformers, LLMs, prompt engineering & APIs",
       "Embeddings, vector databases & RAG pipelines",
       "LangChain, AI agents & tool calling",
       "Fine-tuning (LoRA/PEFT), evaluation & careers"], ORANGE_D)
footer(p, 2)


# ============================================================================
# PAGE 3 — 10-Week Roadmap
# ============================================================================
p = page()
rrect(p, 0, 0, W, 10, fill=ORANGE, radius=0)
kicker(p, 44, 38, "Weekly Curriculum Roadmap")
title(p, 44, 58, "The 10-Week Journey")

roadmap = [
    ("01", "AI/ML Fundamentals, NLP & Statistics", NAVY),
    ("02", "Python Core & Environment Setup", BLUE),
    ("03", "Data Structures & AI Libraries", TEAL),
    ("04", "Transformers Architecture & LLMs", ORANGE_D),
    ("05", "Prompt Engineering & LLM APIs", NAVY),
    ("06", "Embeddings & Vector Databases", BLUE),
    ("07", "RAG Pipelines & LangChain", TEAL),
    ("08", "AI Agents, Tool Calling & Fine-Tuning", ORANGE_D),
    ("09", "LLM Evaluation, Safety & Cost", GREEN),
    ("10", "Interview Prep & Resume Tips", RED),
]
colw, cardh, vgap = 432, 62, 10
startx = [44, 44+432+8]
starty = 118
for i, (num, ttl, col) in enumerate(roadmap):
    ci = i // 5; row = i % 5
    x = startx[ci]; y = starty + row*(cardh+vgap)
    rrect(p, x, y, colw, cardh, fill=LIGHT, stroke=LINE, lw=1, radius=9)
    rrect(p, x+9, y+9, 62, 44, fill=col, radius=9)
    text(p, x+9, y+18, num, 22, WHITE, bold=True, align=1, width=62)
    text(p, x+84, y+13, f"WEEK {num}", 8.5, col, bold=True)
    text_wrapped(p, x+84, y+27, colw-96, 26, ttl, 12.5, INK, bold=True)
footer(p, 3)


# ============================================================================
# Week detail helper (pages 4-13)
# ============================================================================
def week_page(num, wk, ttl, accent, modules, flow):
    p = page()
    grad_band(p, 0, 0, W, 112, accent, tuple(min(accent[j]+0.13, 1) for j in range(3)))
    bw = measure(f"WEEK {wk}", 11, True) + 30
    rrect(p, 44, 26, bw, 28, fill=ORANGE, radius=14)
    text(p, 44, 33, f"WEEK {wk}", 11, WHITE, bold=True, align=1, width=bw)
    text_wrapped(p, 44, 60, W-88, 40, ttl, 24, WHITE, bold=True)

    n = len(modules)
    total_w = 872; gap = 16
    mw = (total_w - gap*(n-1)) / n
    mx = 44; my = 132; mh = 320
    for name, topics in modules:
        rrect(p, mx, my, mw, mh, fill=LIGHT, stroke=LINE, lw=1, radius=8)
        rrect(p, mx, my, mw, 44, fill=WHITE, stroke=LINE, lw=1, radius=8)
        rrect(p, mx+14, my+13, 10, 20, fill=accent, radius=3)
        text_wrapped(p, mx+32, my+13, mw-44, 22, name, 13, NAVY, bold=True)
        yy = my + 60
        for t in topics:
            circle(p, mx+25, yy+6, 2.6, fill=accent)
            text_wrapped(p, mx+38, yy, mw-52, 18, t, 10.8, INK)
            yy += 27
        mx += mw + gap

    # flow strip
    fy = 474
    text(p, 44, fy+8, "LEARNING FLOW", 9, GREY, bold=True)
    fx = 180; chip_w = 150
    for i, label in enumerate(flow):
        hl = (i == len(flow)-1)
        flow_chip(p, fx, fy, chip_w, label, fill=(accent if hl else NAVY), highlight=hl)
        nx = fx + chip_w
        if i < len(flow)-1:
            connector(p, nx+3, fy+15, 22)
        fx = nx + 28
    footer(p, num)

week_page(4, "01", "AI/ML Fundamentals, NLP & Statistics", NAVY,
    [("Intro to Generative AI",
      ["Evolution of AI", "Foundation Models", "LLMs & applications", "Open vs Closed models", "RNN basics"]),
     ("ML & NLP Fundamentals",
      ["AI vs ML vs DL vs GenAI", "Supervised / Unsupervised", "Overfitting & metrics", "Tokenization, TF-IDF", "Word embeddings"]),
     ("Statistics for AI",
      ["Mean, Median, Mode", "Variance & Std. Dev.", "Probability", "Normal distribution", "Correlation"])],
    ["Classical AI", "Machine Learning", "Generative AI"])

week_page(5, "02", "Python Core & Environment Setup", BLUE,
    [("Python Basics",
      ["Introduction to Python", "Installation & setup", "VS Code & Jupyter", "Variables & data types", "Operators", "Input / Output"]),
     ("Python Programming",
      ["Conditional statements", "Loops & control flow", "Functions & scope", "Exception handling", "Modules & packages"])],
    ["Python Setup", "Loops & Logic", "Functions & Modules"])

week_page(6, "03", "Data Structures & AI Libraries", TEAL,
    [("Python Data Structures",
      ["Lists & Tuples", "Sets & Dictionaries", "File handling", "Intro to NumPy", "Intro to Pandas"]),
     ("Python for AI",
      ["NumPy arrays", "Pandas DataFrames", "Data cleaning", "Visualization with Matplotlib"])],
    ["NumPy Arrays", "Pandas DataFrames", "Matplotlib Plots"])

week_page(7, "04", "Transformers Architecture & LLMs", ORANGE_D,
    [("Transformers",
      ["Tokens & tokenization", "Attention mechanism", "Self-attention", "Transformer architecture", "Encoder vs Decoder"]),
     ("Large Language Models",
      ["GPT, BERT, Llama", "Mistral, Gemini, Claude", "Context window", "Temperature", "Hallucinations"])],
    ["Tokens Input", "Attention Mechanism", "LLM Output"])

week_page(8, "05", "Prompt Engineering & Working with LLM APIs", NAVY,
    [("Prompt Engineering",
      ["Zero-shot", "One-shot & Few-shot", "Chain of Thought", "Role prompting", "Design best practices"]),
     ("Working with LLM APIs",
      ["OpenAI API", "Hugging Face models", "API parameters", "Model selection"])],
    ["Prompt Design", "OpenAI / HF API", "Structured Output"])

week_page(9, "06", "Embeddings & Vector Databases", BLUE,
    [("Embeddings",
      ["Word embeddings", "Sentence embeddings", "Semantic search", "Cosine similarity"]),
     ("Vector Databases",
      ["FAISS", "ChromaDB", "Pinecone (overview)", "Indexing", "Similarity search"])],
    ["Raw Data", "Sentence Embeddings", "Vector DB"])

week_page(10, "07", "RAG Pipelines & LangChain Framework", TEAL,
    [("Retrieval-Augmented Generation",
      ["Document loading", "Chunking", "Embeddings", "Retrieval", "Generation", "RAG pipeline"]),
     ("LangChain",
      ["Prompts", "Chains", "Memory", "Output parsers", "Document loaders"])],
    ["Document", "Chunk & Embed", "Retrieval", "LangChain"])

week_page(11, "08", "AI Agents, Tool Calling & Fine-Tuning", ORANGE_D,
    [("AI Agents & Application",
      ["Agent concepts", "Tool & function calling", "Memory", "Multi-agent systems", "MCP overview", "FastAPI & file uploads"]),
     ("Fine-tuning Concepts",
      ["Pre-training", "Fine-tuning", "LoRA & PEFT", "QLoRA", "RLHF overview"])],
    ["AI Agent", "Tool Calling", "Fine-Tuning"])

week_page(12, "09", "LLM Evaluation, AI Safety & Cost Optimization", GREEN,
    [("Evaluation & Responsible AI",
      ["LLM evaluation", "Hallucination detection", "Prompt evaluation", "Cost optimization", "AI safety & guardrails"])],
    ["LLM Evaluation", "Hallucination Control", "AI Safety & Cost"])

week_page(13, "10", "Interview Preparation & Resume Tips", RED,
    [("Interview Preparation",
      ["Python interview questions", "ML basics", "LLMs & RAG concepts", "LangChain", "Prompt engineering", "Resume tips"])],
    ["Technical Questions", "Mock Interviews", "Resume Building"])


# ============================================================================
# PAGE 14 — Tools & Tech Stack
# ============================================================================
p = page()
rrect(p, 0, 0, W, 10, fill=ORANGE, radius=0)
kicker(p, 44, 38, "Hands-on Ecosystem")
title(p, 44, 58, "Tools & Technology Stack")
groups = [
    ("Languages & Core", NAVY, ["Python", "NumPy", "Pandas", "Matplotlib"]),
    ("LLMs & APIs", ORANGE_D, ["OpenAI API", "Hugging Face", "GPT / Claude", "Gemini / Llama"]),
    ("Frameworks", TEAL, ["LangChain", "FastAPI", "RAG Pipelines", "Agents / MCP"]),
    ("Vector & Data", BLUE, ["FAISS", "ChromaDB", "Pinecone", "Embeddings"]),
]
gw, ggap, gx, gy, gh = 210, 14, 44, 128, 300
for i, (name, col, items) in enumerate(groups):
    x = gx + i*(gw+ggap)
    rrect(p, x, gy, gw, gh, fill=LIGHT, stroke=LINE, lw=1, radius=8)
    rrect(p, x, gy, gw, 48, fill=col, radius=8)
    rrect(p, x, gy+24, gw, 24, fill=col, radius=0)
    text(p, x, gy+16, name, 13, WHITE, bold=True, align=1, width=gw)
    yy = gy + 66
    for it in items:
        rrect(p, x+20, yy, gw-40, 38, fill=WHITE, stroke=LINE, lw=1, radius=6)
        text(p, x+20, yy+12, it, 11.5, INK, bold=True, align=1, width=gw-40)
        yy += 50
footer(p, 14)


# ============================================================================
# PAGE 15 — Career Outcomes
# ============================================================================
p = page()
rrect(p, 0, 0, W, 10, fill=ORANGE, radius=0)
kicker(p, 44, 38, "Career Ecosystem")
title(p, 44, 58, "Where This Takes You")
# left card
lx, ly, lw, lh = 44, 128, 432, 300
grad_band(p, lx, ly, lw, lh, rgb(0x18243F), rgb(0x273C69))
# round the corners visually by overlaying (skip; keep rect)
text(p, lx+28, ly+22, "Target Roles", 16, WHITE, bold=True)
roles = ["Generative AI Engineer", "LLM / Prompt Engineer", "AI Application Developer",
         "ML Engineer", "RAG / Search Engineer", "AI Automation Specialist"]
yy = ly + 62
for r in roles:
    text(p, lx+34, yy, ">", 13, ORANGE, bold=True)
    text(p, lx+52, yy, r, 12.5, WHITE)
    yy += 37
# right cards
rx, rw = 44+432+16, 424
rrect(p, rx, ly, rw, 138, fill=LIGHT, stroke=LINE, lw=1, radius=8)
rrect(p, rx, ly, 8, 138, fill=ORANGE, radius=4)
text(p, rx+28, ly+18, "You Will Build", 15, NAVY, bold=True)
text_wrapped(p, rx+28, ly+48, rw-52, 80,
    "End-to-end RAG chatbots, multi-agent tools, fine-tuned models and deployed "
    "FastAPI apps - a portfolio that proves real, job-ready capability.", 11.5, GREY, lh=1.3)
rrect(p, rx, ly+152, rw, 148, fill=LIGHT, stroke=LINE, lw=1, radius=8)
rrect(p, rx, ly+152, 8, 148, fill=TEAL, radius=4)
text(p, rx+28, ly+170, "Placement Support", 15, NAVY, bold=True)
supp = ["Technical interview preparation", "Resume & portfolio engineering", "Mock interviews & feedback"]
yy = ly+204
for it in supp:
    circle(p, rx+34, yy+6, 3, fill=TEAL)
    text(p, rx+46, yy, it, 12, INK)
    yy += 28
footer(p, 15)


# ============================================================================
# PAGE 16 — Closing / CTA
# ============================================================================
p = page()
grad_band(p, 0, 0, W, H, rgb(0x141E38), rgb(0x253A66))
rrect(p, 850, -70, 230, 230, fill=ORANGE, radius=40)
rrect(p, -70, 400, 210, 210, fill=NAVY2, radius=40)
brand_mark(p, 62, 55, 34)
text(p, 108, 58, "UPSKILL", 15, WHITE, bold=True)
text(p, 108+measure("UPSKILL ", 15, True)+4, 58, "FOUNDRY", 15, ORANGE, bold=True)
text(p, 60, 190, "Start Building the", 42, WHITE, bold=True)
text(p, 60, 238, "Future with AI.", 42, ORANGE, bold=True)
text_wrapped(p, 62, 320, 720, 40,
    "10 weeks. 24 modules. Real projects. A career-ready Generative AI skillset.", 15, MUTED)
bw = measure("Enroll Today  >", 14, True) + 50
rrect(p, 62, 385, bw, 40, fill=ORANGE, radius=20)
text(p, 62, 397, "Enroll Today  >", 14, WHITE, bold=True, align=1, width=bw)
text(p, 62, 470, "Upskill Foundry Institute  •  Generative AI Master Program", 11, FOOT, bold=True)


doc.save("Generative_AI_Master_Program.pdf")
print("Saved Generative_AI_Master_Program.pdf —", doc.page_count, "pages")
