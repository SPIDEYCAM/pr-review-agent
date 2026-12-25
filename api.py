from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from agent import fetch_diff, run

app = FastAPI(title="PR Code Review Agent")


class Request(BaseModel):
    diff: str | None = None
    pr_url: str | None = None


@app.post("/review")
def review_request(request: Request):
    try:
        diff = fetch_diff(request.pr_url) if request.pr_url else request.diff
    except ValueError as error:
        raise HTTPException(422, str(error))
    except OSError:
        raise HTTPException(502, "could not fetch the pull request")
    if not diff:
        raise HTTPException(422, "send diff or pr_url")
    return run(diff)
