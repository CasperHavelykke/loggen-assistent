from fastapi import APIRouter

router = APIRouter(prefix="/sundhed")


@router.get("", tags=["sundhed"])
async def sundhed():
    return {"status": "ok"}
