from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
def register() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Auth register will be implemented in W1.",
                "details": {},
            }
        },
    )


@router.post("/login")
def login() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Auth login will be implemented in W1.",
                "details": {},
            }
        },
    )


@router.post("/logout")
def logout() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Auth logout will be implemented in W1.",
                "details": {},
            }
        },
    )


@router.get("/me")
def me() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Auth me will be implemented in W1.",
                "details": {},
            }
        },
    )
