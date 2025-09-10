from fastapi import APIRouter, HTTPException
import cups
from typing import Dict, Any

router = APIRouter()
conn = cups.Connection()


@router.get("/printers")
async def list_printers() -> Dict[str, list]:
    """List all available printers"""
    try:
        printers = conn.getPrinters()
        printer_list = []
        for name, printer in printers.items():
            printer_info = {
                "name": name,
                "info": printer["printer-info"],
                "location": printer["printer-location"],
                "state": printer["printer-state"],
                "state_message": printer["printer-state-message"],
            }
            printer_list.append(printer_info)
        return {"printers": printer_list}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/default-printer")
async def get_default_printer() -> Dict[str, str]:
    """Get the default printer"""
    try:
        default_printer = conn.getDefault()
        if not default_printer:
            raise HTTPException(status_code=404, detail="No default printer configured")
        return {"default_printer": default_printer}
    except cups.IPPError as e:
        raise HTTPException(status_code=500, detail=f"CUPS error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/printer/{printer_name}")
async def get_printer_info(printer_name: str) -> Dict[str, Any]:
    """Get detailed information about a specific printer"""
    try:
        printers = conn.getPrinters()
        if printer_name not in printers:
            raise HTTPException(
                status_code=404, detail=f"Printer {printer_name} not found"
            )

        printer = printers[printer_name]
        return {
            "name": printer_name,
            "info": printer["printer-info"],
            "location": printer["printer-location"],
            "state": printer["printer-state"],
            "state_message": printer["printer-state-message"],
            "is_shared": printer["printer-is-shared"],
            "make_and_model": printer["printer-make-and-model"],
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
