from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from app.services.print_service import PrintService
from app.services.file_service import FileService

router = APIRouter()
print_service = PrintService()
file_service = FileService()


@router.get("/status")
async def get_printer_status():
    """Get the current status of the printer"""
    try:
        return {"status": "ready", "message": "Printer is online and ready"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/document")
async def print_document(file: UploadFile = File(...)):
    """Submit a document for printing"""
    try:
        # Save the uploaded file
        file_path = await file_service.save_file(file)

        # Send to printer
        job_id = await print_service.print_file(file_path)

        return {
            "message": "Document queued for printing",
            "job_id": job_id,
            "file_name": file.filename,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
