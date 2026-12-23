# App Store Reviews Scraper

Python-приложение для получения отзывов пользователей из Apple App Store с возможностью просмотра и экспорта данных в CSV.

## Возможности

- Получение отзывов по App ID.
- Выбор страны App Store.
- Отображение отзывов в виде таблицы.
- Получение рейтинга, автора, текста и даты отзыва.
- Экспорт полученных отзывов в CSV.

## Демонстрация

**Результат тестирования:** успешно получено 50 отзывов из App Store. Экспорт CSV проверен.

**Онлайн-версия:** [Открыть приложение](https://ivan95487-app-store-reviews-scraper-app-dzoais.streamlit.app/)

### Работа приложения

![Результат работы приложения](images/app-results.png)

### Полученный CSV-файл

![Пример CSV-файла](images/csv-results.png)

## Используемые технологии

- Python
- Streamlit
- Requests
- Pandas

## Структура проекта

```text
app-store-reviews-scraper/
├── app.py
├── requirements.txt
└── README.md
```

## Установка и запуск

Клонирование репозитория:

```bash
git clone https://github.com/Ivan95487/app-store-reviews-scraper.git
```

Переход в папку проекта:

```bash
cd app-store-reviews-scraper
```

Установка зависимостей:

```bash
pip install -r requirements.txt
```

Запуск приложения:

```bash
streamlit run app.py
```

## Использование ИИ

При разработке проекта использовалась нейросеть для генерации и доработки кода, объяснения технических решений и помощи в отладке.

Автор самостоятельно запускал приложение, проверял его работу и тестировал экспорт данных в CSV. Проект также показывает умение работать с нейросетями.

## Автор

GitHub: [Ivan95487](https://github.com/Ivan95487)
