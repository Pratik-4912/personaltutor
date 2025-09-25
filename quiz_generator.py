import random

quiz_bank = {
    "math": [
        {"q": "What is 12 x 8?", "a": "96"},
        {"q": "What is the derivative of x^2?", "a": "2x"},
    ],
    "science": [
        {"q": "What is H2O commonly known as?", "a": "Water"},
        {"q": "What planet is known as the Red Planet?", "a": "Mars"},
    ],
    "english": [
        {"q": "What is the synonym of 'Happy'?", "a": "Joyful"},
        {"q": "Fill in the blank: She ____ going to school.", "a": "is"},
    ]
}

def generate_quiz(weak_topic, num_questions=2):
    return random.sample(quiz_bank.get(weak_topic, []), num_questions)
