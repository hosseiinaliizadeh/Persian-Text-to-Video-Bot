# Persian Text-to-Video Telegram Bot

[English](#english) | [فارسی](#fa)

<a id="english"></a>
## English

Persian prompt → translation → hosted VideoCrafter inference → Telegram media. Default parameters: 10 FPS, 50 DDIM steps, guidance 12.

This is a refactored educational prototype using pretrained models; no model training or production deployment is claimed.

### Installation (each repository separately)
Use 64-bit Python 3.11 (recommended baseline, not a tested compatibility guarantee), Git optionally, and internet access. Download this repository using **Code → Download ZIP**, extract it, then open a terminal in the folder containing `requirements.txt`. Do not run from inside the ZIP.

Windows PowerShell:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
If activation is blocked, use `.\.venv\Scripts\python.exe` instead of `python` in every command, without changing execution policy.

Linux / macOS:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
On Debian/Ubuntu install the matching Python venv package if needed. Check `python --version` and `python -m pip --version` if imports fail. Dependencies are compatibility ranges, not an experimentally validated lockfile.

### API configuration (required)
Create a Replicate account at https://replicate.com/ and obtain your own token at https://replicate.com/account/api-tokens. Set up billing if required; hosted predictions may cost money. Copy the template in the repository root:
```powershell
Copy-Item .env.example .env
```
Linux/macOS: `cp .env.example .env`. Open `.env` in a text editor (ensure it is not `.env.txt`). Fill `REPLICATE_API_TOKEN` with your own token. Never publish it, including screenshots or logs. If exposed, revoke and replace it. `REPLICATE_MODEL` is optional; use a version identifier from the model page and verify its input/output schema against the code before changing it. No local GPU is required. Internet access to Replicate and media URLs is necessary.
### Telegram setup
In Telegram open the official @BotFather, send `/newbot`, choose a display name and unique username ending in `bot`, then paste the resulting token into `TELEGRAM_BOT_TOKEN` in `.env`. Use a separate bot/token per project. For a private demo set `ALLOWED_CHAT_IDS` to your numeric chat ID (comma-separated for several IDs). To discover your ID, start the bot and send `/id`; generation is disabled until allowed IDs are configured. Stop and restart after editing `.env`. This prevents strangers spending your API credit. Keep polling active in one terminal only.


Configured historical model: `cjwbw/videocrafter:02edcff3e9d2d11dcc27e530773d988df25462b1ee93ed0257b6f246de4797c8`. Live inference not verified.


### Run and test
```bash
python bot.py
```
In Telegram send `/start`, then `حرکت موج دریا به سمت صخره‌ها` from an allowed chat. Expect a processing message and returned video. Keep terminal open; Ctrl+C stops polling. No local GPU or FFmpeg is required for the current code. Translation uses an external service. Do not submit sensitive prompts. The bot sends one request at a time by default; not production-scale.
### Troubleshooting
- Authentication (401/403): check token validity, account permissions and billing. Do not paste tokens in issues.
- Model/version not found (404/422): verify the configured version and input schema on its model page; do not blindly change model IDs.
- Timeout/network: check DNS, connectivity, service status and prediction history. Check whether a prediction already ran before retrying to avoid duplicate charges.
- Empty/invalid media: inspect the prediction output type and terminal error; hosted output schemas may change.

- Telegram Unauthorized: replace the bot token. Conflict: stop any other polling instance using it. If Telegram cannot accept media, check its size/format and network; the prediction may still have incurred a charge.

### Repository layout
- `bot.py` — application entry point and pipeline
- `requirements.txt` — Python dependencies
- `README.md` — bilingual setup and usage
- `docs/` — demo instructions and real screenshots after testing
- `tests/` — offline structural checks
- `.gitignore` — excludes credentials and local environments
- `.env.example` — configuration template (copy, never commit the real `.env`)

### Demo and validation
After a successful run save a real screenshot or recording as `docs/telegram-demo.mp4`. See [demo guide](docs/README.md). No fabricated result is supplied. Run `python -m unittest discover -s tests -v` for offline structure checks; these do not validate model inference. Full dependency installation and end-to-end execution remain unverified.

### References and attribution
Model: https://replicate.com/cjwbw/videocrafter. Refactored from the original course exercise; add course author/source and verify rights before public release. No blanket license is asserted for third-party assets.

---
<a id="fa"></a>
## فارسی

پرامپت فارسی، ترجمه، اجرای ابری VideoCrafter و ارسال خروجی در تلگرام. پارامترهای پیش‌فرض: 10 FPS, 50 DDIM steps, guidance 12.

نمونه اولیه بازآرایی‌شده آموزشی با مدل آماده است؛ آموزش مدل توسط توسعه‌دهنده یا استقرار تولیدی ادعا نمی‌شود.

### نصب و راه‌اندازی مستقل
پایتون ۳٫۱۱ نسخه ۶۴ بیتی پیشنهاد می‌شود (سازگاری کامل هنوز تست نشده). از گزینه Code → Download ZIP در گیت‌هاب فایل را بگیرید، استخراج کنید و ترمینال را در پوشه حاوی `requirements.txt` باز کنید. اینترنت لازم است.

ویندوز (PowerShell):
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
اگر فعال‌سازی مسدود شد، به جای `python` در تمام دستورات از `.\.venv\Scripts\python.exe` استفاده کنید؛ نیازی به تغییر سیاست امنیتی نیست.

لینوکس و مک:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
در اوبونتو در صورت نیاز بسته venv متناسب با نسخه پایتون را نصب کنید. برای خطای Import مسیر `python -m pip --version` را بررسی کنید. نسخه وابستگی‌ها بازه پیشنهادی هستند و قفل آزمایش‌شده محسوب نمی‌شوند.

### تنظیم API (الزامی)
در https://replicate.com/ حساب بسازید و از https://replicate.com/account/api-tokens توکن شخصی بگیرید. در صورت نیاز پرداخت را فعال کنید؛ اجرای مدل ممکن است هزینه داشته باشد.
در ویندوز `Copy-Item .env.example .env` و در لینوکس/مک `cp .env.example .env` را اجرا کنید. فایل `.env` را با ویرایشگر باز کنید (پسوند txt نداشته باشد) و مقدار `REPLICATE_API_TOKEN` را وارد کنید. توکن را در گیت‌هاب، لاگ یا تصاویر منتشر نکنید؛ در صورت افشا آن را لغو و جایگزین کنید. متغیر اختیاری `REPLICATE_MODEL` تنها پس از بررسی سازگاری ورودی و خروجی مدل جدید با کد تغییر کند. GPU محلی لازم نیست اما دسترسی اینترنت به سرویس و فایل خروجی لازم است.
### ساخت ربات تلگرام
در تلگرام به ربات رسمی @BotFather پیام `/newbot` بدهید، نام و نام کاربری یکتای منتهی به bot انتخاب کنید و توکن را در `TELEGRAM_BOT_TOKEN` فایل `.env` بگذارید. برای هر پروژه ربات جدا بسازید. برای جلوگیری از مصرف اعتبار توسط افراد ناشناس، شناسه عددی چت مجاز را در `ALLOWED_CHAT_IDS` (چند شناسه با ویرگول) وارد کنید. برای پیدا کردن شناسه، ربات را اجرا و `/id` ارسال کنید؛ تا تنظیم شناسه مجاز تولید غیرفعال است. پس از تغییر فایل، ربات را متوقف و دوباره اجرا کنید. فقط یک نمونه polling با همان توکن فعال باشد.


نسخه مدل تنظیم‌شده: `cjwbw/videocrafter:02edcff3e9d2d11dcc27e530773d988df25462b1ee93ed0257b6f246de4797c8`. اجرای واقعی تأیید نشده است.


### اجرا و آزمایش
```bash
python bot.py
```
در تلگرام `/start` و سپس «حرکت موج دریا به سمت صخره‌ها» را از چت مجاز ارسال کنید. پیام پردازش و فایل خروجی را بررسی کنید. ترمینال باز بماند؛ Ctrl+C برای توقف. GPU و FFmpeg محلی در کد فعلی لازم نیست. ترجمه با سرویس ثالث انجام می‌شود؛ اطلاعات حساس نفرستید. نسخه فعلی به‌طور پیش‌فرض درخواست‌ها را ترتیبی پردازش می‌کند و سرویس مقیاس‌پذیر نیست.
### رفع خطا
- 401/403: اعتبار توکن، مجوز حساب و وضعیت پرداخت را بررسی کنید؛ توکن را در Issue نگذارید.
- 404/422: نسخه مدل و ساختار ورودی را در صفحه مدل بررسی کنید؛ شناسه مدل را بدون بررسی عوض نکنید.
- Timeout یا مشکل شبکه: دسترسی شبکه و تاریخچه Prediction را بررسی کنید؛ قبل از تکرار مطمئن شوید درخواست قبلی هزینه ایجاد نکرده باشد.
- خروجی خالی یا نامعتبر: نوع خروجی مدل و خطای ترمینال را بررسی کنید؛ ساختار API ممکن است تغییر کند.

- Unauthorized تلگرام: توکن ربات را بررسی کنید. Conflict: نمونه polling دیگر را ببندید. اگر ارسال رسانه ناموفق بود حجم، فرمت و شبکه را چک کنید؛ ممکن است اجرای مدل هزینه ایجاد کرده باشد.

### ساختار فایل‌ها
- `bot.py`: نقطه شروع و منطق برنامه
- `requirements.txt`: وابستگی‌های پایتون
- `README.md`: راهنمای دوزبانه
- `docs/`: راهنمای دمو و محل خروجی واقعی
- `tests/`: تست ساختاری آفلاین
- `.gitignore`: جلوگیری از انتشار توکن و محیط مجازی
- `.env.example`: الگوی تنظیمات؛ فایل واقعی .env را منتشر نکنید.

### دمو و وضعیت اعتبارسنجی
پس از اجرای موفق فایل `docs/telegram-demo.mp4` را ذخیره کنید. [راهنمای تهیه دمو](docs/README.md). هیچ خروجی ساختگی درج نشده است. برای تست ساختاری `python -m unittest discover -s tests -v` را اجرا کنید؛ این تست صحت عملکرد مدل را ثابت نمی‌کند. نصب کامل وابستگی‌ها و اجرای انتهابه‌انتها هنوز تأیید نشده‌اند.

### منابع و حقوق انتشار
مدل: https://replicate.com/cjwbw/videocrafter. پروژه از تمرین آموزشی بازآرایی شده است؛ پیش از انتشار نام منبع آموزشی و مجوز استفاده از کد و تصاویر را بررسی و درج کنید.
