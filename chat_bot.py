import spacy

# Загрузка модели spaCy для русского языка
nlp = spacy.load("ru_core_news_sm")

responses = {
    "привет": "Привет! Как могу помочь?",
    "погода": "Сейчас посмотрю... Идет дождь.",
    "как дела": "У меня все отлично! А у вас?",
}


def get_response(user_input):
    user_input = user_input.strip().lower()
    doc = nlp(user_input)

    # Извлечение лемм и токенов
    lemmas = [token.lemma_ for token in doc]

    for key in responses:
        if key in lemmas:
            return responses[key]
    return "Извините, я не понял ваш вопрос."


if __name__ == "__main__":
    print(
        "Добро пожаловать в чатбот Синергии!",
        '\nДля выхода напишите "выйти".',
    )

    try:
        while input_string := input(">>>>"):
            input_string = input_string.strip().lower()

            if input_string in ("выйти", "выход"):
                break

            response = get_response(input_string)
            print(response)

    except KeyboardInterrupt:
        pass

    print("\nДо свидания!")
