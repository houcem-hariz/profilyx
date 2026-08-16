from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/cvs", tags=["cvs"])


@router.post("")
def upload_cv() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "CV upload will be implemented in W1.",
                "details": {},
            }
        },
    )


@router.get("")
def list_cvs() -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "CV list will be implemented in W1.",
                "details": {},
            }
        },
    )


@router.get("/{cv_id}")
def get_cv(cv_id: str) -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": f"CV get ({cv_id}) will be implemented in W1.",
                "details": {},
            }
        },
    )


@router.delete("/{cv_id}")
def delete_cv(cv_id: str) -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": f"CV delete ({cv_id}) will be implemented in W1.",
                "details": {},
            }
        },
    )
