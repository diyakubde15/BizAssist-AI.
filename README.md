# BizAssist AI – AI-Powered Business Automation Assistant

## 1. Project Overview

BizAssist AI is an AI-powered business assistant developed for DigitalGrow. It helps businesses interact with customers, collect inquiries, manage leads and generate personalized follow-up messages using Artificial Intelligence.

The application integrates Google's Gemini API to provide intelligent chatbot responses and automatically generate follow-up messages based on customer requirements.

The system also provides an admin dashboard to view and manage submitted inquiries.

## 2. Features

### AI Chatbot
- Answers business-related questions.
- Uses Google's Gemini API to generate intelligent responses.
- Maintains conversation history during the chat session.

### Lead Capture System
- Allows customers to submit their details through an inquiry form.
- Collects name, email, phone number, required service, estimated budget and project description.
- Validates required information before submission.

### Data Storage
- Stores customer inquiries in an SQLite database.
- Allows stored inquiry records to be retrieved and managed.

### Automated AI Follow-up
- Automatically generates a personalized follow-up message after successful inquiry submission.
- Uses the customer's selected service and requirements to generate a relevant response.
- Displays the generated message in the application.

### Find My Inquiries
- Allows users to search for their submitted inquiries using their email address.
- Displays the matching inquiry information.

### Admin Dashboard
- Protected by an admin password.
- Displays submitted customer inquiries.
- Allows the admin to manage inquiry statuses.
- Supports inquiry cancellation requests.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application framework |
| Google Gemini API | LLM integration and AI response generation |
| SQLite | Database for storing inquiries |
| Pandas | Data handling |
| Python-dotenv | Environment variable management |
| GitHub | Source code management |
| Streamlit Community Cloud | Application deployment |

## 4. Project Structure

```text
BizAssist/
│
├── app.py
├── chatbot.py
├── database.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

### File Description

- `app.py` – Main Streamlit application containing the different pages and user interface.
- `chatbot.py` – Handles Gemini API integration and AI-generated responses.
- `database.py` – Handles SQLite database operations such as adding, retrieving, updating and deleting inquiries.
- `requirements.txt` – Contains the Python dependencies required by the application.
- `.env` – Stores environment variables and sensitive configuration values.
- `.gitignore` – Prevents sensitive and unnecessary files from being uploaded to GitHub.

## 5. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/diyakubde15/BizAssist-AI.git
```

### Step 2: Open the Project Folder

```bash
cd BizAssist-AI
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_gemini_api_key
ADMIN_PASSWORD=your_admin_password
```

Replace the placeholder values with your own credentials.

**Important:** Never share your API key or upload your `.env` file to GitHub.

### Step 5: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 6. Application Workflow

1. The user opens the BizAssist AI application.
2. The user can interact with the AI chatbot to ask business-related questions.
3. The customer submits an inquiry through the Lead Capture form.
4. The inquiry details are stored in the SQLite database.
5. Gemini generates a personalized follow-up message automatically.
6. Users can search for their inquiries using their email address.
7. The admin logs in to view and manage customer inquiries.

## 7. AI / LLM Integration

BizAssist AI uses Google's Gemini API to integrate a Large Language Model (LLM) into the application.

The LLM is used for:
- Generating chatbot responses.
- Understanding customer requirements provided in inquiries.
- Generating personalized follow-up messages.

The project uses an existing LLM through an API rather than training a custom language model.

## 8. Deployment

The application is deployed using **Streamlit Community Cloud**.

- Source Code: https://github.com/diyakubde15/BizAssist-AI
- Live Application:https://bizassist-ai-rvqyjvcunhu2rc3gbacosm.streamlit.app/

Sensitive configuration values are stored in Streamlit Secrets for the deployed application.

## 9. Future Enhancements

- Email notifications for new customer inquiries.
- OTP-based verification for customer inquiry lookup.
- Integration with a persistent cloud database.
- Advanced lead analytics and reporting.
- Improved chatbot context and conversation handling.

## 10. Conclusion

BizAssist AI demonstrates how Artificial Intelligence, Large Language Models, database management and automation workflows can be combined to create a business assistant.

The application simplifies customer inquiry collection, AI-powered interaction, follow-up generation and lead management through a single web-based platform.

## Project Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Application]

    B --> C[AI Chatbot]
    B --> D[Lead Capture Form]
    B --> E[Inquiry Lookup]
    B --> F[Admin Dashboard]

    C --> G[Gemini API]
    G --> C

    D --> H[AI Follow-up Generation]
    H --> I[Gemini API]
    D --> J[SQLite Database]

    E --> J
    F --> J
    F --> K[Manage Inquiry Status]
```

