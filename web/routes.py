from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import get_db
import models

router = APIRouter()
templates = Jinja2Templates(directory="web/templates")

@router.get("/")
async def admin_dashboard(request: Request, db: Session = Depends(get_db)):
    user_count = db.query(models.User).count()
    settings = db.query(models.Settings).first()
    bot_active = settings.bot_active if settings else True

    return templates.TemplateResponse("index.html", {
        "request": request,
        "user_count": user_count,
        "bot_active": bot_active
    })
