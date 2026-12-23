
import streamlit as st
import requests
import pandas as pd

st.title("App Store Reviews Scraper")
st.write("Получение отзывов пользователей из App Store")

app_id = st.text_input("Введите App ID", "570060128")
country = st.selectbox("Выберите страну App Store", ["us", "gb", "ru", "de", "fr"])

if st.button("Получить отзывы"):
    base_url = "https://" + "itunes.apple.com/"
    url = base_url + country + "/rss/customerreviews/id=" + app_id + "/sortBy=mostRecent/page=1/json"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()
        reviews = data["feed"].get("entry", [])

        if not reviews:
            st.warning("Отзывы не найдены.")
        else:
            reviews_data = []

            for review in reviews:
                reviews_data.append({
                    "author": review["author"]["name"]["label"],
                    "rating": int(review["im:rating"]["label"]),
                    "content": review["content"]["label"],
                    "date": review["updated"]["label"]
                })

            df = pd.DataFrame(reviews_data)

            st.success(f"Получено отзывов: {len(df)}")
            st.dataframe(df)

            csv = df.to_csv(index=False).encode("utf-8-sig")

            st.download_button(
                "Скачать CSV",
                data=csv,
                file_name="app_store_reviews.csv",
                mime="text/csv"
            )

    except requests.RequestException as error:
        st.error(f"Ошибка запроса: {error}")
    except (ValueError, KeyError, TypeError) as error:
        st.error(f"Ошибка обработки ответа: {error}")
