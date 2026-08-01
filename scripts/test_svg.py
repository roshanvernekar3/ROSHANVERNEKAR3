from ascii import ASCIIConverter
from svg_writer import SVGWriter

converter = ASCIIConverter(width=100)

rows = converter.convert("assets/source-prepped.png")

writer = SVGWriter()

writer.write(rows, "output/test.svg")