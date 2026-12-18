import random
from datetime import datetime


def get_bot_response(text: str) -> str:
    text_lower = text.lower().strip()

    greetings = ["привет", "здравствуйте", "хай", "добрый день", "добрый вечер", "ку"]
    if any(word in text_lower for word in greetings):
        return random.choice([
            "Здравствуйте! Я бот поддержки. Чем могу помочь?",
            "Привет! Задайте вопрос о доставке, оплате или возврате.",
            "Добрый день! Готов ответить на ваши вопросы."
        ])

    if "как дела" in text_lower or "как ты" in text_lower:
        return random.choice([
            "У меня всё отлично, я же программа! А как ваши дела?",
            "Работаю в штатном режиме. Спасибо, что спросили!"
        ])

    if "доставка" in text_lower or "курьер" in text_lower or "срок" in text_lower:
        return random.choice([
            "Доставка занимает 2–3 рабочих дня.",
            "Обычно доставка занимает от 2 до 3 дней в зависимости от региона."
        ])

    if "оплата" in text_lower or "плат" in text_lower or "карта" in text_lower:
        return "Мы принимаем карты, наличные и онлайн-кошельки."

    if "возврат" in text_lower or "вернуть" in text_lower or "обмен" in text_lower:
        return "Возврат возможен в течение 14 дней при сохранении чека."

    if "спасибо" in text_lower or "благодар" in text_lower:
        return random.choice([
            "Всегда пожалуйста!",
            "Рад помочь!",
            "Обращайтесь, если возникнут ещё вопросы!"
        ])

    if "пока" in text_lower or "до свидания" in text_lower:
        return random.choice([
            "До свидания! Хорошего дня!",
            "Пока! Буду ждать вас снова."
        ])

    if "время" in text_lower or "дата" in text_lower or "число" in text_lower:
        return f"Сейчас {datetime.now().strftime('%H:%M')}, сегодня {datetime.now().strftime('%d.%m.%Y')}."

    if "помощь" in text_lower or "что умеешь" in text_lower or "команды" in text_lower:
        return "Я могу рассказать о доставке, оплате, возврате, подсказать текущее время. Просто спросите!"

    return "Извините, я не понял вопрос. Попробуйте спросить о доставке, оплате или возврате."