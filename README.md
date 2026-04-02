# ⭐ Telegram Mini App - Stars & Premium Shop

Telegram Stars va Premium sotish uchun to'liq ishlaydigan Mini App do'koni.

## 📋 Talablar

- Python 3.8+
- Telegram Bot Token ([@BotFather](https://t.me/botfather) dan oling)
- HTTPS bilan ishlaydigan web server (Mini App uchun)
- aiogram 3.x

## 🚀 O'rnatish

### 1. Repositoriyani clone qiling

```bash
git clone <repository-url>
cd telegram-bot
```

### 2. Virtual muhit yarating

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows
```

### 3. Dependencieslarni o'rnating

```bash
pip install -r requirements.txt
```

### 4. Konfiguratsiyani sozlash

[`main.py`](main.py:1) faylini oching va quyidagilarni o'zgartiring:

```python
# Bot tokeningizni qo'ying
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"  # @BotFather dan olingan token

# Mini App URL manzilini qo'ying (HTTPS bo'lishi kerak)
MINI_APP_URL = "https://your-domain.com/index.html"
```

### 5. Mini App'ni joylashtiring

Mini App'ni ishlash uchun `index.html` faylini HTTPS veb-serverga joylashtiring. Misol uchun:

- **GitHub Pages**: Statik fayllar uchun
- **Vercel/Netlify**: Bepul hosting
- **Xost choralari**: Python/Node.js server

> ⚠️ **Muhim**: Mini App HTTPS orqali ishlashi shart!

### 6. Botni ishga tushiring

```bash
python main.py
```

## 📱 Mini App'dan foydalanish

1. Botni Telegram'da oching
2. `/start` buyrug'ini bosing
3. "Do'konni ochish" tugmasini bosing
4. Mahsulot tanlang va "Sotib olish" tugmasini bosing
5. To'lovni tasdiqlang
6. Telegram Stars bilan to'lang

## 🏪 Mahsulotlar

**Narx konvertatsiyasi**: 1 Star = 280 UZS

### Telegram Stars

| Mahsulot | Narxi (Stars) | Narxi (UZS) | Tavsif |
|----------|--------------|-------------|--------|
| 50 Stars ⭐ | 55 | 15,400 | 50 ta Telegram Stars |
| 100 Stars ⭐⭐ | 110 | 30,800 | 100 ta Telegram Stars |
| 500 Stars 🌟 | 550 | 154,000 | 500 ta Telegram Stars |

### Telegram Premium

| Mahsulot | Narxi (Stars) | Narxi (UZS) | Tavsif |
|----------|--------------|-------------|--------|
| 1 oy Premium 👑 | 300 | 84,000 | Bir oylik Telegram Premium |
| 3 oy Premium 🏆 | 900 | 252,000 | Uch oylik Telegram Premium |
| 1 yil Premium 💎 | 3,600 | 1,008,000 | Bir yillik Telegram Premium |

## 💳 To'lov jarayoni

1. Foydalanuvchi Mini App'da mahsulot tanlaydi
2. [`Telegram.WebApp.sendData()`](https://core.telegram.org bots/webapps#webappinitdata) orqali ma'lumot botga yuboriladi
3. Bot `web_app_data` ni qabul qiladi
4. Bot `sendInvoice` metodi bilan Stars invoice yaratadi
5. Foydalanuvchi to'lovni tasdiqlaydi
6. `pre_checkout_query` va `successful_payment` handlerlar ishlaydi
7. Telegram avtomatik ravishda Stars'ni foydalanuvchi hisobiga qo'shadi

## 🔧 Bot buyruqlari

- `/start` - Do'konni ochish
- `/help` - Yordam
- `/products` - Mahsulotlar ro'yxati

## 📁 Fayl tuzilmasi

```
telegram-bot/
├── index.html          # Mini App frontend (Telegram WebApp)
├── style.css           # Modern Glassmorphism dizayn
├── script.js           # JavaScript funksiyalar va UZS pricing
├── main.py             # Aiogram 3.x bot
├── requirements.txt    # Python dependencies
├── README.md          # Hujjatlar
└── DESIGN_PROMPTS.md  # Dizayn va development promptlari
```

## 🎨 Dizayn Xususiyatlari

### ✨ Glassmorphism UI
- Semi-transparent white backgrounds
- Backdrop blur effects (20px)
- Soft pastel gradients (cyan, blue, pink)
- Apple-style aesthetics

### 🎭 Animations
- **Floating 3D spheres**: Background'da harakatlanuvchi glossy sharlar
- **Staggered fade-in**: Kartalar ketma-ket paydo bo'ladi
- **Gentle pulse**: Tugmalar yumshoq pulsatsiya qiladi
- **Hover effects**: Kartalar ko'tariladi va kattalashtiradi

### 📱 Responsive Design
- Mobile-first approach
- 2-column grid (mobile)
- 3-column grid (tablet)
- 4-column grid (desktop)

### 🎯 Interactive Elements
- Haptic feedback (Telegram WebApp)
- Smooth transitions (0.4s cubic-bezier)
- Visual feedback for selections
- Ripple effects on clicks

Batafsil dizayn promptlari uchun [`DESIGN_PROMPTS.md`](DESIGN_PROMPTS.md:1) ga qarang.

## 🔐 Xavfsizlik

- Bot tokenni himoya qiling - uni public repo'da saqlamang
- HTTPS kullanmak Maxfiy - Mini App uchun şart
- Invoice payload unique bo'lishi kerak (replay attack'larga qarshi)
- Foydalanuvchi ma'lumotlarini tekshiring

## 🐛 Muammolarni hal qilish

### "Bot token not configured"
- [`main.py`](main.py:52) da BOT_TOKEN o'rnating

### "Mini App not loading"
- URL HTTPS bo'lishini tekshiring
- Server ishlayotganini tekshiring
- Console xatolarini tekshiring

### "Payment failed"
- Bot Father'da Payments enabledligini tekshiring
- Bot has Bot Payments enabled bo'lishi kerak

## 📜 Litsenziya

MIT License

## 🤝 Hissa qo'shish

Pull request'larni qabul qilamiz. Katta o'zgarishlar uchun avval issue oching.

---

⭐ Stars & Premium Shop - Telegram Stars va Premium sotish uchun eng yaxshi yechim!
