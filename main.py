import numpy as np
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta

# Настройка страницы
st.set_page_config(
    page_title="Адмирал - Аналитика",
    page_icon="🏕️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Заголовок
st.markdown('<h1 class="main-header">🏕️ Эко-парк "Адмирал"</h1>',
            unsafe_allow_html=True)

# Боковая панель с фильтрами
with st.sidebar:
    st.header("🔍 Фильтры")

    # Период
    period = st.selectbox(
        "Период",
        ["Сегодня", "Неделя", "Месяц", "Квартал", "Год", "Произвольный"]
    )

    if period == "Произвольный":
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("От", datetime.now() - timedelta(days=30))
        with col2:
            end_date = st.date_input("До", datetime.now())

    # Категории услуг
    categories = st.multiselect(
        "Категории услуг",
        ["Размещение", "SPA и бани", "Мероприятия", "Детский отдых", "Активный отдых"],
        default=["Размещение", "SPA и бани"]
    )

    # Конкретные услуги
    services = st.multiselect(
        "Конкретные услуги",
        ["Коттедж", "Номер в гостинице", "Сауна", "Баня на дровах",
         "Концерт-холл", "Детский замок", "Прокат снегоходов"]
    )

    st.divider()

    # Кнопка обновления
    if st.button("🔄 Обновить данные", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

# Основная область
# Метрики в три колонки
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Общая выручка", "2 456 780 ₽", "+15.2%")
with col2:
    st.metric("Загрузка объектов", "78%", "-3.1%")
with col3:
    st.metric("Средний чек", "4 890 ₽", "+7.3%")
with col4:
    st.metric("Кол-во бронирований", "342", "+5.6%")

# Два графика в ряд
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Выручка по категориям")
    # Здесь будет график из твоих данных
    df_categories = pd.DataFrame({
        'Категория': ['Размещение', 'SPA', 'Мероприятия', 'Детский'],
        'Выручка': [1200000, 850000, 650000, 450000]
    })
    fig = px.pie(df_categories, values='Выручка', names='Категория')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📈 Динамика по дням")
    # График временного ряда
    dates = pd.date_range(start='2026-01-01', end='2026-02-18', freq='D')
    df_daily = pd.DataFrame({
        'Дата': dates,
        'Бронирования': np.random.randint(10, 50, size=len(dates))
    })
    fig = px.line(df_daily, x='Дата', y='Бронирования')
    st.plotly_chart(fig, use_container_width=True)

# Таблица с детализацией
st.subheader("📋 Детализация по услугам")
df_detail = pd.DataFrame({
    'Услуга': ['Коттедж', 'Сауна', 'Концерт-холл', 'Детский замок'],
    'Бронирований': [45, 78, 12, 34],
    'Выручка': [675000, 234000, 480000, 170000],
    'Средний чек': [15000, 3000, 40000, 5000],
    'Загрузка %': [82, 91, 45, 67]
})
st.dataframe(df_detail, use_container_width=True)

# Экспорт данных
with st.expander("📥 Экспорт данных"):
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Скачать как CSV"):
            # Здесь код для экспорта
            st.success("Файл готов к скачиванию!")
    with col2:
        if st.button("Скачать как Excel"):
            st.success("Файл готов к скачиванию!")
