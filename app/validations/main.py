from pydantic import BaseModel

class ReviewPrRequest(BaseModel):
    repository_url: str
    git_token: str
    prId: int