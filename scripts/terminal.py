class Terminal:

    def __init__(self, width=760, height=520):
        self.width = width
        self.height = height

    def header(self):
        return f"""
<rect x="0" y="0" width="{self.width}" height="{self.height}" rx="12" fill="#0d1117"/>

<rect x="0" y="0" width="{self.width}" height="38" rx="12" fill="#161b22"/>

<circle cx="20" cy="19" r="6" fill="#ff5f56"/>
<circle cx="40" cy="19" r="6" fill="#ffbd2e"/>
<circle cx="60" cy="19" r="6" fill="#27c93f"/>

<text
x="90"
y="24"
fill="#8b949e"
font-size="14"
font-family="Consolas">
roshan@github ~
</text>
"""

    def prompt(self):
        return """
<text
x="20"
y="65"
fill="#58a6ff"
font-size="14"
font-family="Consolas">
$ whoami
</text>
"""