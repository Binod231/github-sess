from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Tell FastAPI where to find the pretty HTML files
templates = Jinja2Templates(directory="templates")

# The Root Route (Homepage)
@app.get("/")
def home(request: Request):
    # We render the HTML file and pass data to it
    return templates.TemplateResponse("index.html", {
        "request": request,
        "name": "Future Developer" # Default name
    })

# The Dynamic Route (The cool trick)
@app.get("/hello/{user_name}")
def say_hello(request: Request, user_name: str):
    # We reuse the same pretty template but inject a different name
    return templates.TemplateResponse("index.html", {
        "request": request,
        "name": user_name 
    })