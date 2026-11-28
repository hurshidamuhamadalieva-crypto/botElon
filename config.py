# -*- coding: utf-8 -*-
"""
config.py — Botning barcha sozlamalari shu yerda joylashgan.
Faqat shu faylni tahrirlab, botning token, admin, guruh va narxlarini
o'zgartirishingiz mumkin — boshqa fayllarga tegishning hojati yo'q.
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def _load_dotenv(path: Path) -> None:
    """Oddiy .env o'qigich (qo'shimcha kutubxona kerak emas).
    Muhit o'zgaruvchisi allaqachon berilgan bo'lsa (masalan Railway
    Variables), .env uni ustiga yozmaydi."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_dotenv(BASE_DIR / ".env")

# ==================== BOT ====================
# TOKEN endi kod ichida EMAS. U .env faylida yoki server (Railway)
# Variables bo'limida BOT_TOKEN nomi bilan saqlanadi.
TOKEN = os.getenv("BOT_TOKEN", "").strip()
if not TOKEN:
    raise RuntimeError(
        "BOT_TOKEN topilmadi! .env fayliga yoki Railway Variables'ga "
        "BOT_TOKEN=... qilib bot tokenini kiriting."
    )

BOT_USERNAME = "Rishton_bagdod_taxi_bot"  # @ belgisiz

# ==================== ADMIN ====================
ADMINS = [6731395876, 994898436]                # admin(lar) telegram ID si
ADMIN_PHONE = "+998940081100"         # admin telefon raqami (foydalanuvchiga ko'rsatiladi)
ADMIN_USERNAME = "@Taksi_2300"     # admin telegram username (foydalanuvchiga ko'rsatiladi)

# ==================== SUPERDRIVER ====================
# Super haydovchilarning Telegram ID larini shu ro'yxatga kiriting.
# Masalan: SUPERDRIVERS = [123456789, 987654321]
# Bu ro'yxatdagi haydovchilar:
#   - ID orqali bot tomonidan avtomatik taniladi
#   - Umrbodlik tasdiqlangan haydovchi bo'ladi
#   - To'lov va tarif umuman so'ralmaydi
#   - Adminlar ro'yxatida va admin tekshiruvlarida ko'rinmaydi
SUPERDRIVERS = [8091041280, 6406778975]


def is_superdriver(uid) -> bool:
    """Foydalanuvchi ID si SUPERDRIVERS ro'yxatida bor-yo'qligini tekshiradi."""
    if uid is None:
        return False
    try:
        uid_int = int(uid)
    except (TypeError, ValueError):
        return False
    for item in SUPERDRIVERS:
        try:
            if int(item) == uid_int:
                return True
        except (TypeError, ValueError):
            continue
    return False

# ==================== GURUH / KANALLAR ====================
DRIVER_CHANNELS = [-1002212426507, -1002258300973, -1002336638025, -1001742021244, -1001845354641, -1003606858676, -1003219105470, -1002011875066, -1002454683003, -1001168970257, -1002063458402, -1002401105872, -1002600109601, -1002249456576, -1002349130903, -1002071453667, -1002671120549, -1002273702888, -1002196478283, -1002774668004, -1002297904848, -1002127049109, -1003337428648, -1002608835570, -1002423815896, -1002437079607]     # haydovchilar e'lonlari shu yerga tushadi
PASSENGER_CHANNELS = [-1003871778653, -1005827016412]  # yo'lovchilar e'lonlari shu yerga tushadi

# ==================== FAYLLAR ====================
# Railway Volume ulangan bo'lsa, DATA_DIR=/app/storage_data qilib qo'yishingiz mumkin
DATA_DIR = Path(os.getenv("DATA_DIR", str(BASE_DIR / "storage_data")))
DATA_FILE = DATA_DIR / "data.json"
ADS_FILE = DATA_DIR / "ads.json"
PAYMENTS_FILE = DATA_DIR / "payments.json"
FSM_FILE = DATA_DIR / "fsm.json"

# ==================== TO'LOV — CHEK ORQALI ====================
# "Chek orqali to'lov" tanlanganda foydalanuvchiga shu karta ko'rsatiladi.
PAYMENT_CARD = {
    "number": "5614681015871225",
    "owner": "Abdullayev Imomiazam",
    "phone": "+998940081100",
}

# ==================== TO'LOV — CLICK / PAYME ====================
# Agar quyidagi merchant ID'lar kiritilmagan (None) bo'lsa, bot foydalanuvchiga
# "Bu to'lov usuli hozircha vaqtinchalik mavjud emas" deb avtomatik xabar beradi.
# Merchant ID'larni sozlagandan so'ng shu yerga kiritsangiz, avto-to'lov ishga tushadi.
CLICK_MERCHANT_ID = None
PAYME_MERCHANT_ID = None

# ==================== TARIFLAR ====================
# key -> {label: ko'rinadigan nom, days: necha kunlik obuna (None = umrbod), price: narxi so'mda}
TARIFFS = {
    "1m": {"label": "1 oylik", "days": 31, "price": 100_000},
    "2m": {"label": "2 oylik", "days": 62, "price": 200_000},
    "5m": {"label": "5 oylik", "days": 153, "price": 500_000},
    "lifetime": {"label": "♾ Umrbod", "days": None, "price": 2_000_000},
}

# ==================== ESLATMALAR / VAQT SOZLAMALARI ====================
REMINDER_DAYS_BEFORE = 3          # obuna tugashiga necha kun qolganda eslatma yuboriladi
BACKGROUND_LOOP_INTERVAL = 30     # fon jarayoni necha soniyada bir tekshiradi (soniya)

AD_AUTO_STOP_HOURS = 24           # haydovchi e'loni necha soatdan keyin avtomatik to'xtaydi
AD_REMINDER_HOURS = 12            # necha soatdan keyin eslatma yuboriladi (to'xtatilmagan bo'lsa)

# Yo'lovchi yo'nalishlari (eskisi saqlab qolindi)
PASSENGER_ROUTES = [
    "Qo‘qon → Toshkent", "Toshkent → Qo‘qon",
    "Rishton → Toshkent", "Toshkent → Rishton",
    "Buvayda → Toshkent", "Toshkent → Buvayda",
    "Yangi Qo‘rg‘on → Toshkent", "Toshkent → Yangi Qo‘rg‘on",
    "Farg‘ona → Toshkent", "Toshkent → Farg‘ona",
    "Bag‘dod → Toshkent", "Toshkent → Bag‘dod",
]

# Haydovchi e'loni necha daqiqada bir qayta yuborilishi mumkin bo'lgan variantlar
AD_INTERVALS = [5, 10, 15, 20, 30]

# ==================== JONLI (ANIMATSIYALI) STIKERLAR ====================
# Bu yerga animatsiyali stikerning file_id'sini kiriting — shunda bot
# muhim daqiqalarda (haydovchi tasdiqlandi, e'lon yuborildi, to'lov
# tasdiqlandi va h.k.) shu stikerni yuboradi. Bo'sh ("") qoldirilsa,
# bot shunchaki stiker yubormaydi — hech qanday xatolik chiqmaydi.
#
# STIKER FILE_ID QANDAY OLINADI (juda oson):
#   1) Botga istalgan animatsiyali stikerni yuboring (shaxsiy chatda).
#   2) Agar siz ADMINS ro'yxatida bo'lsangiz, bot sizga o'sha
#      stikerning file_id'sini avtomatik yozib beradi.
#   3) Shu ID'ni pastdagi mos qatorga qo'yib qo'ying.
STICKERS = {
    "success": "",            # umumiy muvaffaqiyat (masalan ✅ tasdiqlandi)
    "driver_approved": "",    # haydovchi tasdiqlanganda
    "ad_posted": "",          # e'lon guruhga yuborilganda
    "payment_approved": "",   # to'lov tasdiqlanganda
    "order_taken": "",        # yo'lovchi zakazi qabul qilinganda
}