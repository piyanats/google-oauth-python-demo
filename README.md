# Google OAuth Login Demo with FastAPI

โปรเจคสาธิตการทำ Login ด้วย Google OAuth 2.0 โดยใช้ FastAPI Framework สำหรับ Python 3.12

## ฟีเจอร์

- ✅ Login ด้วย Google Account
- ✅ แสดงข้อมูลผู้ใช้ (Email, Name, Profile Picture)
- ✅ Session Management
- ✅ หน้า Landing Page สวยงาม
- ✅ Responsive Design

## โครงสร้างโปรเจค

```
google-oauth-python-demo/
├── main.py                 # FastAPI application หลัก
├── requirements.txt        # Python dependencies
├── .env.example           # ตัวอย่างไฟล์ environment variables
├── templates/             # HTML templates
│   ├── login.html        # หน้า login
│   └── landing.html      # หน้า landing page
└── README.md             # คู่มือนี้
```

## ขั้นตอนการติดตั้ง

### 1. Clone โปรเจค

```bash
git clone <repository-url>
cd google-oauth-python-demo
```

### 2. สร้าง Virtual Environment

```bash
python3.12 -m venv venv
source venv/bin/activate  # สำหรับ Linux/Mac
# หรือ
venv\Scripts\activate     # สำหรับ Windows
```

### 3. ติดตั้ง Dependencies

```bash
pip install -r requirements.txt
```

### 4. สร้าง Google OAuth Credentials

1. ไปที่ [Google Cloud Console](https://console.cloud.google.com/)
2. สร้างโปรเจคใหม่หรือเลือกโปรเจคที่มีอยู่
3. ไปที่ **APIs & Services** > **Credentials**
4. คลิก **Create Credentials** > **OAuth client ID**
5. เลือก **Application type**: Web application
6. ตั้งชื่อ (เช่น "FastAPI OAuth Demo")
7. เพิ่ม **Authorized redirect URIs**:
   ```
   http://localhost:8000/auth/callback
   ```
8. คลิก **Create** และบันทึก **Client ID** และ **Client Secret**

### 5. ตั้งค่า Environment Variables

คัดลอกไฟล์ `.env.example` เป็น `.env`:

```bash
cp .env.example .env
```

แก้ไขไฟล์ `.env` และใส่ค่า:

```env
GOOGLE_CLIENT_ID=your-client-id-here.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret-here
SECRET_KEY=your-random-secret-key-here
```

**สำคัญ:** สร้าง SECRET_KEY แบบสุ่มสำหรับความปลอดภัย:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 6. รันแอปพลิเคชัน

```bash
python main.py
```

หรือใช้ uvicorn โดยตรง:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 7. เปิดเบราว์เซอร์

เปิดเบราว์เซอร์และไปที่:

```
http://localhost:8000
```

## การใช้งาน

1. **หน้า Login** - คลิกปุ่ม "Login with Google"
2. **Google Authentication** - เลือก Google Account ที่ต้องการ login
3. **Landing Page** - หลัง login สำเร็จจะแสดงหน้า landing พร้อมข้อมูล:
   - ชื่อผู้ใช้
   - อีเมล
   - รูปโปรไฟล์
4. **Logout** - คลิกปุ่ม "Logout" เพื่อออกจากระบบ

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | หน้าแรก/หน้า login |
| `/login` | GET | เริ่มต้น Google OAuth flow |
| `/auth/callback` | GET | Callback หลัง Google authentication |
| `/landing` | GET | หน้า landing page (ต้อง login) |
| `/logout` | GET | ออกจากระบบ |

## เทคโนโลยีที่ใช้

- **FastAPI** - Web framework
- **Authlib** - OAuth library
- **Starlette** - ASGI framework และ session middleware
- **Jinja2** - Template engine
- **Uvicorn** - ASGI server
- **Python-dotenv** - Environment variables management

## ความปลอดภัย

- ✅ ใช้ Google OAuth 2.0 standard
- ✅ Session middleware พร้อม secret key
- ✅ HTTPS redirect URIs (แนะนำสำหรับ production)
- ✅ Environment variables สำหรับข้อมูลที่ sensitive

## การ Deploy

### สำหรับ Production:

1. ตั้งค่า HTTPS
2. เปลี่ยน SECRET_KEY เป็นค่าที่ปลอดภัย
3. เพิ่ม production domain ใน Google Cloud Console Authorized redirect URIs
4. ตั้งค่า environment variables บน hosting platform
5. ใช้ production-grade ASGI server (เช่น Gunicorn + Uvicorn workers)

### ตัวอย่าง Production Command:

```bash
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## Troubleshooting

### Error: "redirect_uri_mismatch"
- ตรวจสอบว่า redirect URI ใน Google Cloud Console ตรงกับ URL ที่ใช้งาน
- ต้องตรงทั้ง protocol (http/https), domain, port, และ path

### Error: "invalid_client"
- ตรวจสอบ GOOGLE_CLIENT_ID และ GOOGLE_CLIENT_SECRET ใน .env
- ตรวจสอบว่าคัดลอกค่ามาถูกต้องจาก Google Cloud Console

### Session ไม่ทำงาน
- ตรวจสอบว่ามี SECRET_KEY ในไฟล์ .env
- ตรวจสอบว่าเบราว์เซอร์อนุญาต cookies

## License

MIT License - ใช้งานได้อย่างอิสระ

## ผู้พัฒนา

สร้างด้วย FastAPI และ Google OAuth 2.0

---

Happy Coding! 🚀
