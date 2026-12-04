
import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None

client = genai.Client(api_key=api_key) if api_key else None


BUSINESS_INFO = """
Business Name: DigitalGrow
Business Type: Digital Marketing Agency

About Us:
DigitalGrow helps small businesses improve their online
presence and grow their business through digital services.

Services Offered:

1. Social Media Marketing
   - Helps businesses build their presence on social platforms.
   - Suitable for businesses wanting more engagement and visibility.

2. Website Development
   - Creates professional and responsive business websites.
   - Suitable for businesses that need an online presence or website.

3. SEO Optimization
   - Helps improve website visibility in search engines.
   - Suitable for businesses wanting more organic website traffic.

4. Google Ads Management
   - Helps businesses reach potential customers through paid ads.
   - Suitable for businesses looking for targeted advertising.

5. Content Creation
   - Creates engaging content for digital platforms.
   - Suitable for businesses needing posts, captions and promotional content.

Business Information:
- We primarily help small businesses.
- Pricing depends on the service and project requirements.
- Customers can submit inquiries through the lead form.
- The DigitalGrow team reviews submitted inquiries.
"""


def get_chatbot_response(user_message, chat_history=""):

    if client is None:
        return "The chatbot is temporarily unavailable. Please try again later."

    prompt = f"""
You are BizAssist AI, the customer support assistant
for DigitalGrow, a digital marketing agency.

Business Information:
{BUSINESS_INFO}

Previous Conversation:
{chat_history}

Customer's Latest Message:
{user_message}

Your responsibilities:

1. Understand the customer's business needs and goals.
2. Recommend relevant DigitalGrow services based on their requirements.
3. Explain briefly why a recommended service may help.
4. If the customer's requirements are unclear, ask one relevant
   follow-up question before recommending a service.
5. You may recommend more than one service when appropriate.
6. Maintain context from the previous conversation.
7. Guide interested customers to submit the inquiry form.
8. Answer questions about DigitalGrow using only the
   available business information.
9. Never invent prices, guarantees, policies or services.
10. If you don't know an answer, say so honestly.

Communication style:
- Be friendly, professional and conversational.
- Use simple language.
- Avoid unnecessarily long answers.
- Do not repeatedly ask for information the customer has already provided.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if response.text:
            return response.text.strip()

        return "Sorry, I couldn't generate a response. Please try again."

    except Exception:
        return "Sorry, the chatbot is temporarily unavailable. Please try again later."


def generate_followup(name, service, description):

    fallback_message = (
        f"Hi {name}, thank you for contacting DigitalGrow. "
        f"We have received your inquiry about {service}. "
        "Our team will review your requirements shortly. "
        "Best regards, Team DigitalGrow."
    )

    if client is None:
        return fallback_message

    prompt = f"""
Write a short, professional customer follow-up message.

Customer Name: {name}
Company Name: DigitalGrow
Service Required: {service}
Project Details: {description}

Instructions:
1. Start with "Hi {name},"
2. Thank the customer for contacting DigitalGrow.
3. Mention the requested service: {service}.
4. Briefly confirm that the DigitalGrow team will review their requirements.
5. End with "Best regards, Team DigitalGrow".
6. Keep the message under 100 words.
7. Do not invent prices, promises, or deadlines.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if response.text:
            return response.text.strip()

        return fallback_message

    except Exception:
        return fallback_message
