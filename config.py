import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("VK_BOT_TOKEN")
if not TOKEN:
    raise ValueError("VK_BOT_TOKEN не найден в .env")
