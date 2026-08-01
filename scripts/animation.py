from xml.sax.saxutils import escape


class AnimationEngine:
    def __init__(
        self,
        line_height=10,
        left=10,
        top=20,
        row_delay=0.06,
        reveal_duration=0.35,
    ):
        self.line_height = line_height
        self.left = left
        self.top = top
        self.row_delay = row_delay
        self.reveal_duration = reveal_duration

    def build(self, ascii_rows):
        output = []

        for row_index, row in enumerate(ascii_rows):

            delay = row_index * self.row_delay
            y = self.top + row_index * self.line_height

            text = escape(row)

            output.append(f"""
<g>

<clipPath id="clip{row_index}">
<rect x="{self.left}"
      y="{y-self.line_height+2}"
      width="0"
      height="{self.line_height+2}">

<animate
attributeName="width"
from="0"
to="1200"
begin="{delay}s"
dur="{self.reveal_duration}s"
fill="freeze"/>

</rect>
</clipPath>

<text
x="{self.left}"
y="{y}"
clip-path="url(#clip{row_index})">
{text}
</text>

</g>
""")

        return "\n".join(output)