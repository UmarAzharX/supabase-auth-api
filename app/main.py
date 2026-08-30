from fastapi import FastAPI

from app.routes_auth import router as auth_router
from app.routes_protected import router as protected_router
from app.supabase_client import supabase  # noqa: F401  (fails fast if env is bad)

app = FastAPI(
    title="FlyRank A4 — Auth: Login & Protect",
    description=(
        "Secure API using Supabase Auth. Sign up, log in, log out, and "
        "guard protected routes with a verified JWT."
    ),
    version="1.0.0",
)

app.include_router(auth_router)
app.include_router(protected_router)


@app.on_event("startup")
def on_startup():
    print("Server running and connected to Supabase")


@app.get("/")
def root():
    return {"status": "ok", "docs": "/docs"}
