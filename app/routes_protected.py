from fastapi import APIRouter, Depends

from app.auth_guard import get_current_user

router = APIRouter()


@router.get("/public/info")
def public_info():
    return {"message": "Welcome stranger! This info is public."}


@router.get("/protected/profile")
def protected_profile(current_user=Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "created_at": current_user.created_at,
    }


@router.get("/protected/dashboard")
def protected_dashboard(current_user=Depends(get_current_user)):
    """
    Stage 4 checkpoint: a second protected route reusing the SAME guard,
    with zero new auth code written.
    """
    return {
        "message": f"Welcome back, {current_user.email}!",
        "widgets": ["attendance", "activity"],
    }
