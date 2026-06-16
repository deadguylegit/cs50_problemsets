from fpdf import FPDF

name = input("Enter your name: ")

pdf = FPDF()
pdf.add_page()

pdf.set_font("Helvetica", style="B", size=40)
pdf.cell(0, 10, "CS50 Shirtificate", align="C")
pdf.ln(40)

pdf.image("shirtificate.png", 5, 60, 200, 0)

pdf.set_text_color(255, 255, 255)
pdf.set_font("Helvetica", size=32)
pdf.cell(0, 150, f"{name} took CS50", align="C")

pdf.output("test.pdf")