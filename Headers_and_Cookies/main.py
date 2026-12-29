from fastapi import FastAPI

from Headers import router as Headers_router
from Cookies.reading_Cookies import router as reading_router
from Cookies.setting_Cookies import router as setting_router

app=FastAPI()

app.include_router(Headers_router)
app.include_router(reading_router)
app.include_router(setting_router)