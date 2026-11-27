from fastapi import APIRouter, Request, Response
from fastapi.responses import JSONResponse
from fastapi_sso import GoogleSSO
from jwt import encode, decode
from os import getenv
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(prefix="/auth", tags=["OAuth"])

google_sso = GoogleSSO(
    client_id=getenv("CLIENT_ID"),
    client_secret=getenv("CLIENT_SECRET"),
    redirect_uri=getenv("BACKEND_URL") + "/auth/callback/google",
    allow_insecure_http=True if getenv("ENVI") == "DEV" else False,
)


@router.get("/google")
async def gen_google_auth():
    return await google_sso.get_login_redirect()


@router.get("/callback/google")
async def google_callback(req: Request):
    async with google_sso:
        user = await google_sso.verify_and_process(req)
    return JSONResponse(
        {"name": user.display_name, "dp": user.picture, "email": user.email}
    )
