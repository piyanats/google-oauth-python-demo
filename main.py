import os
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from authlib.integrations.starlette_client import OAuth
from starlette.middleware.sessions import SessionMiddleware
from dotenv import load_dotenv

# โหลด environment variables
load_dotenv()

app = FastAPI(title="Google OAuth Login Demo")

# เพิ่ม session middleware สำหรับจัดการ session
app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SECRET_KEY", "your-secret-key-change-this-in-production")
)

# ตั้งค่า templates
templates = Jinja2Templates(directory="templates")

# ตั้งค่า OAuth
oauth = OAuth()
oauth.register(
    name='google',
    client_id=os.getenv("GOOGLE_CLIENT_ID"),
    client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={
        'scope': 'openid email profile'
    }
)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """หน้าแรก - แสดงปุ่ม Login ด้วย Google"""
    user = request.session.get('user')
    if user:
        # ถ้า login แล้วให้ redirect ไปหน้า landing
        return RedirectResponse(url='/landing')
    return templates.TemplateResponse("login.html", {"request": request})


@app.get("/login")
async def login(request: Request):
    """เริ่มต้นกระบวนการ Google OAuth"""
    redirect_uri = request.url_for('auth_callback')
    return await oauth.google.authorize_redirect(request, redirect_uri)


@app.get("/auth/callback")
async def auth_callback(request: Request):
    """Callback หลังจาก Google authenticate สำเร็จ"""
    try:
        token = await oauth.google.authorize_access_token(request)
        user_info = token.get('userinfo')

        if user_info:
            # เก็บข้อมูล user ใน session
            request.session['user'] = {
                'email': user_info.get('email'),
                'name': user_info.get('name'),
                'picture': user_info.get('picture')
            }
            return RedirectResponse(url='/landing')
        else:
            raise HTTPException(status_code=400, detail="Failed to get user info")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/landing", response_class=HTMLResponse)
async def landing(request: Request):
    """หน้า Landing Page แสดงข้อมูล user ที่ login"""
    user = request.session.get('user')
    if not user:
        # ถ้ายัง login ก็ redirect กลับไปหน้า login
        return RedirectResponse(url='/')

    return templates.TemplateResponse("landing.html", {
        "request": request,
        "user": user
    })


@app.get("/logout")
async def logout(request: Request):
    """Logout - ลบข้อมูล user จาก session"""
    request.session.pop('user', None)
    return RedirectResponse(url='/')


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
