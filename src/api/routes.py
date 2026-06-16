import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from loguru import logger

from src.api.deps import get_current_user
from src.core.security import create_access_token, get_password_hash, verify_password
from src.schemas.auth_schema import TokenData, TokenResponse
from src.schemas.feedback_schema import AnalysisResponse, FeedbackRequest
from src.services.analyser_service import analyse_feedbacks

router = APIRouter()

# Demo user for development — replace with a real DB in production.
_DEMO_USERS: dict[str, str] = {
    "admin": get_password_hash("secret"),
}


@router.post("/auth/token", response_model=TokenResponse)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    hashed = _DEMO_USERS.get(form_data.username)
    if not hashed or not verify_password(form_data.password, hashed):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = create_access_token({"sub": form_data.username})
    return TokenResponse(access_token=token)


@router.post("/analyze", response_model=AnalysisResponse, status_code=status.HTTP_200_OK)
async def analyze_feedback(
    payload: FeedbackRequest,
    current_user: TokenData = Depends(get_current_user),
):
    logger.info(
        f"Analyze request | user={current_user.username} | feedbacks={len(payload.feedbacks)}"
    )
    try:
        analysis = await analyse_feedbacks(payload.feedbacks, payload.context)
    except RuntimeError as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=str(exc))

    return AnalysisResponse(request_id=uuid.uuid4(), data=analysis)
