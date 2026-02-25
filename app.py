from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from starlette.requests import Request

from github_runner import fetch_github_data
from feature_engineering import extract_features
from risk_model import predict_risk
from graph_engine import generate_graph

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


# -----------------------------
# Helper: Generate Explanation
# -----------------------------
def generate_explanation(features, risk_level):
    reasons = []

    if features["email_exposed"]:
        reasons.append("Public email exposure detected")

    if features["location_exposed"]:
        reasons.append("Location information publicly visible")

    if features["employer_exposed"]:
        reasons.append("Employer/company publicly disclosed")

    if features["bio_sensitivity_score"] > 0:
        reasons.append("Sensitive keywords found in bio")

    if features["username_reuse_score"] > 0.6:
        reasons.append("High username reuse across platforms")

    if not reasons:
        return "Minimal digital exposure detected. Maintain current digital hygiene."

    return f"Risk classified as {risk_level} due to: " + ", ".join(reasons)


# -----------------------------
# Helper: Generate Suggestions
# -----------------------------
def generate_recommendations(features):
    suggestions = []

    if features["email_exposed"]:
        suggestions.append("Remove public email from profile.")

    if features["location_exposed"]:
        suggestions.append("Avoid displaying precise location.")

    if features["employer_exposed"]:
        suggestions.append("Limit employer disclosure to reduce targeting risk.")

    if features["bio_sensitivity_score"] > 0:
        suggestions.append("Remove sensitive contact keywords from bio.")

    if features["username_reuse_score"] > 0.6:
        suggestions.append("Use different usernames across platforms.")

    if not suggestions:
        suggestions.append("Maintain current digital hygiene practices.")

    return suggestions


# -----------------------------
# Routes
# -----------------------------
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/analyze", response_class=HTMLResponse)
def analyze(request: Request, username: str = Form(...)):
    github_data = fetch_github_data(username)

    if not github_data:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": "User not found"
        })

    # Extract AI features
    features = extract_features(github_data, platforms_found=3)

    # Predict risk
    risk_score, risk_level = predict_risk(features)

    # Generate explanation & recommendations
    explanation = generate_explanation(features, risk_level)
    recommendations = generate_recommendations(features)

    # Generate identity graph
    generate_graph(username)

    return templates.TemplateResponse("index.html", {
        "request": request,
        "github": github_data,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "explanation": explanation,
        "recommendations": recommendations
    })