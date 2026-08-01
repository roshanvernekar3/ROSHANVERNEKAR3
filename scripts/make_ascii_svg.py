from PIL import Image

INPUT = "assets/source-prepped.png"
OUTPUT = "avi-ascii.svg"

RAMP = " .`:-=+*#%@"

WIDTH = 100

img = Image.open(INPUT).convert("L")

aspect = img.height / img.width
height = int(WIDTH * aspect * 0.55)

img = img.resize((WIDTH, height))

pixels = list(img.getdata())

rows = []

for y in range(height):
    line = ""
    for x in range(WIDTH):
        pixel = pixels[y * WIDTH + x]
        index = pixel * (len(RAMP) - 1) // 255
        line += RAMP[index]
    rows.append(line)

font_size = 8
line_height = 9

svg_height = (height + 2) * line_height
svg_width = WIDTH * 5

svg = []

svg.append(f'''<svg xmlns="http://www.w3.org/2000/svg"
width="{svg_width}"
height="{svg_height}"
viewBox="0 0 {svg_width} {svg_height}"
style="background:#0d1117">''')

svg.append(f'''
<style>
text {{
font-family: Consolas, monospace;
font-size:{font_size}px;
fill:#58a6ff;
white-space:pre;
}}
</style>
''')

for i, row in enumerate(rows):

    delay = i * 0.05

    svg.append(f'''
<text
x="10"
y="{20+i*line_height}"
opacity="0">

<animate
attributeName="opacity"
from="0"
to="1"
begin="{delay}s"
dur="0.1s"
fill="freeze"/>

{row}
</text>
''')

svg.append("</svg>")

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write("\n".join(svg))

print("Saved", OUTPUT)