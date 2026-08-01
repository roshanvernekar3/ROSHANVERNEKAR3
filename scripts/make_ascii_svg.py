from ascii import ASCIIConverter
from animation import AnimationEngine
from terminal import Terminal
from pathlib import Path

converter = ASCIIConverter(width=100)
rows = converter.convert("assets/source-prepped.png")

anim = AnimationEngine()

body = anim.build(rows)

font_size = 8
line_height = 10

svg = f"""
<svg
xmlns="http://www.w3.org/2000/svg"
width="760"
height="600"
viewBox="0 0 760 600">

{terminal.header()}

{terminal.prompt()}

<style>

text{{
font-family:Consolas,monospace;
font-size:8px;
fill:#c9d1d9;
white-space:pre;
}}

</style>

{body}

</svg>
"""

Path("output/avi-ascii.svg").write_text(svg, encoding="utf-8")

print("✅ output/avi-ascii.svg created")