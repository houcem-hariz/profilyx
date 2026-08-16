from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/offers", tags=["offers"])


@router.get("")
def list_offers() -> JSONResponse:
    # W1: fixture-shaped stub kept as 501 until auth exists; contract samples live in docs.
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": "Offers list will return fixtures after auth in W1.",
                "details": {},
            }
        },
    )


@router.get("/{offer_id}")
def get_offer(offer_id: str) -> JSONResponse:
    return JSONResponse(
        status_code=501,
        content={
            "error": {
                "code": "not_implemented",
                "message": f"Offer detail ({offer_id}) will return fixtures after auth in W1.",
                "details": {},
            }
        },
    )
