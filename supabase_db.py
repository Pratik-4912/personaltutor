from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()  # Load .env file

# Setup Supabase (get URL and Key from https://supabase.com)
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def save_performance(student_name, topic, score):
    supabase.table("student_performance").insert({
        "student_name": student_name,
        "topic": topic,
        "score": score
    }).execute()

def get_weak_topics(student_name):
    data = supabase.table("student_performance").select("*").eq("student_name", student_name).execute()
    if not data.data:
        return []
    topic_scores = {}
    for record in data.data:
        topic = record["topic"]
        score = record["score"]
        topic_scores[topic] = topic_scores.get(topic, []) + [score]
    avg_scores = {t: sum(v)/len(v) for t,v in topic_scores.items()}
    weak_topics = [t for t,s in avg_scores.items() if s < 50]
    return weak_topics
