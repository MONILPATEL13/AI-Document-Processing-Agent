"""Creates fake invoices for testing.  Needs: pip install reportlab"""
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

SAMPLES = [
    ("invoice_001.pdf", "Sunrise Stationers (Sample)", "SS-1001", "05/10/2026",
     [("A4 paper ream", 5, 280), ("Blue pens box", 3, 150)]),
    ("invoice_002.pdf", "Blue Hill Computers (Sample)", "BHC-2045", "18/10/2026",
     [("USB keyboard", 4, 550), ("Wireless mouse", 4, 450), ("HDMI cable", 2, 250)]),
    ("invoice_003.pdf", "Green Leaf Caterers (Sample)", "GLC-0312", "02/11/2026",
     [("Lunch plates", 40, 120), ("Tea service", 40, 20)]),
]

for filename, vendor, number, date, items in SAMPLES:
    page = canvas.Canvas(f"sample_data/{filename}", pagesize=A4)
    page.setFont("Helvetica-Bold", 16)
    page.drawString(50, 790, vendor)
    page.setFont("Helvetica", 11)
    page.drawString(50, 765, "TAX INVOICE - FAKE DATA FOR TESTING")
    page.drawString(50, 735, f"Invoice No: {number}")
    page.drawString(50, 718, f"Invoice Date: {date}")
    page.drawString(50, 701, "Bill To: Demo Customer")
    y = 665
    for x, title in zip((50, 300, 370, 470), ("Description", "Qty", "Rate", "Amount")):
        page.drawString(x, y, title)
    subtotal = 0
    for name, qty, rate in items:
        y -= 20
        subtotal += qty * rate
        for x, value in zip((50, 300, 370, 470), (name, qty, rate, qty * rate)):
            page.drawString(x, y, str(value))
    tax = round(subtotal * 0.18, 2)
    page.drawString(370, y - 35, "Subtotal:")
    page.drawString(470, y - 35, f"{subtotal:.2f}")
    page.drawString(370, y - 52, "GST 18%:")
    page.drawString(470, y - 52, f"{tax:.2f}")
    page.drawString(370, y - 69, "Total:")
    page.drawString(470, y - 69, f"{subtotal + tax:.2f}")
    page.save()
    print("Created", filename)
