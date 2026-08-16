from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/sessions")
def create_session() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Chat is reserved for W5.",
                "details": {},
            }
        },
    )


@router.post("/sessions/{session_id}/messages")
def post_message(session_id: str) -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": f"Chat messages ({session_id}) reserved for W5.",
                "details": {},
            }
        },
    )


@router.post("/sessions/{session_id}/resume")
def resume(session_id: str) -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": f"Chat resume ({session_id}) reserved for W5.",
                "details": {},
            }
        },
    )
