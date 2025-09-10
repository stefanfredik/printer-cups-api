from fastapi import APIRouter, HTTPException
from app.services.print_service import PrintService

router = APIRouter()
print_service = PrintService()


@router.get("/{job_id}")
async def get_job_status(job_id: str):
    """Get the status of a specific print job"""
    try:
        status = print_service.get_job_status(job_id)
        return status
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/")
async def list_jobs():
    """List all print jobs"""
    try:
        return {"jobs": print_service.jobs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
