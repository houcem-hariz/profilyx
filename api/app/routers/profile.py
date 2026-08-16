from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("")
def get_profile() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Get profile will be implemented in W1.",
                "details": {},
            }
        },
    )


@router.patch("")
def patch_profile() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Patch profile will be implemented in W1.",
                "details": {},
            }
        },
    )


@router.post("/reextract")
def reextract() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Profile reextract is scheduled for W3+.",
                "details": {},
            }
        },
    )
