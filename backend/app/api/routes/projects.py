"""TODO(block 2): wire to DB. For now returns in-memory stubs."""
from fastapi import APIRouter

router = APIRouter(prefix="/projects", tags=["projects"])

_FAKE: list[dict] = []


@router.get("")
def list_projects() -> list[dict]:
    return _FAKE


@router.post("")
def create_project(name: str) -> dict:
    proj = {"id": str(len(_FAKE) + 1), "name": name}
    _FAKE.append(proj)
    return proj
