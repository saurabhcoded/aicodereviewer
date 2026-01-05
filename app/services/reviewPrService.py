import requests
from .prompts import defaultReviewPrompt
# from openai import OpenAI
# client = OpenAI()

class AiReview:
    repositoryUrl=None
    gitAccessToken=None
    max_token=3000
    review_prompt=defaultReviewPrompt

    def __init__(self,repUrl,gitToken):
        self.repositoryUrl=repUrl
        self.gitAccessToken=gitToken
        pass
    
    def updateMaxTokens(self,tokens):
        self.max_token=tokens
        pass

    def getPRDiff(self,prId):
        try:
            prUrl = f'https://api.github.com/repos/{self.repositoryUrl}/pulls/{prId}'
            print(prUrl)
            reqHeader = {
                "Accept":"application/vnd.github.v3.diff",
                "Authorization": f'Bearer {self.gitAccessToken}'
            }
            response = requests.get(prUrl, headers=reqHeader).text
            return {"success":True, "response": response}
        except Exception as e:
            return {"success":False,"message":"Error in getting PR Diff","error":e.args[0]}
    
    def chunkDiffData(self, diff):
        chunks, current = [], ""
        for line in diff.splitlines():
            if len(current) > self.max_token:
                chunks.append(current)
                current = ""
            current += line + "\n"
        chunks.append(current)
        return chunks
    
    def review_chunk(chunk):
        # return client.responses.create(
        #     model="gpt-4.1",
        #     input=chunk
        # )
        pass
    
    def parse_diff(diff):
        # extract file names + line numbers
        # essential for inline comments
        pass

    def aiReviewer(self,prResponse):
        try:
            chunkedData = self.chunkDiffData(prResponse)
            print("chunked",chunkedData)
        except Exception as e:
            return None

    def reviewPR(self,prId):
        try:
            prRes = self.getPRDiff(prId)
            status = prRes['success']
            result = None
            message = None
            if(status):
                aiReviewRes = self.aiReviewer(prRes['response'])
                result = aiReviewRes
            else:
                message = "PR Diff not found"           
            return {"success":status,"result":result,"message":message}        
        except Exception as e:
            return {"success":False,"message":"Error in AI Reviewer","error":e.args[0]}
    
    def post_comment(self, prId, comment):
        url = f"https://api.github.com/repos/{self.repositoryUrl}/pulls/{prId}/comments"
        headers = {"Authorization": f"Bearer {self.gitAccessToken}"}
        data = {
            "body": comment["comment"],
            "path": comment["file"],
            "line": int(comment["line"]),
            "side": "RIGHT"
        }
        requests.post(url, headers=headers, json=data)