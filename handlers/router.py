import json
from pathlib import Path

from vkbottle import GroupEventType, GroupTypes
from vkbottle.bot import Bot, Message, MessageEvent, rules

from config import TOKEN
from keyboards import get_main_keyboard, get_services_keyboard, get_back_keyboard, get_start_keyboard

GROUP_ID = 240522386
bot = Bot(TOKEN)
bot.labeler.vbml_ignore_case = True

BASE_DIR = Path(__file__).resolve().parent.parent
with open(BASE_DIR / "data" / "services.json", encoding="utf-8") as f:
    services = json.load(f)


@bot.on.private_message(text={"начать", "меню", "главное меню", "start", "help"})
async def handle_start(message: Message):
    text = "👋 Привет! Я — бот компании **DetelBot**.\n\nВыберите интересующий вас раздел:\n\n👇 Нажмите кнопку **«Начать»** внизу, чтобы открыть меню."
    await message.answer(text, keyboard=get_start_keyboard())


@bot.on.private_message(payload={"cmd": "start"})
async def handle_start_button(message: Message):
    text = "👋 Привет! Я — бот компании **DetelBot**.\n\nВыберите интересующий вас раздел:"
    await message.answer(text, keyboard=get_main_keyboard())


@bot.on.raw_event(GroupEventType.MESSAGE_ALLOW, GroupTypes.MessageAllow)
async def handle_message_allow(event: GroupTypes.MessageAllow):
    text = "👋 Привет! Я — бот компании **DetelBot**.\n\nВыберите интересующий вас раздел:\n\n👇 Нажмите кнопку **«Начать»** внизу, чтобы открыть меню."
    await bot.api.messages.send(
        peer_id=event.object.user_id,
        message=text,
        random_id=0,
        keyboard=get_start_keyboard(),
    )


@bot.on.raw_event(
    GroupEventType.MESSAGE_EVENT,
    MessageEvent,
    rules.PayloadRule({"cmd": "main_menu"}),
)
async def handle_main_menu(event: MessageEvent):
    text = "👋 Привет! Я — бот компании **DetelBot**.\n\nВыберите интересующий вас раздел:"
    await event.edit_message(text, keyboard=get_main_keyboard())


@bot.on.raw_event(
    GroupEventType.MESSAGE_EVENT,
    MessageEvent,
    rules.PayloadRule({"cmd": "services"}),
)
async def handle_services(event: MessageEvent):
    lines = ["📋 **Наши услуги:**\n"]
    for s in services:
        lines.append(f"• {s['name']} — {s['price']}")
    text = "\n".join(lines) + "\n\n👇 Нажмите на услугу, чтобы узнать подробнее:"
    await event.edit_message(text, keyboard=get_services_keyboard(services))


@bot.on.raw_event(
    GroupEventType.MESSAGE_EVENT,
    MessageEvent,
    rules.PayloadRule({"cmd": "prices"}),
)
async def handle_prices(event: MessageEvent):
    lines = ["💰 **Прайс-лист:**\n"]
    for s in services:
        lines.append(f"• {s['name']} — {s['price']}")
    text = "\n".join(lines)
    await event.edit_message(text, keyboard=get_back_keyboard({"cmd": "main_menu"}))


@bot.on.raw_event(
    GroupEventType.MESSAGE_EVENT,
    MessageEvent,
    rules.PayloadRule({"cmd": "contact"}),
)
async def handle_contact(event: MessageEvent):
    await event.edit_message(
        "📞 **Связь с менеджером**\n\n"
        "Напишите нам — менеджер ответит в ближайшее время.\n"
        "Вы также можете написать на почту: info@detelbot.ru",
        keyboard=get_back_keyboard({"cmd": "main_menu"}),
    )


@bot.on.raw_event(
    GroupEventType.MESSAGE_EVENT,
    MessageEvent,
    rules.PayloadRule({"cmd": "service"}),
)
async def handle_service(event: MessageEvent):
    service_id = event.payload.get("id")
    service = next((s for s in services if s["id"] == service_id), None)
    if service:
        await event.edit_message(
            f"**{service['name']}**\n\n"
            f"{service['description']}\n\n"
            f"💰 **Цена:** {service['price']}",
            keyboard=get_back_keyboard({"cmd": "services"}),
        )


@bot.on.private_message()
async def handle_fallback(message: Message):
    text = "👋 Привет! Я — бот компании **DetelBot**.\n\nВыберите интересующий вас раздел:\n\n👇 Нажмите кнопку **«Начать»** внизу, чтобы открыть меню."
    await message.answer(text, keyboard=get_start_keyboard())
