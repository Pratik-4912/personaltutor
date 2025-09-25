import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from backend.quiz_generator import generate_quiz
from backend.supabase_db import save_performance, get_weak_topics

st.title("📚 Personalized AI Tutoring System")

student = st.text_input("Enter your name:")

if student:
    st.write(f"Welcome, {student}!")

    if st.button("Start Quiz"):
        weak_topics = get_weak_topics(student)
        if not weak_topics:
            st.info("No weak topics yet. Starting with 'math'.")
            weak_topics = ["math"]

        topic = weak_topics[0]
        st.subheader(f"Quiz on {topic}")
        quiz = generate_quiz(topic)

        score = 0
        for q in quiz:
            answer = st.text_input(q["q"])
            if st.button(f"Check: {q['q']}"):
                if answer.strip().lower() == q["a"].lower():
                    st.success("Correct ✅")
                    score += 1
                else:
                    st.error(f"Wrong ❌ (Correct: {q['a']})")

        save_performance(student, topic, (score/len(quiz))*100)
        st.success(f"Your score for {topic}: {score}/{len(quiz)}")
