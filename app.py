from flask import Flask, request, render_template
from dotenv import load_dotenv
import os
from openai import OpenAI

app = Flask(__name__)

# Load environment variables from .env file
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise ValueError("OPENROUTER_API_KEY not found in environment variables. Check your .env file.")
client = OpenAI(
    api_key=api_key,
    base_url="http://localhost:11434/v1"
)

TASKS = {
    'summarize': 'Summarize: ',
    'translate': 'Translate to French: ',
    'explain': 'Explain Like I\'m 5: ',
    'keywords': 'Extract Keywords: ',
    'generate': 'Generate Python Code: '
}


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        user_input = request.form['text']
        task = request.form['task']
        instruction = TASKS.get(task, '') + user_input
        print(f"Processing: Task={task}, Input={user_input}, Instruction={instruction}")  # Debug

        try:
            response = client.chat.completions.create(
                #model="meta-llama/llama-3.1-8b-instruct:free",
                #model="deepseek/deepseek-r1-distill-llama-8b:free",
                #model="meta-llama/llama-3.2-1b-instruct:free",
                model="deepseek-r1:8b",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": instruction}
                ],
                max_tokens=1024
            )
            result = response.choices[0].message.content.strip()
            print(f"API Response: {result}")  # Debug
        except Exception as e:
            result = f"Error: {str(e)}"
            print(f"API Error: {str(e)}")  # Debug

    return render_template('index.html', result=result)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)