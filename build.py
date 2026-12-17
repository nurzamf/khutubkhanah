import json, html, os

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

def month_name(ym):
    y, m = ym.split("-")
    return f"{MONTHS[int(m) - 1]} {y}"

def esc(x):
    return html.escape(str(x), quote=True)


def fmt_date(d):
    y, m, day = d.split("-")
    return f"{int(day)} {MONTHS[int(m) - 1][:3]} {y}"

def extras(b):
    out = ""
    notes = b.get("notes") or []
    if notes:
        out += '<h4>Thoughts</h4><ul class="log">' + "".join(
            f'<li><time datetime="{esc(n["date"])}">{esc(fmt_date(n["date"]))}</time><span>{esc(n["text"])}</span></li>'
            for n in reversed(notes)) + "</ul>"
    quotes = b.get("quotes") or []
    if quotes:
        out += "<h4>Quotes</h4>" + "".join(
            f'<blockquote>{esc(q["text"])}' + (f'<cite>Page {esc(q["page"])}</cite>' if q.get("page") else "") + "</blockquote>"
            for q in quotes)
    return out

def reading_li(b):
    pages = int(b.get("pages") or 0)
    page = int(b.get("page") or 0)
    prog = f"{page} of {pages}" if pages else f"page {page}"
    rows = ""
    if b.get("genre"):
        rows += f"<dt>Genre</dt><dd>{esc(b['genre'])}</dd>"
    rows += f"<dt>Progress</dt><dd>Page {esc(prog)}</dd>"
    rows += f"<dt>Started</dt><dd>{esc(month_name(b['started']))}</dd>"
    return (f'<li><details><summary><span class="t">{esc(b["title"])}<small>{esc(b["author"])}</small></span>'
            f'<span>{esc(prog)}</span></summary><div class="more"><dl>{rows}</dl>{extras(b)}</div></details></li>')

def read_li(b):
    rows = ""
    if b.get("genre"):
        rows += f"<dt>Genre</dt><dd>{esc(b['genre'])}</dd>"
    if b.get("pages"):
        rows += f"<dt>Pages</dt><dd>{esc(b['pages'])}</dd>"
    rows += f"<dt>Finished</dt><dd>{esc(month_name(b['finished']))}</dd>"
    rows += f"<dt>Rating</dt><dd>{esc(b['rating'])} out of 5</dd>"
    note = f"<p>{esc(b['note'])}</p>" if b.get("note") else ""
    month = month_name(b["finished"]).split()[0]
    return (f'<li><details><summary><span class="t">{esc(b["title"])}<small>{esc(b["author"])}</small></span>'
            f'<span>{esc(month)}, {esc(b["rating"])}/5</span></summary><div class="more"><dl>{rows}</dl>{note}{extras(b)}</div></details></li>')

def main():
    data = json.load(open("books.json", encoding="utf-8"))
    tpl = open("template.html", encoding="utf-8").read()
    goal = int(data["goal"])
    count = len(data["read"])
    pct = min(100, round(count / goal * 100)) if goal else 0
    if data["reading"]:
        reading = "<ul>" + "".join(reading_li(b) for b in data["reading"]) + "</ul>"
    else:
        reading = '<p style="color:var(--mute);margin:0">Nothing at the moment.</p>'
    if data["read"]:
        read = "<ul>" + "".join(read_li(b) for b in reversed(data["read"])) + "</ul>"
    else:
        read = '<p style="color:var(--mute);margin:0">No books yet.</p>'
    out = (tpl.replace("{{COUNT}}", str(count)).replace("{{GOAL}}", str(goal))
              .replace("{{PCT}}", str(pct)).replace("{{YEAR}}", str(data["year"]))
              .replace("{{READING}}", reading).replace("{{READ}}", read))
    os.makedirs("dist", exist_ok=True)
    open("dist/index.html", "w", encoding="utf-8").write(out)
    print("built", count, "read,", len(data["reading"]), "reading")

main()
