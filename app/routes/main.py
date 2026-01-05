from fastapi import APIRouter
from routes.review.main import reviewRouter

apiRouter = APIRouter()

apiRouter.include_router(reviewRouter,prefix="/review")