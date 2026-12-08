def convert_md_to_html(md_text):
    html_lines = []
    for line in md_text.splitlines():
        line = line.strip()
        if line.startswith("## "):
            html_lines.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith("# "):
            html_lines.append(f"<h1>{line[2:]}</h1>")
        elif line:
            html_lines.append(f"<p>{line}</p>")
    return "\n".join(html_lines)

if __name__ == "__main__":
    sample = "# My Project\n## Overview\nThis is a sample paragraph."
    print(convert_md_to_html(sample))
