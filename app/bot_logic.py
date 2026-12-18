def get_bot_response(text: str) -> str:
    text_lower = text.lower()

    if "привет" in text_lower or "здравствуйте" in text_lower:
        return "Здравствуйте! Чем могу помочь?"
    if "доставка" in text_lower:
        return "Доставка занимает 2–3 рабочих дня."
    if "оплата" in text_lower:
        return "Мы принимаем карты, наличные и онлайн-кошельки."
    if "возврат" in text_lower:
        return "Возврат возможен в течение 14 дней при сохранении чека."
    if "спасибо" in text_lower:
        return "Всегда пожалуйста!"
    if "пока" in text_lower:
        return "До свидания! Хорошего дня!"

    return "Извините, я не понял вопрос. Попробуйте спросить о доставке, оплате или возврате."
