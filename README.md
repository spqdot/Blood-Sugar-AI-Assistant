# Blood-Sugar-AI-Assistant
An interactive AI-powered chatbot built with Streamlit and LangChain that answers questions related to blood sugar, diabetes, insulin, diet, and overall glucose management. This project provides a modern, chat-style interface with adjustable AI parameters and a clean medical-themed UI.

📌 Features

💬 Chat-style AI interface

🧠 Powered by OpenAI (via LangChain)

🎛 Adjustable temperature and max tokens

🎨 Modern, responsive UI

🩺 Specialized in blood sugar & diabetes topics

🔐 Environment variable-based API key management

⚡ Fast and lightweight Streamlit deployment

🛠 Tech Stack

Python

Streamlit

LangChain

OpenAI API

dotenv

📂 Project Structure
blood-sugar-ai/
│
├── app.py
├── .env
├── requirements.txt
└── README.md
🚀 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/blood-sugar-ai.git
cd blood-sugar-ai
2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt

If you don't have a requirements.txt, create one with:

streamlit
langchain
langchain-openai
python-dotenv
openai
4️⃣ Add OpenAI API Key

Create a .env file in your root directory:

OPENAI_API_KEY=your_openai_api_key_here
5️⃣ Run the Application
streamlit run app.py

The app will open in your browser at:

http://localhost:8501
🎨 UI Preview

The app includes:

Gradient background

Chat bubbles (user & assistant)

Sidebar controls for AI creativity

Clean medical theme

Dark mode compatibility

⚙️ Configuration

You can adjust:

Temperature → Controls creativity (0 = focused, 1 = creative)

Max Tokens → Controls response length

🩺 Use Cases

General blood sugar questions

Diabetes awareness

Insulin understanding

Diet and nutrition guidance

Educational demonstrations

Healthcare AI prototypes

⚠️ Disclaimer

This application is for educational purposes only.
It does not replace professional medical advice.
Always consult a qualified healthcare provider for medical concerns.

🌟 Future Improvements

Blood sugar trend visualization

User authentication

Chat history database storage

Mobile optimization

Deployment on Streamlit Cloud

Advanced medical fine-tuning


