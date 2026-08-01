from pathlib import Path


class SVGWriter:
    def __init__(
        self,
        font_size=8,
        line_height=10,
        font_family="Consolas, monospace",
        text_color="#c9d1d9",
        background="#0d1117",
    ):
        self.font_size = font_size
        self.line_height = line_height
        self.font_family = font_family
        self.text_color = text_color
        self.background = background

    def write(self, ascii_rows, output_file):
        width = max(len(row) for row in ascii_rows) * 6 + 20
        height = len(ascii_rows) * self.line_height + 20

        svg = []

        svg.append(f"""<svg xmlns="http://www.w3.org/2000/svg"
width="{width}"
height="{height}"
viewBox="0 0 {width} {height}">""")

        svg.append(f"""
<rect width="100%" height="100%" fill="{self.background}"/>

<style>
text {{
font-family:{self.font_family};
font-size:{self.font_size}px;
fill:{self.text_color};
white-space:pre;
}}
</style>
""")

        for i, row in enumerate(ascii_rows):

            y = 20 + i * self.line_height

            svg.append(f'<text x="10" y="{y}">{row}</text>')

        svg.append("</svg>")

        Path(output_file).write_text(
            "\n".join(svg),
            encoding="utf-8",
        )

        print(f"Saved {output_file}")