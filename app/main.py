from fastapi import FastAPI, Response, HTTPException, status
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from pymongo import MongoClient
from dotenv import load_dotenv
from os import getenv
from bson import ObjectId
from app.utils.url import normalize_and_validate_url
from app.utils.code import generate_secure_code

from app.routers.authRouter import router as AuthRouter

load_dotenv()

url_db = MongoClient(getenv("MONGODB_URI"))["app"]["urls"]

app = FastAPI(title="Url Sortner", version="0.0.1")
app.include_router(AuthRouter)


@app.get("/health")
def health():
    return JSONResponse({"status": "ok"})


@app.get("/favicon.ico")
def favicon():
    return None


@app.get("/short")
def make_short_url(url: str):
    try:
        if not url:
            raise HTTPException(
                detail="No Url", status_code=status.HTTP_400_BAD_REQUEST
            )
        url = normalize_and_validate_url(url=url)

        res = url_db.find_one({"url": url})

        if res:
            res["short_url"] = getenv("BACKEND_URL") + "/" + res["short_url"]
            return JSONResponse(res)

        short_url = {
            "_id": str(ObjectId()),
            "url": url,
            "short_url": generate_secure_code(),
        }

        res = url_db.insert_one(short_url)
        # if not res.acknowledged:
        #     raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)

        short_url["short_url"] = getenv("BACKEND_URL") + "/" + short_url["short_url"]

        return JSONResponse(short_url)

    except Exception as err:
        print(err)
        return Response(
            content="Error", status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@app.get("/{short_url}")
def root(short_url: str):
    try:
        if not short_url:
            return HTMLResponse(
                """<h1 style="height:100dvh; width:100dvw; background-color:black; color:white;">Hello<h1/>"""
            )

        print(short_url)
        res = url_db.find_one({"short_url": short_url})
        print(res)
        return RedirectResponse(
            res["url"], status_code=status.HTTP_308_PERMANENT_REDIRECT
        )
    except Exception as err:
        print(err)
        return Response(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
