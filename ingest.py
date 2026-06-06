from pypdf import PdfReader

reader = PdfReader("data/experiment.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

with open("data/experiment.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("PDF extracted successfully")