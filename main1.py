import sys
import re
from pathlib import Path

from PyQt6.QtWidgets import QApplication
from pypdf import PdfReader, PdfWriter

from frontend.design import PDFSorterFrontend


app = QApplication(sys.argv)

window = PDFSorterFrontend()
window.show()

app.exec()

pdf_path = window.pdf_path

if not pdf_path:
    print("No PDF Selected")
    sys.exit()

reader = PdfReader(pdf_path)
writer = PdfWriter()

input_path = Path(pdf_path)

outputfolder = Path("sorted_pdfs")
outputfolder.mkdir(exist_ok=True)

output_path = outputfolder / ("sorted_" + input_path.name)

xxl = []
xl = []
l = []
m = []
s = []

for i, page in enumerate(reader.pages):

    text = page.extract_text() or ""

    match = re.search(
        r"SKU\s*Size\s*Qty\s*Color\s*Order\s*No\.\s*.*?\b(XXL|XL|L|M|S )\b",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        size = match.group(1).upper()

        if size == "XXL":
            xxl.append(i)

        elif size == "XL":
            xl.append(i)

        elif size == "L":
            l.append(i)

        elif size == "M":
            m.append(i)

        else:
            s.append(i)

for page_num in s:
    writer.add_page(reader.pages[page_num])

for page_num in m:
    writer.add_page(reader.pages[page_num])

for page_num in l:
    writer.add_page(reader.pages[page_num])

for page_num in xl:
    writer.add_page(reader.pages[page_num])

for page_num in xxl:
    writer.add_page(reader.pages[page_num])

with open(output_path, "wb") as f:
    writer.write(f)

print(f"Sorted PDF Saved: {output_path}")

print("S Pages :", s)
print("M Pages :", m)
print("L Pages :", l)
print("XL Pages:", xl)
print("XXL Pages:", xxl)