from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime
from chart_generator import generate_chart

def format_currency(value):
    return f"₹ {value:,.2f}"

def generate_pdf(
    farmer, crop, season, acres,
    exp_cat, exp_amt, exp_date,
    inc_cat, inc_amt, inc_date
):
    exp_categories = exp_cat.split(",")
    exp_amounts = list(map(float, exp_amt.split(",")))
    exp_dates = exp_date.split(",")

    inc_categories = inc_cat.split(",")
    inc_amounts = list(map(float, inc_amt.split(",")))
    inc_dates = inc_date.split(",")

    total_expense = sum(exp_amounts)
    total_income = sum(inc_amounts)
    profit = total_income - total_expense
    cost_per_acre = total_expense / acres

    generate_chart(total_income, total_expense)

    file_name = "farm_report.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4
    y = height - 50

    # 🔹 HEADER
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(width / 2, y, "Farm Finance Report")

    c.setFont("Helvetica", 11)
    c.drawCentredString(
        width / 2, y - 25,
        f"{crop} | {acres} Acres | {season} | {datetime.now().year}"
    )
    c.line(40, y - 40, width - 40, y - 40)

    # 🔹 Farmer Information
    y -= 80
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "Farmer Information")

    c.setFont("Helvetica", 11)
    y -= 20
    c.drawString(40, y, f"Farmer Name: {farmer}")
    y -= 20
    c.drawString(
        40, y,
        f"Report Generated On: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )

    # 🔹 Financial Summary
    y -= 40
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "Financial Summary")

    c.rect(35, y - 105, width - 70, 90)

    c.setFont("Helvetica", 11)
    c.drawString(50, y - 30, f"Total Income: {format_currency(total_income)}")
    c.drawString(50, y - 50, f"Total Expense: {format_currency(total_expense)}")
    c.drawString(50, y - 70, f"Profit / Loss: {format_currency(profit)}")
    c.drawString(50, y - 90, f"Cost per Acre: {format_currency(cost_per_acre)}")

    # 🔹 Expense Table
    y -= 140
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "Expense Breakdown")

    y -= 20
    c.setFont("Helvetica-Bold", 10)
    c.drawString(40, y, "Category")
    c.drawString(220, y, "Amount")
    c.drawString(340, y, "Date")

    c.setFont("Helvetica", 10)
    for i in range(len(exp_categories)):
        y -= 15
        c.drawString(40, y, exp_categories[i])
        c.drawString(220, y, format_currency(exp_amounts[i]))
        c.drawString(340, y, exp_dates[i])

    # 🔹 Income Table
    y -= 30
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "Income Breakdown")

    y -= 20
    c.setFont("Helvetica-Bold", 10)
    c.drawString(40, y, "Category")
    c.drawString(220, y, "Amount")
    c.drawString(340, y, "Date")

    c.setFont("Helvetica", 10)
    for i in range(len(inc_categories)):
        y -= 15
        c.drawString(40, y, inc_categories[i])
        c.drawString(220, y, format_currency(inc_amounts[i]))
        c.drawString(340, y, inc_dates[i])

    # 🔹 Ledger
    y -= 30
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "Ledger")

    y -= 20
    c.setFont("Helvetica-Bold", 10)
    c.drawString(40, y, "Date")
    c.drawString(150, y, "Particular")
    c.drawString(300, y, "Type")
    c.drawString(380, y, "Amount")

    c.setFont("Helvetica", 10)
    for i in range(len(exp_categories)):
        y -= 15
        c.drawString(40, y, exp_dates[i])
        c.drawString(150, y, exp_categories[i])
        c.drawString(300, y, "Expense")
        c.drawString(380, y, format_currency(exp_amounts[i]))

    for i in range(len(inc_categories)):
        y -= 15
        c.drawString(40, y, inc_dates[i])
        c.drawString(150, y, inc_categories[i])
        c.drawString(300, y, "Income")
        c.drawString(380, y, format_currency(inc_amounts[i]))

    # 🔹 Chart
    if y < 200:
        c.showPage()
        y = height - 100

    c.drawImage("static/chart.png", 80, y - 260, width=400, height=220)

    # 🔹 Footer
    c.setFont("Helvetica-Oblique", 10)
    c.drawCentredString(
        width / 2, 40,
        "Proudly maintained accounting with GramIQ"
    )

    c.save()
    return file_name


