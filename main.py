from fastapi import FastAPI, Form
from fastapi.responses import FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from pdf_generator import generate_pdf

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def show_form(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})

@app.post("/generate-pdf")
def generate(
    farmer_name: str = Form(...),
    crop_name: str = Form(...),
    season: str = Form(...),
    acres: float = Form(...),

    expense_category: str = Form(...),
    expense_amount: str = Form(...),
    expense_date: str = Form(...),

    income_category: str = Form(...),
    income_amount: str = Form(...),
    income_date: str = Form(...)
):
    pdf_path = generate_pdf(
        farmer_name, crop_name, season, acres,
        expense_category, expense_amount, expense_date,
        income_category, income_amount, income_date
    )

    return FileResponse(pdf_path, filename="farm_report.pdf")
