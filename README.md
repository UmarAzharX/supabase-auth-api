# FlyRank A4 — Auth: Login & Protect

A secure FastAPI backend using **Supabase Auth** as the identity provider. Handles
sign up, log in, log out, and guards protected routes by verifying a bearer JWT
on every request via a reusable dependency (FastAPI's version of middleware).

## Setup

1. Create a free project at [supabase.com](https://supabase.com).
2. In **Project Settings → API**, copy your **Project URL** and **anon** key
   (never the `service_role` key).
3. In **Authentication → Sign In / Providers → Email**, turn off "Confirm email"
   for local testing.
4. Copy `.env.example` to `.env` and fill in your values:
   ```
   SUPABASE_URL=your_project_url
   SUPABASE_KEY=your_anon_key
   PORT=8000
   ```
5. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Run

```
uvicorn app.main:app --reload --port 8000
```

Swagger UI (with the Authorize padlock): http://localhost:8000/docs

## API reference

| Route | Method | Auth required | Purpose |
|---|---|---|---|
| `/auth/signup` | POST | No | Create a new user account (201) |
| `/auth/login` | POST | No | Authenticate, returns access + refresh token (200) |
| `/auth/logout` | POST | Yes (Bearer) | End the session (204) |
| `/protected/profile` | GET | Yes (Bearer) | Read the current user's profile |
| `/protected/dashboard` | GET | Yes (Bearer) | Second route reusing the same guard |
| `/public/info` | GET | No | Open, unauthenticated data |

Status codes: `201` signup · `200` login/read · `204` logout · `400` missing
input · `401` missing, malformed, invalid, or expired token — each error
returned as `{"detail": {"error": "..."}}` (FastAPI's standard exception
wrapper around the required `error` message).

## How the guard works

`app/auth_guard.py` defines one `get_current_user` dependency, built on
FastAPI's `HTTPBearer` security scheme. It:
1. Rejects requests with no/malformed `Authorization` header → 401.
2. Calls `supabase.auth.get_user(token)`, a real network round-trip to
   Supabase, so a tampered token is always rejected → 401.
3. On success, injects the verified Supabase user into the route.

Every protected route (`/protected/profile`, `/protected/dashboard`,
`/auth/logout`) reuses this single dependency — no auth logic is duplicated.

## A note on logout & stateless JWTs

`POST /auth/logout` calls Supabase's `sign_out()`, but because access tokens
are stateless JWTs, a token issued before logout remains cryptographically
valid until it naturally expires (default: 1 hour) — the server has no
central place to "revoke" it early. This is exactly why refresh tokens (and
short-lived access tokens) exist: short-lived tokens cap the damage window
instead of relying on instant revocation.

## Swagger screenshot

![Swagger screenshot](swagger-screenshot.png)

## Checkpoints verified

- `GET /public/info` → 200
- `GET /protected/profile` (no token) → 401 `{"error": "Access token required"}`
- `POST /auth/signup` (missing password) → 400
- `GET /protected/profile` (tampered/invalid token) → 401 `{"error": "Invalid or expired token"}`
- `/docs` renders with `HTTPBearer` security scheme registered
