from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.routers.raw_materials import router as raw_materials_router
from app.common.response import error_response
from app.routers.roles import router as roles_router
from app.routers.auth import router as auth_router
from app.routers.departments import router as departments_router
from app.routers.designations import router as designations_router
from app.routers.employees import router as employees_router
from app.routers.products import router as products_router
from app.routers.suppliers import router as supplier_router

app = FastAPI(
    title="Glue Management System",
    version="1.0.0",
    description="Backend API for Glue Management System",)

app.include_router(auth_router)
app.include_router(employees_router)
app.include_router(departments_router)
app.include_router(designations_router)
app.include_router(roles_router)
app.include_router(raw_materials_router)
app.include_router(products_router)
app.include_router(supplier_router)

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    message = exc.detail if isinstance(exc.detail, str) else str(exc.detail)
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(message=message, status_code=exc.status_code),
        headers=exc.headers,)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content=error_response(
            message="Validation error",
            status_code=422,
            data=exc.errors(),
        ),
    )

@app.get("/")
def home():
    return {"success": True, "message": "Welcome to Glue Management System"}