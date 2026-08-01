from ascii import ASCIIConverter

converter = ASCIIConverter(width=100)

rows = converter.convert("assets/source-prepped.png")

print("\n".join(rows))