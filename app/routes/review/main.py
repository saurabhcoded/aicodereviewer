from fastapi import APIRouter
from validations.main import ReviewPrRequest
from services.reviewPrService import AiReview

reviewRouter = APIRouter()

@reviewRouter.post("/pr")
def handleReviewPr(payload:ReviewPrRequest):
    prReviewer = AiReview(payload.repository_url,payload.git_token)
    reviewresponse = prReviewer.reviewPR(payload.prId)
    return reviewresponse