from fastapi import FastAPI
from app.routers.products import router as product_router
from app.routers.students import router as student_router
app=FastAPI()
app.include_router(product_router,prefix="/api/v1",tags=["Products"])
app.include_router(student_router,prefix="/api/v1",tags=["Students"])