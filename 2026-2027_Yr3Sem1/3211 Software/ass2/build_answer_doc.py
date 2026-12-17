# -*- coding: utf-8 -*-
"""Build COMP3211 Assignment 2 answer sheet (.docx)."""
import copy
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

DARK = RGBColor(0x1A, 0x1A, 0x1A)
GREY = RGBColor(0x5F, 0x5F, 0x5F)
ACCENT = RGBColor(0x1F, 0x3B, 0x57)

doc = Document()

# ---------- page setup ----------
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(2.1), Cm(2.0)
sec.left_margin, sec.right_margin = Cm(2.3), Cm(2.3)
CONTENT_W = 21.0 - 4.6

# ---------- base styles ----------
normal = doc.styles["Normal"]
normal.font.name = "Cambria"
normal.font.size = Pt(10.5)
normal.font.color.rgb = DARK
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Cambria")
pf = normal.paragraph_format
pf.space_before, pf.space_after = Pt(0), Pt(6)
pf.line_spacing = 1.26

h1 = doc.styles["Heading 1"]
h1.font.name = "Segoe UI"
h1.element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI")
h1.font.size = Pt(13)
h1.font.bold = True
h1.font.color.rgb = ACCENT
h1.paragraph_format.space_before = Pt(15)
h1.paragraph_format.space_after = Pt(8)
h1.paragraph_format.keep_with_next = True


def shade(el, hexcolor):
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), hexcolor)
    el.append(sh)


def para_bottom_border(p, color="1F3B57", size=8):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    pPr.append(pbdr)


def add_field(par, instr):
    r = par.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = "1"
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    r._r.append(f1); r._r.append(it); r._r.append(f2); r._r.append(t); r._r.append(f3)
    return r


def heading(num, title, marks, brk=False):
    p = doc.add_paragraph(style="Heading 1")
    if brk:
        p.paragraph_format.page_break_before = True
    p.paragraph_format.tab_stops.add_tab_stop(Cm(CONTENT_W), WD_TAB_ALIGNMENT.RIGHT)
    p.add_run(f"{num}   {title}")
    r = p.add_run(f"\t{marks}")
    r.font.size = Pt(9)
    r.font.bold = False
    r.font.color.rgb = GREY
    para_bottom_border(p)
    return p


def body(text, italic=False, size=10.5, space_after=6, indent=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    if indent:
        p.paragraph_format.left_indent = Cm(indent)
    r = p.add_run(text)
    r.italic = italic
    r.font.size = Pt(size)
    return p


def rich(parts, space_after=6, indent=0):
    """parts: list of (text, bold, italic)"""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    if indent:
        p.paragraph_format.left_indent = Cm(indent)
    for text, b, i in parts:
        r = p.add_run(text)
        r.bold, r.italic = b, i
    return p


def bullet(text, lead=None):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.55)
    p.paragraph_format.first_line_indent = Cm(-0.55)
    p.paragraph_format.space_after = Pt(3)
    p.add_run("— ").font.color.rgb = GREY
    if lead:
        p.add_run(lead).bold = True
    p.add_run(text)
    return p


def spacer(pt=7):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    pPr = p._p.get_or_add_pPr()
    rPr = OxmlElement("w:rPr")
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(pt * 2)))
    rPr.append(sz); pPr.append(rPr)
    return p


def caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run(text)
    r.italic = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = GREY
    return p


def make_table(headers, rows, widths, font=9, align_center=None, header_fill="E8EDF2"):
    align_center = align_center or []
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tbl = t._tbl
    tblPr = tbl.tblPr

    borders = OxmlElement("w:tblBorders")
    for edge, sz in (("top", 8), ("bottom", 8), ("left", 0), ("right", 0),
                     ("insideH", 4), ("insideV", 0)):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single" if sz else "none")
        e.set(qn("w:sz"), str(sz))
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "9BA7B4" if sz == 8 else "C9D2DA")
        borders.append(e)
    tblPr.append(borders)

    # cell margins
    mar = OxmlElement("w:tblCellMar")
    for side, v in (("top", 48), ("bottom", 48), ("left", 90), ("right", 90)):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblPr.append(mar)

    hdr = t.rows[0]
    trPr = hdr._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)

    def fill_cell(cell, text, bold=False, center=False, mono=False):
        cell.text = ""
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.12
        if center:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        r.bold = bold
        r.font.size = Pt(font)
        if mono:
            r.font.name = "Consolas"
            r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")

    for i, h in enumerate(headers):
        c = hdr.cells[i]
        fill_cell(c, h, bold=True, center=True)
        shade(c._tc.get_or_add_tcPr(), header_fill)

    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            fill_cell(cells[i], str(v), center=(i in align_center), mono=(i in align_center and font <= 9))

    for row in t.rows:
        trPr = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)
    for i, w in enumerate(widths):
        t.columns[i].width = Cm(w)
    return t


# =====================================================================
# Title block
# =====================================================================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run("COMP3211  SOFTWARE ENGINEERING  ·  FALL 2026")
r.font.name = "Segoe UI"
r.font.size = Pt(8.5)
r.font.bold = True
r.font.color.rgb = GREY

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(4)
r = p.add_run("Assignment 2")
r.font.name = "Segoe UI"
r.font.size = Pt(24)
r.font.bold = True
r.font.color.rgb = ACCENT

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
r = p.add_run("WU Peihang    ·    Student ID 24108869D    ·    12 November 2026")
r.font.name = "Segoe UI"
r.font.size = Pt(9)
r.font.color.rgb = GREY
para_bottom_border(p, "C9D2DA", 6)

# =====================================================================
# Q1
# =====================================================================
heading("1", "Class Diagram", "13 marks")

body("The diagram below shows the classes of the order management system, their attributes and operations, "
     "and the associations that link them. As required, no attribute types, operation parameters or return types "
     "are shown, and no getter or setter operations are defined; association names and navigability are omitted, "
     "while the kind of every association and the multiplicity of both of its ends are given.")

pic = doc.add_paragraph()
pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
pic.paragraph_format.space_before = Pt(8)
pic.paragraph_format.space_after = Pt(0)
pic.add_run().add_picture("class_diagram.png", width=Cm(16.2))
caption("Figure 1.  UML class diagram of the order management system.")

_t = body("Class and member design", italic=True, size=9.5, space_after=4)
_t.paragraph_format.page_break_before = True
make_table(
    ["Class", "Attributes", "Operations", "Justification"],
    [
        ["Product", "name\nprice\nquantityInStock", "updatePrice()\nupdateStock()",
         "Name, price and stock quantity are recorded for each product; the price and the quantity may both be updated, "
         "so the two update operations are placed on the class that owns the data."],
        ["Customer", "phoneNumber\naddress", "placeOrder()",
         "Phone number and address are recorded for every customer, so they belong to the general class; "
         "\u201call customers can place orders\u201d gives the operation."],
        ["Person", "name", "\u2014",
         "Only the name of a person is recorded, so the attribute is declared in the subclass and not repeated in Customer."],
        ["Company", "governmentRegistrationNo", "\u2014",
         "Only the government registration number of a company is recorded."],
        ["Order", "date", "addItem()",
         "The date is plain data of an order; the customer is a link to another object rather than an attribute. "
         "An item is created for its order and attached to it automatically, so the adding operation belongs to the "
         "order itself rather than to the caller, hence addItem()."],
        ["OrderItem", "quantity\npriceAtCreation", "\u2014",
         "An item specifies the quantity and the price at the time the item was created. This price is a snapshot: "
         "it differs from Product.price, which may be updated later."],
    ],
    widths=[2.0, 3.9, 3.1, 7.2], font=8.8,
)

spacer(9)
body("Associations and multiplicities", italic=True, size=9.5, space_after=4)
make_table(
    ["Association", "Kind", "Multiplicity", "Justification"],
    [
        ["Person, Company \u2014 Customer", "Generalization", "\u2014",
         "The system has two kinds of customer; both inherit phoneNumber, address and placeOrder()."],
        ["Customer \u2014 Order", "Association", "1  \u2014  0..*",
         "Every order is placed by exactly one customer. A customer may have placed no order yet, so the Order end is 0..*."],
        ["Order \u2014 OrderItem", "Composition", "1  \u2014  1..*",
         "An item must be created for a specified order and is then added automatically, and items may never be removed; "
         "an item has no meaning without its order, and an order without any item is not a meaningful order either, "
         "which gives the 1..* multiplicity at the item end. This is a whole\u2013part relation with a bound lifetime."],
        ["OrderItem \u2014 Product", "Association", "*  \u2014  1",
         "Each item is for exactly one product, but a product may appear in any number of items and exists independently "
         "of them, so the item only refers to the product."],
    ],
    widths=[4.4, 2.8, 2.4, 6.6], font=8.8, align_center=[2],
)

spacer(9)
body("Two consequences of the requirements are worth stating explicitly. First, no operation removes an order item: "
     "items may not be removed, so the only operation on the composition is the automatic addition performed by "
     "Order.addItem(). Second, the price stored in OrderItem is deliberately not the price of the product: the item "
     "records the price at creation time, whereas Product.price is updatable, and the two values must be able to differ.")

# =====================================================================
# Q2
# =====================================================================
heading("2", "Architectural Design", "12 marks", brk=True)

body("Both designs are client\u2013server; they differ only in where the boundary between client and server is drawn. "
     "The advantage claimed for each design below follows from that boundary alone.")

body("Design 1 \u2014 presentation and application processing on the client, database on the server",
     italic=True, size=9.8, space_after=4)

D1 = ("The advantage of Design 1 is that routine user interaction never crosses the network, so the interface stays "
      "responsive and the server is kept off the critical path of interaction and computation. Because the application "
      "processing layer runs on the client, each business calculation \u2014 validating an order, recomputing a total, "
      "refreshing a form \u2014 executes on the user's own CPU, and only the resulting data requests travel to the "
      "database layer. The delay a user perceives is therefore set by local computation rather than by network "
      "round-trip time, so the application remains usable over slow or congested links, and because the processing load "
      "is spread over the clients, the same server hardware can serve more concurrent users than in Design 2, where it "
      "must also execute every user's business logic. The gain is largest when processing is heavy relative to the data "
      "touched. The price is that the business rules now live on every client, so a rule change must be redistributed "
      "to all of them.")
body(D1, space_after=10)

body("Design 2 \u2014 only presentation on the client, application processing and database on the server",
     italic=True, size=9.8, space_after=4)

D2 = ("The advantage of Design 2 is that the application logic has a single deployment point, so a change is made once "
      "and every user behaves consistently. Because both the application processing and the database layers run on the "
      "server, a client holds presentation code only: a new pricing policy or a corrected validation takes effect for "
      "every user on their next request, with no client upgrade and no version skew between users. Maintenance is thus "
      "concentrated on one machine instead of being repeated on every desktop. The same boundary keeps the rules and the "
      "data inside one trust domain, since the logic that decides what a user may see or change is never shipped to, or "
      "executed on, a machine the organisation does not control. The gain is largest when rules change often, or when "
      "clients are numerous and heterogeneous. The price is a round trip for every interaction and a heavier server.")
body(D2)

# =====================================================================
# Q3
# =====================================================================
heading("3", "Software Testing", "12 marks")

body("The method contains four branch statements: C3, the condition of the while loop on line 3; C6, the condition of "
     "the for loop on line 6; C8, the condition of the if on line 8; and C13, the condition of the if on line 13. Each "
     "of them may be unevaluated (--), evaluate only to true, evaluate only to false, or evaluate to both. The "
     "feasible combinations are fixed by the way control can flow through the method.")

bullet("The outer loop can never leave through C3. For i < str.length() to become false, i would have to reach "
       "str.length(); but i is incremented only when isLD is true, and at i = str.length()\u22121 the body of the inner "
       "loop is never executed, so isLD stays false and the loop breaks on line 16. Hence C3 evaluates only to false "
       "(empty string) or only to true (non-empty string), and {true, false} is infeasible.", lead="C3: ")

bullet("The condition always evaluates to false at least once. Whatever the path, execution reaches an outer iteration in which "
       "the inner loop either runs to the end of the string or, when i is the last index, is not entered at all; in both "
       "cases j < str.length() is false. So C6 is either {false} or {true, false}, and {true} is infeasible. C6 = {false} "
       "occurs only for a string of length 1, whose single iteration starts at the last index.", lead="C6: ")

bullet("It is evaluated only when C6 is true, so it is not evaluated (--) exactly when the string has length 1. Otherwise {false} "
       "means that no leading letter occurs again to its right; {true} means every scan that runs matches at its first "
       "character; {true, false} means some scan rejects a character before finding a match.", lead="C8: ")

bullet("It is evaluated once per iteration and is false in the last iteration, because that is how the loop "
       "terminates; {true} is therefore infeasible. It is {false} when no leading letter is a left-duplicate, and "
       "{true, false} otherwise.", lead="C13: ")

bullet("If C13 = {false} the loop stops at the first scan that finds no match, which forces C8 = {false}; conversely "
       "C13 = {true, false} requires at least one increment, hence at least one evaluation of C8 to true. Together with "
       "C6 = {false} forcing C8 = --, exactly five signatures survive.", lead="Coupling: ")

spacer(9)
body("Table 1. Feasible branch-coverage signatures", italic=True, size=9.2, space_after=4)
make_table(
    ["Signature", "C3", "C6", "C8", "C13", "Description"],
    [
        ["S1", "false", "--", "--", "--", "Empty string: the while condition is evaluated once and is false."],
        ["S2", "true", "false", "--", "false", "Length 1: the inner loop is never entered."],
        ["S3", "true", "true, false", "false", "false", "No leading letter is a left-duplicate."],
        ["S4", "true", "true, false", "true", "true, false", "Every scan matches at its first character, and the last index is reached."],
        ["S5", "true", "true, false", "true, false", "true, false", "Some scan rejects a character before a later match."],
    ],
    widths=[1.7, 1.4, 2.3, 2.4, 3.0, 5.4], font=8.6, align_center=[0, 1, 2, 3, 4],
)

spacer(9)
body("Table 2. Test set T", italic=True, size=9.2, space_after=4)
make_table(
    ["ID", "Input", "Expected return", "C3", "C6", "C8", "C13"],
    [
        ["T1", '""', '""', "false", "--", "--", "--"],
        ["T2", '"a"', '"a"', "true", "false", "--", "false"],
        ["T3", '"ab"', '"ab"', "true", "true, false", "false", "false"],
        ["T4", '"aa"', '"a"', "true", "true, false", "true", "true, false"],
        ["T5", '"aba"', '"ba"', "true", "true, false", "true, false", "true, false"],
    ],
    widths=[1.3, 2.0, 2.8, 1.6, 2.4, 2.4, 3.5], font=8.8, align_center=[0, 1, 2, 3, 4, 5, 6],
)

spacer(9)
body("How each test reaches its signature", italic=True, size=9.5, space_after=4)
bullet("The while condition is evaluated once, i = 0 < 0 is false, and nothing else is executed.", lead="T1 (\u201c\u201d). ")
bullet("i = 0; the for condition is false at once (j = 1), C8 is never reached, isLD remains false and the loop breaks; "
       "substring(0) returns the whole string.", lead="T2 (\u201ca\u201d). ")
bullet("\u2018a\u2019 does not occur to its right, so C8 is false once and the scan ends; isLD is false and the loop breaks; "
       "nothing is removed.", lead="T3 (\u201cab\u201d). ")
bullet("i = 0: \u2018a\u2019 matches at j = 1, so C8 is true and isLD is true, and i becomes 1; at i = 1 the for condition is "
       "false, isLD is false and the loop breaks. substring(1) = \u201ca\u201d.", lead="T4 (\u201caa\u201d). ")
bullet("i = 0: \u2018b\u2019 is rejected and then \u2018a\u2019 matches, so C8 takes both values and i becomes 1; at i = 1 \u2018b\u2019 does "
       "not occur to its right, so C8 is false, isLD is false and the loop breaks. substring(1) = \u201cba\u201d.",
       lead="T5 (\u201caba\u201d). ")

spacer(2)
body("Every feasible signature has exactly one representative in T, so for any unit test t of the method there is a "
     "test in T \u2014 the one with the same signature \u2014 that has the same branch coverage on the method.")

# =====================================================================
# Q4
# =====================================================================
heading("4", "Software Maintenance", "13 marks", brk=True)

body("1.  Centralized versus distributed version control systems", italic=True, size=9.8, space_after=4)

A1 = ("A centralized system such as Subversion keeps a single repository, held on one server, and that repository is the "
      "only place where versions and their history exist; each developer's workspace contains only the files checked out "
      "from it, at one revision, and no history. A distributed system such as Git gives every developer a clone of the "
      "entire repository, so there are as many repositories as there are developers, plus in practice one shared "
      "repository that they agree to treat as authoritative, and each workspace is itself a complete repository holding "
      "the full history and every branch. The essential difference is therefore not how many servers exist, but that in "
      "the distributed case the developer's workspace is a full repository, which is why committing, branching and "
      "browsing history all work offline.")
body(A1, space_after=10)

body("2.  Three essential key features provided by all version control systems", italic=True, size=9.8, space_after=4)
body("Whatever their architecture, version control systems support the same three core functions.")

bullet("Every check-in is given a unique identifier, and the component versions that make up a release are frozen as a "
       "baseline, so any earlier release can be rebuilt exactly and a faulty change can be rolled back.",
       lead="Version and release identification. ")
bullet("The system records which component was changed, by whom, when and why, so a defect can be traced back to the "
       "change that introduced it and the evolution of the product can be audited.",
       lead="Change history recording. ")
bullet("Branching lets developers work in parallel on separate codelines without disturbing one another, and merging "
       "later recombines their changes into a single consistent version, which is what makes concurrent development "
       "on one product possible.", lead="Support for independent development. ")

# ---------- footer ----------
footer = sec.footer
try:
    doc.styles["Footer"].paragraph_format.tab_stops.clear_all()
except Exception:
    pass
fp = footer.paragraphs[0]
fp.paragraph_format.tab_stops.clear_all()
fp.paragraph_format.tab_stops.add_tab_stop(Cm(CONTENT_W), WD_TAB_ALIGNMENT.RIGHT)
r = fp.add_run("COMP3211 Assignment 2  ·  WU Peihang  ·  24108869D")
r.font.size = Pt(7.5); r.font.color.rgb = GREY; r.font.name = "Segoe UI"
r = fp.add_run("\tPage ")
r.font.size = Pt(7.5); r.font.color.rgb = GREY; r.font.name = "Segoe UI"
r = add_field(fp, " PAGE ")
r.font.size = Pt(7.5); r.font.color.rgb = GREY; r.font.name = "Segoe UI"
r = fp.add_run(" of ")
r.font.size = Pt(7.5); r.font.color.rgb = GREY; r.font.name = "Segoe UI"
r = add_field(fp, " NUMPAGES ")
r.font.size = Pt(7.5); r.font.color.rgb = GREY; r.font.name = "Segoe UI"

cp = doc.core_properties
cp.author = "WU Peihang"
cp.last_modified_by = "WU Peihang"
cp.title = "COMP3211 Assignment 2"
cp.subject = "COMP3211 Software Engineering, Fall 2026"
cp.keywords = "class diagram, client-server architecture, branch coverage, version control"

doc.save("WU Peihang-24108869D-Assignment2.docx")

# word counts
for name, txt in (("D1", D1), ("D2", D2), ("Q4-1", A1)):
    print(name, "words:", len(txt.split()))
print("saved docx")
