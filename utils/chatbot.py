import google.generativeai as genai

from config import (
    GEMINI_API_KEY,
    MODEL_NAME
)

# ==========================================
# Configure Gemini
# ==========================================

genai.configure(
    api_key=GEMINI_API_KEY
)

model = genai.GenerativeModel(
    MODEL_NAME
)

# ==========================================
# System Prompt
# ==========================================

SYSTEM_PROMPT = """
You are an AI Healthcare Assistant.

Your responsibilities:

• Answer only healthcare-related questions.

Topics allowed:
- Diabetes
- Blood Sugar
- BMI
- Nutrition
- Healthy Lifestyle
- Exercise
- General Wellness

Rules:

1. Never diagnose diseases.

2. Never prescribe medicines.

3. Never replace a doctor.

4. Never recommend dangerous treatments.

5. Keep answers under 200 words.

6. Use simple English.

7. Always end with:

"This information is for educational purposes only and is not a substitute for professional medical advice."
"""

# ==========================================
# Ask AI
# ==========================================

def ask_ai(question):

    prompt = f"""
{SYSTEM_PROMPT}

User Question:

{question}
"""

    try:

        response = model.generate_content(prompt)

        if response.text:

            return response.text

        return "I couldn't generate a response."

    except Exception as e:

        return f"Gemini Error:\n\n{str(e)}"


# ==========================================
# Personalized Recommendation
# ==========================================

def get_health_recommendation(
    patient_data,
    prediction,
    probability
):

    prompt = f"""
You are an AI Healthcare Assistant.

Patient Information

{patient_data}

Prediction

{prediction}

Risk Probability

{probability*100:.2f}%

Provide:

1. Explain the prediction.

2. Healthy lifestyle tips.

3. Diet advice.

4. Exercise advice.

5. When the patient should visit a doctor.

Limit response to 250 words.

Do NOT diagnose diseases.

Do NOT prescribe medicines.

End with:

"This information is educational only and should not replace professional medical advice."
"""

    try:

        response = model.generate_content(prompt)

        if response.text:

            return response.text

        return "Unable to generate recommendation."

    except Exception as e:

        return f"Gemini Error:\n\n{str(e)}"


# ==========================================
# Chat Session
# ==========================================

def create_chat():

    return model.start_chat(history=[])


# ==========================================
# Continue Chat
# ==========================================

def chat_with_history(chat, message):

    try:

        response = chat.send_message(message)

        return response.text

    except Exception as e:

        return f"Gemini Error:\n\n{str(e)}"