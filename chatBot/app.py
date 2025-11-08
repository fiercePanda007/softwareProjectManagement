from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure Gemini API
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Use the correct model name - gemini-2.5-flash (latest and free)
model = genai.GenerativeModel('gemini-2.5-flash')

# Store conversation history
chat_session = model.start_chat(history=[])

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json['message']
        print(f"Received message: {user_message}")
        
        # Send message to Gemini
        response = chat_session.send_message(user_message)
        bot_reply = response.text
        
        print(f"Bot reply: {bot_reply}")
        
        return jsonify({"response": bot_reply})
    
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
