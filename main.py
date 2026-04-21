from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from pathlib import Path

app = FastAPI(title="คลินิกทันตกรรม ดร. อารยา", version="1.0.0")

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Models ────────────────────────────────────────────────────────────────────

class ContactForm(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    service: Optional[str] = None
    message: str

class AppointmentRequest(BaseModel):
    name: str
    email: str
    phone: str
    service: str
    preferred_date: str
    preferred_time: str
    notes: Optional[str] = None

# ── Static data ───────────────────────────────────────────────────────────────

CLINIC_INFO = {
    "name": "คลินิกทันตกรรม ดร. อารยา",
    "name_en": "Dr. Araya Smile Clinic",
    "tagline": "รอยยิ้มที่สมบูรณ์แบบของคุณ เริ่มต้นที่นี่",
    "address": "145/3 ซอยสุขุมวิท 11 แขวงคลองเตยเหนือ เขตวัฒนา กรุงเทพมหานคร 10110",
    "phone": "+66 2 123 4567",
    "mobile": "+66 89 123 4567",
    "email": "smile@draraya.th",
    "line_id": "@draraya.smile",
    "hours": {
        "monday_friday": "08:00 – 20:00 น.",
        "saturday":      "09:00 – 18:00 น.",
        "sunday":        "10:00 – 16:00 น.",
    },
    "doctor": {
        "name": "ดร. อารยา วิสุทธิภัทร์",
        "title": "ท.บ., วท.ม. รากฟันเทียม",
        "bio": (
            "ดร. อารยา สำเร็จการศึกษาเกียรตินิยมจากคณะทันตแพทยศาสตร์ มหาวิทยาลัยมหิดล "
            "และสำเร็จการศึกษาวิทยาศาสตรมหาบัณฑิต สาขาการปลูกถ่ายรากฟันเทียม จากจุฬาลงกรณ์มหาวิทยาลัย "
            "ด้วยประสบการณ์กว่า 12 ปี เธอเชี่ยวชาญด้านทันตกรรมเพื่อความงามและการปลูกถ่ายรากฟันเทียม "
            "โดยผสมผสานความอบอุ่นแบบไทยเข้ากับมาตรฐานการรักษาระดับนานาชาติ "
            "เธอให้การดูแลผู้ป่วยจากกว่า 40 ประเทศ และสื่อสารได้อย่างคล่องแคล่วทั้งภาษาไทย อังกฤษ และญี่ปุ่น"
        ),
        "education": [
            "ท.บ. — คณะทันตแพทยศาสตร์ มหาวิทยาลัยมหิดล",
            "วท.ม. รากฟันเทียม — จุฬาลงกรณ์มหาวิทยาลัย",
            "ทุน ITI — International Team for Implantology",
            "ผู้ให้บริการ Invisalign ที่ได้รับการรับรอง",
        ],
        "memberships": [
            "ทันตแพทยสมาคมแห่งประเทศไทย",
            "International Team for Implantology (ITI)",
            "สถาบันทันตกรรมเพื่อความงามไทย",
        ],
    },
    "languages": ["ภาษาไทย", "ภาษาอังกฤษ", "ภาษาญี่ปุ่น"],
    "payment": ["เงินสด (บาท / USD / EUR)", "วีซ่า / มาสเตอร์การ์ด", "พร้อมเพย์", "ผ่อนชำระได้"],
}

SERVICES = [
    {
        "id": 1,
        "slug": "checkup-cleaning",
        "name": "ตรวจฟันและขูดหินปูน",
        "name_en": "Checkup & Cleaning",
        "description": "การตรวจสุขภาพช่องปากอย่างละเอียดพร้อมภาพเอกซเรย์ดิจิทัล และการขูดหินปูนพร้อมขัดฟัน เพื่อป้องกันโรคเหงือกและฟันผุก่อนที่จะลุกลาม",
        "icon": "tooth",
        "duration": "60 นาที",
        "category": "preventive",
        "highlights": ["รวมภาพเอกซเรย์ดิจิทัล", "กล้องถ่ายภาพในช่องปาก", "คำแนะนำการดูแลสุขอนามัยช่องปาก"],
    },
    {
        "id": 2,
        "slug": "teeth-whitening",
        "name": "ฟอกสีฟัน",
        "name_en": "Teeth Whitening",
        "description": "เซสชันฟอกสีฟัน Zoom! ในคลินิก ทำให้ฟันขาวสว่างขึ้นสูงสุด 8 เฉด ภายในนัดเดียว พร้อมชุดดูแลต่อเนื่องที่บ้าน",
        "icon": "sparkles",
        "duration": "90 นาที",
        "category": "cosmetic",
        "highlights": ["ขาวสว่างขึ้นสูงสุด 8 เฉด", "เทคโนโลยี Zoom!", "รวมชุดดูแลที่บ้าน"],
    },
    {
        "id": 3,
        "slug": "dental-implants",
        "name": "รากฟันเทียม",
        "name_en": "Dental Implants",
        "description": "การทดแทนฟันถาวรด้วยรากฟันเทียมไทเทเนียมพร้อมครอบฟันเซอร์โคเนียที่สั่งทำพิเศษ ใกล้เคียงกับฟันธรรมชาติมากที่สุด",
        "icon": "implant",
        "duration": "2–3 ครั้ง",
        "category": "restorative",
        "highlights": ["รากฟันเทียม Straumann® สวิสแท้", "ผ่าตัดนำทางด้วย 3D", "รับประกันโครงสร้างตลอดชีพ"],
    },
    {
        "id": 4,
        "slug": "veneers",
        "name": "วีเนียร์เซรามิก",
        "name_en": "Porcelain Veneers",
        "description": "เปลือกเซรามิกบางพิเศษที่ยึดกับด้านหน้าฟัน เพื่อแก้ไขรูปทรง สี และการจัดเรียงฟันเล็กน้อย ให้รอยยิ้มที่สมบูรณ์แบบ",
        "icon": "veneers",
        "duration": "2 ครั้ง",
        "category": "cosmetic",
        "highlights": ["กรอเคลือบฟันน้อยที่สุด", "จับคู่เฉดสีแบบกำหนดเอง", "อายุการใช้งานมากกว่า 10 ปี"],
    },
    {
        "id": 5,
        "slug": "orthodontics",
        "name": "จัดฟัน / อินวิซาไลน์",
        "name_en": "Orthodontics & Invisalign",
        "description": "จัดฟันอย่างเป็นธรรมชาติด้วยเครื่องมือ Invisalign แบบใส หรือเหล็กดัดฟัน/เซรามิก — เหมาะสำหรับวัยรุ่นและผู้ใหญ่",
        "icon": "braces",
        "duration": "12–24 เดือน",
        "category": "orthodontic",
        "highlights": ["ผู้ให้บริการ Invisalign ที่ได้รับการรับรอง", "จำลองผลการรักษาด้วย 3D", "รวมรีเทนเนอร์ฟรี"],
    },
    {
        "id": 6,
        "slug": "root-canal",
        "name": "รักษารากฟัน",
        "name_en": "Root Canal Treatment",
        "description": "การรักษารากฟันแบบไม่เจ็บปวด ด้วยไฟล์หมุนและเครื่องวัดความยาวราก เพื่อรักษาฟันที่มีการติดเชื้อ มักเสร็จสิ้นใน 1–2 ครั้ง",
        "icon": "root",
        "duration": "60–90 นาที",
        "category": "restorative",
        "highlights": ["เครื่องมือหมุนทันสมัย", "เครื่องวัดความยาวรากดิจิทัล", "บางกรณีเสร็จในครั้งเดียว"],
    },
    {
        "id": 7,
        "slug": "crowns-bridges",
        "name": "ครอบฟันและสะพานฟัน",
        "name_en": "Crowns & Bridges",
        "description": "ครอบฟันเซรามิกเต็มครอบหรือสะพานฟันหลายหน่วย ผลิตจากเซอร์โคเนียความแข็งสูง เพื่อความแข็งแรงและความสวยงามเป็นธรรมชาติ",
        "icon": "crown",
        "duration": "2 ครั้ง",
        "category": "restorative",
        "highlights": ["ตัวเลือก CAD/CAM วันเดียว", "เซอร์โคเนียปลอดโลหะ", "จับคู่เฉดสีกับฟันธรรมชาติ"],
    },
    {
        "id": 8,
        "slug": "pediatric",
        "name": "ทันตกรรมเด็ก",
        "name_en": "Children's Dentistry",
        "description": "การดูแลทันตกรรมที่อ่อนโยนและเป็นมิตรกับเด็ก มุ่งเน้นการป้องกันและสร้างความสัมพันธ์ที่ดีกับทันตแพทย์ตั้งแต่วัยเยาว์",
        "icon": "child",
        "duration": "45 นาที",
        "category": "preventive",
        "highlights": ["ฟลูออไรด์เคลือบฟัน", "เคลือบหลุมร่องฟัน", "บรรยากาศที่ไม่ทำให้เครียด"],
    },
]

PRICING = [
    # การป้องกัน
    {"category": "การป้องกัน", "service": "ตรวจสุขภาพช่องปาก",           "thb": 500,    "usd": 14,   "eur": 13,   "notes": "รวมการตรวจเบื้องต้น"},
    {"category": "การป้องกัน", "service": "ขูดหินปูนและขัดฟัน",           "thb": 900,    "usd": 25,   "eur": 23,   "notes": "ทำความสะอาดฟัน"},
    {"category": "การป้องกัน", "service": "เอกซเรย์ดิจิทัล (เต็มปาก)",    "thb": 700,    "usd": 20,   "eur": 18,   "notes": "ภาพพาโนรามา OPG"},
    {"category": "การป้องกัน", "service": "เคลือบฟลูออไรด์",              "thb": 400,    "usd": 11,   "eur": 10,   "notes": ""},
    {"category": "การป้องกัน", "service": "เคลือบหลุมร่องฟัน (ต่อซี่)",    "thb": 600,    "usd": 17,   "eur": 15,   "notes": "เด็กและวัยรุ่น"},
    # การบูรณะฟัน
    {"category": "การบูรณะฟัน", "service": "อุดฟันคอมโพสิต (ต่อซี่)",     "thb": 1500,   "usd": 42,   "eur": 38,   "notes": "สีเหมือนฟัน"},
    {"category": "การบูรณะฟัน", "service": "รักษารากฟันหน้า",             "thb": 5000,   "usd": 140,  "eur": 128,  "notes": ""},
    {"category": "การบูรณะฟัน", "service": "รักษารากฟันกราม",             "thb": 12000,  "usd": 335,  "eur": 308,  "notes": ""},
    {"category": "การบูรณะฟัน", "service": "ครอบฟันเซอร์โคเนีย (ต่อซี่)", "thb": 12000,  "usd": 335,  "eur": 308,  "notes": "กัด CAD/CAM"},
    {"category": "การบูรณะฟัน", "service": "ครอบฟันพอร์ซเลน",            "thb": 8000,   "usd": 224,  "eur": 205,  "notes": ""},
    {"category": "การบูรณะฟัน", "service": "สะพานฟันเซอร์โคเนีย (3 หน่วย)","thb": 35000, "usd": 977,  "eur": 897,  "notes": ""},
    {"category": "การบูรณะฟัน", "service": "ถอนฟันธรรมดา",               "thb": 1000,   "usd": 28,   "eur": 26,   "notes": ""},
    {"category": "การบูรณะฟัน", "service": "ถอนฟันคุด / ถอนฟันผ่าตัด",   "thb": 3500,   "usd": 97,   "eur": 89,   "notes": ""},
    # ความสวยงาม
    {"category": "ความสวยงาม", "service": "ฟอกสีฟัน Zoom! ในคลินิก",     "thb": 8000,   "usd": 224,  "eur": 205,  "notes": "รวมชุดดูแลที่บ้าน"},
    {"category": "ความสวยงาม", "service": "ชุดฟอกสีฟันที่บ้าน",           "thb": 3500,   "usd": 97,   "eur": 89,   "notes": "ถาดแบบกำหนดเอง"},
    {"category": "ความสวยงาม", "service": "วีเนียร์พอร์ซเลน (ต่อซี่)",    "thb": 10000,  "usd": 279,  "eur": 256,  "notes": "เซรามิก E.max"},
    {"category": "ความสวยงาม", "service": "วีเนียร์คอมโพสิต (ต่อซี่)",    "thb": 4000,   "usd": 112,  "eur": 102,  "notes": "การยึดโดยตรง"},
    {"category": "ความสวยงาม", "service": "ทำสวยรอยยิ้ม (6 วีเนียร์)",   "thb": 55000,  "usd": 1537, "eur": 1410, "notes": "ราคาแพ็กเกจ"},
    # รากฟันเทียม
    {"category": "รากฟันเทียม", "service": "รากฟันเทียม 1 ซี่ + ครอบฟัน", "thb": 45000,  "usd": 1258, "eur": 1154, "notes": "รากฟันเทียม Straumann®"},
    {"category": "รากฟันเทียม", "service": "การเสริมกระดูก",              "thb": 15000,  "usd": 419,  "eur": 384,  "notes": "หากจำเป็น"},
    {"category": "รากฟันเทียม", "service": "การยกพื้นโพรงอากาศ",          "thb": 25000,  "usd": 699,  "eur": 641,  "notes": "หากจำเป็น"},
    {"category": "รากฟันเทียม", "service": "All-on-4 (ต่อขากรรไกร)",      "thb": 180000, "usd": 5027, "eur": 4613, "notes": "ทดแทนฟันทั้งปาก"},
    # จัดฟัน
    {"category": "จัดฟัน", "service": "เหล็กดัดฟันโลหะ (ครบชุด)",        "thb": 45000,  "usd": 1258, "eur": 1154, "notes": "18–24 เดือน"},
    {"category": "จัดฟัน", "service": "เหล็กดัดฟันเซรามิก (ครบชุด)",     "thb": 55000,  "usd": 1537, "eur": 1410, "notes": "18–24 เดือน"},
    {"category": "จัดฟัน", "service": "Invisalign Lite",                  "thb": 65000,  "usd": 1816, "eur": 1667, "notes": "สูงสุด 14 อุปกรณ์"},
    {"category": "จัดฟัน", "service": "Invisalign ครบชุด",               "thb": 95000,  "usd": 2654, "eur": 2436, "notes": "อุปกรณ์ไม่จำกัด"},
    {"category": "จัดฟัน", "service": "รีเทนเนอร์ (1 คู่)",              "thb": 4000,   "usd": 112,  "eur": 102,  "notes": "หลังการรักษา"},
]

TESTIMONIALS = [
    {
        "id": 1,
        "name": "Sarah Mitchell",
        "country": "ออสเตรเลีย",
        "flag": "🇦🇺",
        "rating": 5,
        "service": "รากฟันเทียม",
        "text": "I had two implants done here during my holiday in Bangkok. Dr. Araya was incredibly professional, explained every step, and the results are flawless. Half the price I was quoted back home with even better quality.",
        "date": "มีนาคม 2568",
    },
    {
        "id": 2,
        "name": "Kenji Tanaka",
        "country": "ญี่ปุ่น",
        "flag": "🇯🇵",
        "rating": 5,
        "service": "ทำสวยรอยยิ้ม (8 วีเนียร์)",
        "text": "先生の日本語が上手で安心できました。8本のベニヤをお願いしましたが、仕上がりが本当に自然で美しいです。スタッフも皆さん親切で、また来たいと思います。",
        "date": "มกราคม 2568",
    },
    {
        "id": 3,
        "name": "Emma Beaumont",
        "country": "ฝรั่งเศส",
        "flag": "🇫🇷",
        "rating": 5,
        "service": "Invisalign",
        "text": "I am 8 months into my Invisalign treatment and the progress is remarkable. The clinic is spotlessly clean, the technology is state-of-the-art, and Dr. Araya's attention to detail is second to none.",
        "date": "กุมภาพันธ์ 2568",
    },
    {
        "id": 4,
        "name": "James Okonkwo",
        "country": "สหราชอาณาจักร",
        "flag": "🇬🇧",
        "rating": 5,
        "service": "รักษารากฟัน + ครอบฟัน",
        "text": "Had a root canal which I was terrified about. Completely painless! The whole team made me feel so comfortable. The zirconia crown looks indistinguishable from my natural teeth. Highly recommend.",
        "date": "เมษายน 2568",
    },
    {
        "id": 5,
        "name": "Nadia Hoffmann",
        "country": "เยอรมนี",
        "flag": "🇩🇪",
        "rating": 5,
        "service": "ฟอกสีฟัน",
        "text": "Unglaubliches Ergebnis! My teeth went from a shade A3 to a bright A1 in under two hours. The staff were friendly, thorough, and very professional. Will definitely book again next time I'm in Bangkok.",
        "date": "มีนาคม 2568",
    },
    {
        "id": 6,
        "name": "Carlos Mendez",
        "country": "สหรัฐอเมริกา",
        "flag": "🇺🇸",
        "rating": 5,
        "service": "All-on-4 รากฟันเทียม",
        "text": "This clinic changed my life. I was missing most of my teeth and too embarrassed to smile. Dr. Araya and her team gave me a full set of teeth in just two days. I can't stop smiling now.",
        "date": "ธันวาคม 2567",
    },
]

contact_submissions = []

# ── Endpoints ─────────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    pricing_grouped: dict = {}
    for item in PRICING:
        cat = item["category"]
        if cat not in pricing_grouped:
            pricing_grouped[cat] = []
        pricing_grouped[cat].append(item)

    return templates.TemplateResponse("index.html", {
        "request":    request,
        "clinic":     CLINIC_INFO,
        "services":   SERVICES,
        "pricing":    pricing_grouped,
        "testimonials": TESTIMONIALS,
    })

@app.get("/clinic")
def get_clinic_info():
    return CLINIC_INFO

@app.get("/services")
def get_services(category: Optional[str] = None):
    if category:
        return [s for s in SERVICES if s["category"] == category]
    return SERVICES

@app.get("/services/{slug}")
def get_service(slug: str):
    service = next((s for s in SERVICES if s["slug"] == slug), None)
    if not service:
        raise HTTPException(status_code=404, detail="ไม่พบบริการที่ค้นหา")
    return service

@app.get("/pricing")
def get_pricing(category: Optional[str] = None):
    if category:
        return [p for p in PRICING if p["category"] == category]
    categories: dict = {}
    for item in PRICING:
        cat = item["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(item)
    return categories

@app.get("/testimonials")
def get_testimonials():
    return TESTIMONIALS

@app.post("/contact")
def submit_contact(form: ContactForm):
    submission = {
        **form.model_dump(),
        "id": len(contact_submissions) + 1,
        "submitted_at": datetime.now().isoformat(),
        "status": "รอดำเนินการ",
    }
    contact_submissions.append(submission)
    return {
        "success": True,
        "message": "ขอบคุณค่ะ! เราจะติดต่อกลับภายใน 24 ชั่วโมง",
        "id": submission["id"],
    }

@app.post("/appointment")
def request_appointment(req: AppointmentRequest):
    appointment = {
        **req.model_dump(),
        "id": len(contact_submissions) + 1000,
        "submitted_at": datetime.now().isoformat(),
        "status": "รอการยืนยัน",
    }
    contact_submissions.append(appointment)
    return {
        "success": True,
        "message": f"ได้รับคำขอนัดหมายสำหรับวันที่ {req.preferred_date} เวลา {req.preferred_time} น. แล้ว เราจะยืนยันทางอีเมลภายใน 2 ชั่วโมง",
        "reference": f"APT-{appointment['id']:04d}",
    }
