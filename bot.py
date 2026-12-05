from pathlib import Path
import os
import asyncio
import logging
import io
import httpx
import replicate
from dotenv import load_dotenv
from deep_translator import GoogleTranslator
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

MODEL = 'cjwbw/videocrafter:02edcff3e9d2d11dcc27e530773d988df25462b1ee93ed0257b6f246de4797c8'
PARAMS = {'save_fps': 10, 'ddim_steps': 50, 'unconditional_guidance_scale': 12}
logging.basicConfig(level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)

async def identify(update, context):
    await update.message.reply_text(str(update.effective_chat.id))

async def start(update, context):
    await update.message.reply_text("پرامپت فارسی خود را ارسال کنید.")

def generate(text):
    # Run blocking translation and inference outside the async event loop.
    prompt = GoogleTranslator(source="auto", target="en").translate(text)
    if not prompt or not prompt.strip():
        raise ValueError("Empty translation")
    output = replicate.run(os.getenv("REPLICATE_MODEL", MODEL), input={**PARAMS, "prompt": prompt})
    if isinstance(output, (list, tuple)):
        if not output:
            raise RuntimeError("Model returned no files")
        output = output[0]
    if hasattr(output, "read"):
        return output.read()
    response = httpx.get(str(output), timeout=120, follow_redirects=True)
    response.raise_for_status()
    return response.content

async def handle(update, context):
    allowed = {x.strip() for x in os.getenv("ALLOWED_CHAT_IDS", "").split(",") if x.strip()}
    if str(update.effective_chat.id) not in allowed:
        await update.message.reply_text("Generation disabled for this chat. Use /id and configure ALLOWED_CHAT_IDS.")
        return
    if len(update.message.text) > 4000:
        await update.message.reply_text("Prompt too long (maximum 4000 characters).")
        return
    msg = await update.message.reply_text("در حال پردازش درخواست...")
    try:
        data = await asyncio.to_thread(generate, update.message.text)
        media = io.BytesIO(data)
        media.name = "result.mp4"
        await update.message.reply_video(video=media)
        await msg.edit_text("انجام شد.")
    except Exception as exc:
        logging.warning("Generation failed: %s", type(exc).__name__)
        await msg.edit_text(f"پردازش ناموفق بود ({type(exc).__name__}). تنظیمات API و اتصال اینترنت را بررسی کنید.")

if __name__ == '__main__':
    load_dotenv(Path(__file__).resolve().with_name(".env"))
    if not os.getenv("TELEGRAM_BOT_TOKEN") or not os.getenv("REPLICATE_API_TOKEN"):
        raise RuntimeError("Set both API tokens in .env")
    app = ApplicationBuilder().token(os.environ["TELEGRAM_BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", identify))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    app.run_polling()
