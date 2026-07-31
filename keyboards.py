from vkbottle import Keyboard, KeyboardButtonColor, Text, Callback


def get_start_keyboard() -> str:
    kb = Keyboard(one_time=False)
    kb.add(Text("🚀 Начать", payload={"cmd": "start"}), color=KeyboardButtonColor.POSITIVE)
    return str(kb)


def get_main_keyboard() -> str:
    kb = Keyboard(inline=True)
    kb.add(Callback("📋 Услуги", payload={"cmd": "services"}), color=KeyboardButtonColor.PRIMARY)
    kb.row()
    kb.add(Callback("💰 Прайс-лист", payload={"cmd": "prices"}), color=KeyboardButtonColor.PRIMARY)
    kb.row()
    kb.add(Callback("📞 Связь с менеджером", payload={"cmd": "contact"}), color=KeyboardButtonColor.PRIMARY)
    return str(kb)


def get_services_keyboard(services: list[dict]) -> str:
    kb = Keyboard(inline=True)
    for s in services:
        kb.add(Callback(s["name"], payload={"cmd": "service", "id": s["id"]}), color=KeyboardButtonColor.PRIMARY)
        kb.row()
    kb.add(Callback("🔙 Назад", payload={"cmd": "main_menu"}), color=KeyboardButtonColor.NEGATIVE)
    return str(kb)


def get_back_keyboard(payload: dict) -> str:
    kb = Keyboard(inline=True)
    kb.add(Callback("🔙 Назад", payload=payload), color=KeyboardButtonColor.NEGATIVE)
    return str(kb)
