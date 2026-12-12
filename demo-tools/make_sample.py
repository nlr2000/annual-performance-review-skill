import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sample_data import *
from docx import Document
from docx.shared import Pt, RGBColor

out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
NOTE = "Synthetic demo: every person, company and number here is invented."

# Paste-ready text, one block per field
md = [f"# {TITLE}", f"_{EMPLOYEE}. Review period: {PERIOD}._", f"_{NOTE}_", "",
      "## Paste-ready text (one block per form field)", ""]
for name, paras in FIELDS:
    md += [f"### {name}", "```", "\n\n".join(paras), "```", ""]
md += ["## Appendix", "", "### Sources", "", "| Win | Credit | Source |", "|---|---|---|"]
md += [f"| {w} | {c} | {s} |" for w, c, s in SOURCES]
md += ["", "### Goal chain", ""] + [f"- {c}" for c in CHAINS]
md += ["", "### Impact workings", ""] + [f"- {c}" for c in WORKINGS]
md += ["", "### Tone check notes", ""] + [f"- {c}" for c in TONE]
(out / "sample-review.md").write_text("\n".join(md) + "\n")

# Word file
d = Document()
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
d.add_heading(TITLE, 0)
p = d.add_paragraph(f"{EMPLOYEE}\nReview period: {PERIOD}")
r = d.add_paragraph().add_run(NOTE); r.italic = True; r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
for name, paras in FIELDS:
    d.add_heading(name, 1)
    for t in paras:
        d.add_paragraph(t, style="List Bullet" if name.startswith(("2", "3", "4")) else None)
d.add_page_break()
d.add_heading("Appendix", 1)
d.add_heading("Sources", 2)
t = d.add_table(rows=1, cols=3); t.style = "Light Grid Accent 1"
for i, h in enumerate(["Win", "Credit", "Source"]): t.rows[0].cells[i].text = h
for row in SOURCES:
    cells = t.add_row().cells
    for i, v in enumerate(row): cells[i].text = v
for head, items in [("Goal chain", CHAINS), ("Impact workings", WORKINGS), ("Tone check notes", TONE)]:
    d.add_heading(head, 2)
    for it in items: d.add_paragraph(it, style="List Bullet")
d.save(out / "sample-review.docx")
(out / "sample-run-chat.json").write_text(json.dumps(
    [{"speaker": s, "text": t, "caption": c} for s, t, c in CHAT], indent=1))
words = sum(len(t.split()) for t in FIELDS[0][1])
print("accomplishments words:", words)
