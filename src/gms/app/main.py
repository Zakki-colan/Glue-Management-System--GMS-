from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from gms.app.common.response import error_response
from gms.app.routers import roles
from gms.app.routers.auth import router as auth_router
from gms.app.routers.departments import router as departments_router
from gms.app.routers.designations import router as designations_router
from gms.app.routers.employees import router as employees_router

app = FastAPI(
    title="Glue Management System",
    version="1.0.0",
    description="Backend API for Glue Management System",
)

app.include_router(auth_router)
app.include_router(employees_router)
app.include_router(departments_router)
app.include_router(designations_router)
app.include_router(roles.router)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    message = exc.detail if isinstance(exc.detail, str) else str(exc.detail)
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(message=message, status_code=exc.status_code),
        headers=exc.headers,
    )


@app.get("/")
def home():
    return {"success": True, "message": "Welcome to Glue Management System"}
