import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="JobMatch AI", page_icon="🧠")
st.title("🧠 JobMatch AI")
st.write("Умный помощник для поиска работы")

# Пример вакансий
vacancies = [
    {"title": "Python Developer", "description": "Требуется знание Python, Django, SQL, Git"},
    {"title": "Data Analyst", "description": "Нужен опыт работы с Python, Pandas, SQL, визуализацией данных"},
    {"title": "Machine Learning Engineer", "description": "Требуется Python, scikit-learn, TensorFlow, опыт с нейросетями"},
    {"title": "Frontend Developer", "description": "Знание JavaScript, React, HTML, CSS"},
    {"title": "Project Manager", "description": "Опыт управления проектами, Agile, Scrum, коммуникация"},
]

df = pd.DataFrame(vacancies)

st.subheader("Загрузите ваше резюме (текстом)")
resume = st.text_area("Вставьте текст резюме сюда:", height=200)

if st.button("Найти подходящие вакансии") and resume.strip():
    # Объединяем резюме + описания вакансий
    texts = [resume] + df["description"].tolist()
    
    # TF-IDF + косинусное сходство
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(texts)
    
    # Считаем сходство резюме со всеми вакансиями
    cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    
    df["similarity"] = cosine_sim
    results = df.sort_values(by="similarity", ascending=False)
    
    st.subheader("Рекомендуемые вакансии:")
    for i, row in results.iterrows():
        st.write(f"**{row['title']}** — совпадение: {row['similarity']*100:.1f}%")
        st.write(row["description"])
        st.write("---")
else:
    st.info("Вставьте текст резюме и нажмите кнопку")
