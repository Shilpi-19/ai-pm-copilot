from fastapi import APIRouter, HTTPException
from app.schemas.models import RunRequest, RunResponse
from app.services.run_service import run_copilot

router = APIRouter(prefix="/runs", tags=["runs"])


@router.post("", response_model=RunResponse)
def create_run(req: RunRequest) -> RunResponse:
    try:
        result = run_copilot(req.idea, req.project_id)
    except Exception as exc:  # noqa: BLE001 - surface real error during dev
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    return RunResponse(**result)
