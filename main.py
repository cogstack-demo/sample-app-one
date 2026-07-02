"""sample-app-one — a minimal 3rd-party app that reads FHIR through the stack wrapper.

It never talks to HAPI directly (SOW: apps go through the stack). On startup it
registers itself with the wrapper; its root page renders patients fetched via the
wrapper to prove end-to-end connectivity.
"""
import os

import httpx
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

APP_NAME = os.environ.get("APP_NAME", "sample-app-one")
WRAPPER = os.environ.get("WRAPPER_URL", "http://cogstack-wrapper")
HOST = os.environ.get("APP_HOST", "")

app = FastAPI(title=APP_NAME)


@app.on_event("startup")
def register():
    # Best-effort self-registration with the stack (open access, demo).
    httpx.post(f"{WRAPPER}/register", json={"name": APP_NAME, "host": HOST}, timeout=10)


@app.get("/healthz")
def healthz():
    return {"status": "ok", "app": APP_NAME}


@app.get("/", response_class=HTMLResponse)
def root():
    patients = httpx.get(f"{WRAPPER}/patients", timeout=30).json()
    rows = "".join(f"<li>{p['name']} <small>({p['id']})</small></li>" for p in patients) or "<li>no patients yet — POST /seed on the wrapper</li>"
    return f"""<h1>{APP_NAME}</h1>
<p>Read via the stack wrapper at <code>{WRAPPER}</code> — never HAPI directly.</p>
<h2>Patients ({len(patients)})</h2><ul>{rows}</ul>"""
