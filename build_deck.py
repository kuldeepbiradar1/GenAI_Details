#!/usr/bin/env python3
"""
Generative AI Master Program — branded slide deck generator.
Builds an attractive 16:9 PPTX from the Upskill Foundry curriculum.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_AUTO_SIZE
from pptx.oxml.ns import qn
import copy

# ----------------------------------------------------------------------------
# Brand palette
# ----------------------------------------------------------------------------
NAVY      = RGBColor(0x1A, 0x27, 0x44)   # deep navy
NAVY2     = RGBColor(0x23, 0x33, 0x5C)   # lighter navy
ORANGE    = RGBColor(0xF5, 0x82, 0x20)   # brand orange
ORANGE_D  = RGBColor(0xD9, 0x6A, 0x0E)
BLUE      = RGBColor(0x2E, 0x6F, 0xD6)   # accent blue
TEAL      = RGBColor(0x1F, 0x9E, 0x8F)
GREEN     = RGBColor(0x2E, 0x7D, 0x5B)
RED       = RGBColor(0xB0, 0x3A, 0x3A)
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT     = RGBColor(0xF4, 0xF6, 0xFA)   # panel bg
LIGHT2    = RGBColor(0xE9, 0xED, 0xF4)
INK       = RGBColor(0x1B, 0x22, 0x33)   # body text
GREY      = RGBColor(0x62, 0x6B, 0x7A)   # muted text
LINE      = RGBColor(0xD5, 0xDC, 0xE6)

FONT      = "Calibri"
FONT_H    = "Calibri"

# 16:9
EMU_W = Inches(13.333)
EMU_H = Inches(7.5)

prs = Presentation()
prs.slide_width  = EMU_W
prs.slide_height = EMU_H
BLANK = prs.slide_layouts[6]


# ----------------------------------------------------------------------------
# Low-level helpers
# ----------------------------------------------------------------------------
def _set_fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color

def _no_line(shape):
    shape.line.fill.background()

def _line(shape, color, w=1.0):
    shape.line.color.rgb = color
    shape.line.width = Pt(w)

def _shadow_off(shape):
    try:
        shape.shadow.inherit = False
    except Exception:
        pass

def rect(slide, x, y, w, h, fill=None, line=None, lw=1.0, rounded=False, radius=0.08):
    shp_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(shp_type, x, y, w, h)
    if rounded:
        try:
            s.adjustments[0] = radius
        except Exception:
            pass
    if fill is None:
        s.fill.background()
    else:
        _set_fill(s, fill)
    if line is None:
        _no_line(s)
    else:
        _line(s, line, lw)
    _shadow_off(s)
    return s

def add_text(slide, x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
             space_after=4, line_spacing=1.0, wrap=True):
    """runs = list of paragraphs; each paragraph = list of (text, size, color, bold, font, italic)"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        p.space_before = Pt(0)
        p.line_spacing = line_spacing
        for (text, size, color, bold, *rest) in para:
            fnt = rest[0] if len(rest) > 0 and rest[0] else FONT
            ital = rest[1] if len(rest) > 1 else False
            r = p.add_run()
            r.text = text
            r.font.size = Pt(size)
            r.font.color.rgb = color
            r.font.bold = bold
            r.font.name = fnt
            r.font.italic = ital
    return tb

def gradient_fill(shape, c1, c2, angle=45):
    """Apply a linear gradient to a shape via raw XML."""
    sp = shape.fill._xPr  # spPr
    # remove existing fill
    for tag in ('a:noFill', 'a:solidFill', 'a:gradFill', 'a:blipFill', 'a:pattFill', 'a:grpFill'):
        for el in sp.findall(qn(tag)):
            sp.remove(el)
    grad = sp.makeelement(qn('a:gradFill'), {})
    gsLst = grad.makeelement(qn('a:gsLst'), {})
    def _gs(pos, col):
        gs = grad.makeelement(qn('a:gs'), {'pos': str(pos)})
        srgb = grad.makeelement(qn('a:srgbClr'), {'val': '%02X%02X%02X' % (col[0], col[1], col[2])})
        gs.append(srgb)
        return gs
    gsLst.append(_gs(0, c1))
    gsLst.append(_gs(100000, c2))
    grad.append(gsLst)
    lin = grad.makeelement(qn('a:lin'), {'ang': str(int(angle * 60000)), 'scaled': '1'})
    grad.append(lin)
    # insert grad before a:ln if present
    ln = sp.find(qn('a:ln'))
    if ln is not None:
        ln.addprevious(grad)
    else:
        sp.append(grad)

def new_slide():
    return prs.slides.add_slide(BLANK)

def bg(slide, color):
    r = rect(slide, 0, 0, EMU_W, EMU_H, fill=color)
    slide.shapes._spTree.remove(r._element)
    slide.shapes._spTree.insert(2, r._element)
    return r


# ----------------------------------------------------------------------------
# Reusable components
# ----------------------------------------------------------------------------
def brand_dot(slide, x, y, size=Inches(0.34)):
    """Small orange-ring logo mark."""
    outer = rect(slide, x, y, size, size, fill=ORANGE, rounded=True, radius=0.5)
    inner = rect(slide, x + Emu(int(size*0.28/1)), y + Emu(int(size*0.28/1)),
                 Emu(int(size*0.44)), Emu(int(size*0.44)), fill=WHITE, rounded=True, radius=0.5)
    return outer

def footer(slide, page, dark=False):
    col = RGBColor(0x9A, 0xA4, 0xB2) if not dark else RGBColor(0x8B, 0x97, 0xB0)
    add_text(slide, Inches(0.55), Inches(7.05), Inches(8), Inches(0.35),
             [[("Upskill Foundry Institute", 9, col, True),
               ("   •   Generative AI Master Program", 9, col, False)]],
             anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, Inches(10.5), Inches(7.05), Inches(2.3), Inches(0.35),
             [[(f"{page:02d}", 9, ORANGE if not dark else ORANGE, True),
               (" / 16", 9, col, False)]],
             align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)

def kicker(slide, x, y, text, color=ORANGE):
    """Small uppercase label with a leading bar."""
    rect(slide, x, y + Inches(0.02), Inches(0.32), Inches(0.16), fill=color, rounded=True, radius=0.5)
    add_text(slide, x + Inches(0.42), y - Inches(0.03), Inches(6), Inches(0.3),
             [[(text.upper(), 11.5, color, True)]], space_after=0)

def section_title(slide, x, y, text, sub=None, color=NAVY):
    add_text(slide, x, y, Inches(11.5), Inches(0.9),
             [[(text, 30, color, True, FONT_H)]], space_after=0)
    if sub:
        add_text(slide, x, y + Inches(0.62), Inches(11.5), Inches(0.5),
                 [[(sub, 13, GREY, False)]], space_after=0)

def check_row(slide, x, y, w, text, accent=BLUE):
    """A pill row with a check bullet."""
    card = rect(slide, x, y, w, Inches(0.42), fill=WHITE, rounded=True, radius=0.28)
    _line(card, LINE, 0.75)
    rect(slide, x, y + Inches(0.06), Inches(0.06), Inches(0.30), fill=accent, rounded=True, radius=0.5)
    add_text(slide, x + Inches(0.20), y, w - Inches(0.3), Inches(0.42),
             [[("✓  ", 11, accent, True), (text, 11.5, INK, False)]],
             anchor=MSO_ANCHOR.MIDDLE, space_after=0)

def stat_card(slide, x, y, w, h, big, label, accent=ORANGE):
    c = rect(slide, x, y, w, h, fill=WHITE, rounded=True, radius=0.10)
    _line(c, LINE, 1.0)
    rect(slide, x, y + Inches(0.14), Inches(0.07), h - Inches(0.28), fill=accent, rounded=True, radius=0.5)
    add_text(slide, x + Inches(0.28), y + Inches(0.16), w - Inches(0.4), Inches(0.6),
             [[(big, 30, NAVY, True, FONT_H)]], space_after=0)
    add_text(slide, x + Inches(0.30), y + h - Inches(0.5), w - Inches(0.4), Inches(0.4),
             [[(label, 11, GREY, True)]], space_after=0)

def flow_chip(slide, x, y, w, title, sub=None, fill=NAVY, tcol=WHITE, highlight=False):
    h = Inches(0.82) if sub else Inches(0.62)
    c = rect(slide, x, y, w, h, fill=fill, rounded=True, radius=0.16)
    if highlight:
        _line(c, ORANGE, 2.0)
    runs = [[(title, 12.5, tcol, True)]]
    if sub:
        runs.append([(sub, 9, RGBColor(0xC9, 0xD2, 0xE0) if tcol == WHITE else GREY, False)])
    add_text(slide, x + Inches(0.1), y, w - Inches(0.2), h, runs,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=2)
    return c

def connector(slide, x, y, w, color=ORANGE):
    rect(slide, x, y, w, Inches(0.045), fill=color, rounded=True, radius=0.5)


# ============================================================================
# SLIDE 1 — Title / Cover
# ============================================================================
s = new_slide()
bg(s, NAVY)
# gradient banner
band = rect(s, 0, 0, EMU_W, EMU_H, fill=NAVY)
gradient_fill(band, (0x14, 0x1E, 0x38), (0x25, 0x3A, 0x66), angle=30)
# decorative orange arcs (corner blocks)
rect(s, Inches(11.4), Inches(-1.2), Inches(3.5), Inches(3.5), fill=NAVY2, rounded=True, radius=0.5)
rect(s, Inches(12.1), Inches(5.4), Inches(3.2), Inches(3.2), fill=ORANGE, rounded=True, radius=0.5)
rect(s, Inches(-0.9), Inches(5.9), Inches(2.6), Inches(2.6), fill=NAVY2, rounded=True, radius=0.5)

# logo lockup
brand_dot(s, Inches(0.85), Inches(0.85), size=Inches(0.5))
add_text(s, Inches(1.5), Inches(0.82), Inches(6), Inches(0.6),
         [[("UPSKILL ", 15, WHITE, True), ("FOUNDRY", 15, ORANGE, True)],
          [("I N S T I T U T E", 8, RGBColor(0xB6,0xC1,0xD6), True)]],
         space_after=0, line_spacing=1.0)

# pill badge
badge = rect(s, Inches(0.85), Inches(2.35), Inches(3.1), Inches(0.44), fill=ORANGE, rounded=True, radius=0.5)
add_text(s, Inches(0.85), Inches(2.35), Inches(3.1), Inches(0.44),
         [[("🎓  COMPLETE CURRICULUM", 11, WHITE, True)]],
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)

# title
add_text(s, Inches(0.82), Inches(3.0), Inches(11), Inches(1.9),
         [[("Generative AI", 54, WHITE, True, FONT_H)],
          [("Master Program", 54, ORANGE, True, FONT_H)]],
         space_after=0, line_spacing=1.0)

add_text(s, Inches(0.88), Inches(4.95), Inches(9.7), Inches(0.9),
         [[("A comprehensive 10-week, industry-grade journey — from Python foundations to "
            "LLMs, RAG pipelines, AI agents, and production deployment.", 15,
            RGBColor(0xC9, 0xD2, 0xE0), False)]],
         space_after=0, line_spacing=1.12)

# bottom meta strip
metas = [("📅", "10 Weeks"), ("💻", "24 Live Modules"), ("🚀", "Hands-on Capstones"), ("🎯", "Placement Support")]
mx = Inches(0.88)
for icon, label in metas:
    add_text(s, mx, Inches(6.15), Inches(3.0), Inches(0.4),
             [[(icon + "  ", 13, ORANGE, True), (label, 12.5, WHITE, True)]],
             anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    mx += Inches(3.0)


# ============================================================================
# SLIDE 2 — Program at a Glance (Executive Summary)
# ============================================================================
s = new_slide()
bg(s, WHITE)
rect(s, 0, 0, EMU_W, Inches(0.14), fill=ORANGE)
kicker(s, Inches(0.6), Inches(0.5), "Curriculum Architecture")
section_title(s, Inches(0.6), Inches(0.82), "Program at a Glance")

# stat cards
sw = Inches(2.92); gap = Inches(0.18); sx = Inches(0.6); sy = Inches(1.95); sh = Inches(1.3)
stats = [("10", "Structured Weeks", ORANGE), ("24", "Class Modules", BLUE),
         ("10+", "Frameworks & Tools", TEAL), ("100%", "Industry Aligned", GREEN)]
for i, (b, l, c) in enumerate(stats):
    stat_card(s, sx + i*(sw+gap), sy, sw, sh, b, l, c)

# two stacks
stack_y = Inches(3.55); stack_h = Inches(3.15); stack_w = Inches(5.98)
def stack(x, title, icon, items, accent):
    card = rect(s, x, stack_y, stack_w, stack_h, fill=LIGHT, rounded=True, radius=0.06)
    _line(card, LINE, 1.0)
    head = rect(s, x, stack_y, stack_w, Inches(0.72), fill=accent, rounded=True, radius=0.06)
    add_text(s, x + Inches(0.32), stack_y, stack_w - Inches(0.5), Inches(0.72),
             [[(icon + "   ", 16, WHITE, True), (title, 16, WHITE, True, FONT_H)]],
             anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    yy = stack_y + Inches(0.95)
    for it in items:
        add_text(s, x + Inches(0.42), yy, stack_w - Inches(0.7), Inches(0.4),
                 [[("● ", 11, accent, True), (it, 12.5, INK, False)]],
                 anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        yy += Inches(0.52)

stack(Inches(0.6), "Foundation Stack  ·  Weeks 1–3", "🧱",
      ["Python masterclass & advanced data structures",
       "Statistics, probability & data analysis",
       "Core ML concepts, metrics & workflows",
       "NLP fundamentals, embeddings & TF-IDF"], NAVY)
stack(Inches(6.76), "Generative AI Stack  ·  Weeks 4–10", "🧠",
      ["Transformers, LLMs, prompt engineering & APIs",
       "Embeddings, vector DBs & RAG pipelines",
       "LangChain, AI agents & tool calling",
       "Fine-tuning (LoRA/PEFT), evaluation & careers"], ORANGE_D)
footer(s, 2)


# ============================================================================
# SLIDE 3 — 10-Week Roadmap
# ============================================================================
s = new_slide()
bg(s, WHITE)
rect(s, 0, 0, EMU_W, Inches(0.14), fill=ORANGE)
kicker(s, Inches(0.6), Inches(0.5), "Weekly Curriculum Roadmap")
section_title(s, Inches(0.6), Inches(0.82), "The 10-Week Journey")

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
# two columns of 5
colw = Inches(5.98); cardh = Inches(0.86); vgap = Inches(0.135)
startx = [Inches(0.6), Inches(6.76)]
starty = Inches(1.9)
for i, (num, title, col) in enumerate(roadmap):
    col_idx = i // 5
    row = i % 5
    x = startx[col_idx]
    y = starty + row*(cardh+vgap)
    card = rect(s, x, y, colw, cardh, fill=LIGHT, rounded=True, radius=0.10)
    _line(card, LINE, 1.0)
    numbox = rect(s, x + Inches(0.12), y + Inches(0.12), Inches(0.86), Inches(0.62),
                  fill=col, rounded=True, radius=0.16)
    add_text(s, x + Inches(0.12), y + Inches(0.12), Inches(0.86), Inches(0.62),
             [[(num, 22, WHITE, True, FONT_H)]], align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    add_text(s, x + Inches(1.16), y, colw - Inches(1.3), cardh,
             [[(f"WEEK {num}", 9, col, True)],
              [(title, 13, INK, True)]],
             anchor=MSO_ANCHOR.MIDDLE, space_after=1)
footer(s, 3)


# ============================================================================
# Week detail slides (4-13) — a helper
# ============================================================================
def week_slide(page, wk, title, accent, modules, flow):
    """modules = list of (module_name, [topics]); flow = list of chip labels"""
    s = new_slide()
    bg(s, WHITE)
    # header band
    band = rect(s, 0, 0, EMU_W, Inches(1.55), fill=accent)
    gradient_fill(band, (accent[0], accent[1], accent[2]),
                  (min(accent[0]+30,255), min(accent[1]+30,255), min(accent[2]+40,255)), angle=15)
    pill = rect(s, Inches(0.6), Inches(0.34), Inches(1.5), Inches(0.42), fill=ORANGE, rounded=True, radius=0.5)
    add_text(s, Inches(0.6), Inches(0.34), Inches(1.5), Inches(0.42),
             [[(f"WEEK {wk}", 12, WHITE, True)]], align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    add_text(s, Inches(0.6), Inches(0.82), Inches(12), Inches(0.7),
             [[(title, 26, WHITE, True, FONT_H)]], space_after=0)

    # module columns
    n = len(modules)
    total_w = Inches(12.13)
    gap = Inches(0.2)
    mw = Emu(int((total_w - gap*(n-1)) / n))
    mx = Inches(0.6)
    my = Inches(1.85)
    mh = Inches(4.55)
    for name, topics in modules:
        card = rect(s, mx, my, mw, mh, fill=LIGHT, rounded=True, radius=0.05)
        _line(card, LINE, 1.0)
        head = rect(s, mx, my, mw, Inches(0.62), fill=WHITE, rounded=True, radius=0.05)
        _line(head, LINE, 1.0)
        rect(s, mx + Inches(0.18), my + Inches(0.16), Inches(0.14), Inches(0.30), fill=accent, rounded=True, radius=0.3)
        add_text(s, mx + Inches(0.42), my, mw - Inches(0.55), Inches(0.62),
                 [[(name, 13.5, NAVY, True, FONT_H)]], anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        yy = my + Inches(0.78)
        for t in topics:
            add_text(s, mx + Inches(0.30), yy, mw - Inches(0.55), Inches(0.34),
                     [[("✓  ", 11, accent, True), (t, 11, INK, False)]],
                     anchor=MSO_ANCHOR.MIDDLE, space_after=0)
            yy += Inches(0.375)
        mx += mw + gap

    # flow strip at bottom
    fy = Inches(6.55)
    add_text(s, Inches(0.6), fy - Inches(0.02), Inches(3.5), Inches(0.3),
             [[("LEARNING FLOW", 9.5, GREY, True)]], space_after=0)
    fx = Inches(3.0)
    chip_w = Inches(2.1)
    for i, label in enumerate(flow):
        hl = (i == len(flow)-1)
        flow_chip(s, fx, fy - Inches(0.12), chip_w, label,
                  fill=accent if hl else NAVY, highlight=hl)
        fx_next = fx + chip_w
        if i < len(flow)-1:
            connector(s, fx_next + Inches(0.04), fy + Inches(0.06), Inches(0.32))
        fx = fx_next + Inches(0.4)
    footer(s, page)
    return s


# Week 1
week_slide(4, "01", "AI/ML Fundamentals, NLP & Statistics", NAVY,
    [("Intro to Generative AI",
      ["Evolution of AI", "Foundation Models", "LLMs & applications", "Open vs Closed models", "RNN basics"]),
     ("ML & NLP Fundamentals",
      ["AI vs ML vs DL vs GenAI", "Supervised / Unsupervised", "Overfitting & metrics", "Tokenization, TF-IDF", "Word embeddings"]),
     ("Statistics for AI",
      ["Mean, Median, Mode", "Variance & Std. Dev.", "Probability", "Normal distribution", "Correlation"])],
    ["Classical AI", "Machine Learning", "Generative AI"])

# Week 2
week_slide(5, "02", "Python Core & Environment Setup", BLUE,
    [("Python Basics",
      ["Introduction to Python", "Installation & setup", "VS Code & Jupyter", "Variables & data types", "Operators", "Input / Output"]),
     ("Python Programming",
      ["Conditional statements", "Loops & control flow", "Functions & scope", "Exception handling", "Modules & packages"])],
    ["Python Setup", "Loops & Logic", "Functions & Modules"])

# Week 3
week_slide(6, "03", "Data Structures & AI Libraries (NumPy / Pandas)", TEAL,
    [("Python Data Structures",
      ["Lists & Tuples", "Sets & Dictionaries", "File handling", "Intro to NumPy", "Intro to Pandas"]),
     ("Python for AI",
      ["NumPy arrays", "Pandas DataFrames", "Data cleaning", "Visualization with Matplotlib"])],
    ["NumPy Arrays", "Pandas DataFrames", "Matplotlib Plots"])

# Week 4
week_slide(7, "04", "Transformers Architecture & LLMs", ORANGE_D,
    [("Transformers",
      ["Tokens & tokenization", "Attention mechanism", "Self-attention", "Transformer architecture", "Encoder vs Decoder"]),
     ("Large Language Models",
      ["GPT, BERT, Llama", "Mistral, Gemini, Claude", "Context window", "Temperature", "Hallucinations"])],
    ["Tokens Input", "Attention Mechanism", "LLM Output"])

# Week 5
week_slide(8, "05", "Prompt Engineering & Working with LLM APIs", NAVY,
    [("Prompt Engineering",
      ["Zero-shot", "One-shot & Few-shot", "Chain of Thought", "Role prompting", "Design best practices"]),
     ("Working with LLM APIs",
      ["OpenAI API", "Hugging Face models", "API parameters", "Model selection"])],
    ["Prompt Design", "OpenAI / HF API", "Structured Output"])

# Week 6
week_slide(9, "06", "Embeddings & Vector Databases", BLUE,
    [("Embeddings",
      ["Word embeddings", "Sentence embeddings", "Semantic search", "Cosine similarity"]),
     ("Vector Databases",
      ["FAISS", "ChromaDB", "Pinecone (overview)", "Indexing", "Similarity search"])],
    ["Raw Data", "Sentence Embeddings", "Vector DB"])

# Week 7
week_slide(10, "07", "RAG Pipelines & LangChain Framework", TEAL,
    [("Retrieval-Augmented Generation",
      ["Document loading", "Chunking", "Embeddings", "Retrieval", "Generation", "RAG pipeline"]),
     ("LangChain",
      ["Prompts", "Chains", "Memory", "Output parsers", "Document loaders"])],
    ["Document", "Chunk & Embed", "Retrieval", "LangChain Response"])

# Week 8
week_slide(11, "08", "AI Agents, Tool Calling & Fine-Tuning", ORANGE_D,
    [("AI Agents & Application",
      ["Agent concepts", "Tool & function calling", "Memory", "Multi-agent systems", "MCP overview", "FastAPI & file uploads"]),
     ("Fine-tuning Concepts",
      ["Pre-training", "Fine-tuning", "LoRA & PEFT", "QLoRA", "RLHF overview"])],
    ["AI Agent", "Tool Calling", "Fine-Tuning"])

# Week 9
week_slide(12, "09", "LLM Evaluation, AI Safety & Cost Optimization", GREEN,
    [("Evaluation & Responsible AI",
      ["LLM evaluation", "Hallucination detection", "Prompt evaluation", "Cost optimization", "AI safety & guardrails"])],
    ["LLM Evaluation", "Hallucination Control", "AI Safety & Cost"])

# Week 10
week_slide(13, "10", "Interview Preparation & Resume Tips", RED,
    [("Interview Preparation",
      ["Python interview questions", "ML basics", "LLMs & RAG", "LangChain", "Prompt engineering", "Resume tips"])],
    ["Technical Questions", "Mock Interviews", "Resume Building"])


# ============================================================================
# SLIDE 14 — Tools & Tech Stack
# ============================================================================
s = new_slide()
bg(s, WHITE)
rect(s, 0, 0, EMU_W, Inches(0.14), fill=ORANGE)
kicker(s, Inches(0.6), Inches(0.5), "Hands-on Ecosystem")
section_title(s, Inches(0.6), Inches(0.82), "Tools & Technology Stack")

groups = [
    ("Languages & Core", NAVY, ["Python", "NumPy", "Pandas", "Matplotlib"]),
    ("LLMs & APIs", ORANGE_D, ["OpenAI API", "Hugging Face", "GPT / Claude", "Gemini / Llama"]),
    ("Frameworks", TEAL, ["LangChain", "FastAPI", "RAG Pipelines", "AI Agents / MCP"]),
    ("Vector & Data", BLUE, ["FAISS", "ChromaDB", "Pinecone", "Embeddings"]),
]
gw = Inches(2.92); ggap = Inches(0.18); gx = Inches(0.6); gy = Inches(2.0); gh = Inches(3.9)
for i, (name, col, items) in enumerate(groups):
    x = gx + i*(gw+ggap)
    card = rect(s, x, gy, gw, gh, fill=LIGHT, rounded=True, radius=0.06)
    _line(card, LINE, 1.0)
    head = rect(s, x, gy, gw, Inches(0.7), fill=col, rounded=True, radius=0.06)
    add_text(s, x, gy, gw, Inches(0.7), [[(name, 13.5, WHITE, True, FONT_H)]],
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    yy = gy + Inches(0.92)
    for it in items:
        chip = rect(s, x + Inches(0.28), yy, gw - Inches(0.56), Inches(0.52), fill=WHITE, rounded=True, radius=0.2)
        _line(chip, LINE, 1.0)
        add_text(s, x + Inches(0.28), yy, gw - Inches(0.56), Inches(0.52),
                 [[(it, 12, INK, True)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        yy += Inches(0.68)
footer(s, 14)


# ============================================================================
# SLIDE 15 — Career Outcomes
# ============================================================================
s = new_slide()
bg(s, WHITE)
rect(s, 0, 0, EMU_W, Inches(0.14), fill=ORANGE)
kicker(s, Inches(0.6), Inches(0.5), "Career Ecosystem")
section_title(s, Inches(0.6), Inches(0.82), "Where This Takes You")

# left: roles you can target
lx = Inches(0.6); ly = Inches(2.0); lw = Inches(6.0); lh = Inches(3.95)
card = rect(s, lx, ly, lw, lh, fill=NAVY, rounded=True, radius=0.05)
gradient_fill(card, (0x18, 0x24, 0x40), (0x27, 0x3C, 0x69), angle=25)
add_text(s, lx + Inches(0.4), ly + Inches(0.3), lw - Inches(0.6), Inches(0.5),
         [[("🎯  Target Roles", 17, WHITE, True, FONT_H)]], space_after=0)
roles = ["Generative AI Engineer", "LLM / Prompt Engineer", "AI Application Developer",
         "ML Engineer", "RAG / Search Engineer", "AI Automation Specialist"]
yy = ly + Inches(1.05)
for r in roles:
    add_text(s, lx + Inches(0.5), yy, lw - Inches(0.9), Inches(0.4),
             [[("→  ", 13, ORANGE, True), (r, 13.5, WHITE, False)]],
             anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    yy += Inches(0.46)

# right: what you build + support
rx = Inches(6.76); rw = Inches(5.97)
# capstone card
cap = rect(s, rx, ly, rw, Inches(1.85), fill=LIGHT, rounded=True, radius=0.06)
_line(cap, LINE, 1.0)
rect(s, rx, ly, Inches(0.12), Inches(1.85), fill=ORANGE, rounded=True, radius=0.5)
add_text(s, rx + Inches(0.4), ly + Inches(0.22), rw - Inches(0.6), Inches(0.5),
         [[("🚀  You Will Build", 16, NAVY, True, FONT_H)]], space_after=0)
add_text(s, rx + Inches(0.4), ly + Inches(0.78), rw - Inches(0.7), Inches(1.0),
         [[("End-to-end RAG chatbots, multi-agent tools, fine-tuned models and "
            "deployed FastAPI apps — a portfolio that proves real capability.", 12.5, GREY, False)]],
         space_after=0, line_spacing=1.15)
# support card
sup = rect(s, rx, ly + Inches(2.05), rw, Inches(1.9), fill=LIGHT, rounded=True, radius=0.06)
_line(sup, LINE, 1.0)
rect(s, rx, ly + Inches(2.05), Inches(0.12), Inches(1.9), fill=TEAL, rounded=True, radius=0.5)
add_text(s, rx + Inches(0.4), ly + Inches(2.27), rw - Inches(0.6), Inches(0.5),
         [[("🎓  Placement Support", 16, NAVY, True, FONT_H)]], space_after=0)
supp = ["Technical interview preparation", "Resume & portfolio engineering", "Mock interviews & feedback"]
yy = ly + Inches(2.85)
for it in supp:
    add_text(s, rx + Inches(0.45), yy, rw - Inches(0.8), Inches(0.34),
             [[("✓  ", 12, TEAL, True), (it, 12.5, INK, False)]],
             anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    yy += Inches(0.34)
footer(s, 15)


# ============================================================================
# SLIDE 16 — Closing / CTA
# ============================================================================
s = new_slide()
bg(s, NAVY)
band = rect(s, 0, 0, EMU_W, EMU_H, fill=NAVY)
gradient_fill(band, (0x14, 0x1E, 0x38), (0x25, 0x3A, 0x66), angle=30)
rect(s, Inches(11.8), Inches(-1.0), Inches(3.2), Inches(3.2), fill=ORANGE, rounded=True, radius=0.5)
rect(s, Inches(-1.0), Inches(5.6), Inches(3.0), Inches(3.0), fill=NAVY2, rounded=True, radius=0.5)

brand_dot(s, Inches(0.85), Inches(0.85), size=Inches(0.5))
add_text(s, Inches(1.5), Inches(0.82), Inches(6), Inches(0.6),
         [[("UPSKILL ", 15, WHITE, True), ("FOUNDRY", 15, ORANGE, True)]], space_after=0)

add_text(s, Inches(0.85), Inches(2.7), Inches(11.5), Inches(1.6),
         [[("Start Building the", 44, WHITE, True, FONT_H)],
          [("Future with AI.", 44, ORANGE, True, FONT_H)]],
         space_after=0, line_spacing=1.0)
add_text(s, Inches(0.9), Inches(4.5), Inches(10), Inches(0.8),
         [[("10 weeks. 24 modules. Real projects. A career-ready Generative AI skillset.", 16,
            RGBColor(0xC9, 0xD2, 0xE0), False)]], space_after=0)

# CTA pill
cta = rect(s, Inches(0.9), Inches(5.55), Inches(3.6), Inches(0.62), fill=ORANGE, rounded=True, radius=0.5)
add_text(s, Inches(0.9), Inches(5.55), Inches(3.6), Inches(0.62),
         [[("Enroll Today  →", 15, WHITE, True)]], align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, space_after=0)
add_text(s, Inches(0.92), Inches(6.7), Inches(11), Inches(0.4),
         [[("Upskill Foundry Institute  •  Generative AI Master Program", 11,
            RGBColor(0x9A, 0xA4, 0xB2), True)]], space_after=0)


prs.save("Generative_AI_Master_Program.pptx")
print("Saved Generative_AI_Master_Program.pptx with", len(prs.slides.__iter__.__self__._sldIdLst), "slides")
