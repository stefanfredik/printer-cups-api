from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.api import routes_print, routes_jobs, routes_admin

description = """
Printer API is a service that handles print jobs and printer management.
### Print
* Create and manage print jobs
* Get printer status
### Jobs
* Monitor job status
* Manage print queue
### Admin
* Manage printer settings
* View system logs
"""

app = FastAPI(
    title="Printer API",
    description=description,
    version="0.1",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(routes_print.router, prefix="/print", tags=["Print"])
app.include_router(routes_jobs.router, prefix="/jobs", tags=["Jobs"])
app.include_router(routes_admin.router, prefix="/admin", tags=["Admin"])


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"message": "Internal server error", "detail": str(exc)},
    )


@app.get("/")
def root():
    return {"message": "Printer API Running", "docs": "/docs", "redoc": "/redoc"}
