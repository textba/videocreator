from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from openai import OpenAI
import os
from dotenv import load_dotenv
import markdown
from pygments import highlight
from pygments.lexers import get_lexer_by_name, guess_lexer
from pygments.formatters import HtmlFormatter
import re
import requests

# Load environment
load_dotenv()

app = Flask(__name__)
CORS(app)

# OpenAI Configuration
openai_client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-4o')

# Video Creator API
VIDEO_API_URL = "http://127.0.0.1:5000/api/generate-video"

# WordPress Configuration
WORDPRESS_URL = os.getenv('WORDPRESS_URL', 'https://nathanlegakis.com')
WORDPRESS_USERNAME = os.getenv('WORDPRESS_USERNAME', 'api')
WORDPRESS_APP_PASSWORD = os.getenv('WORDPRESS_APP_PASSWORD')

@app.route('/')
def index():
    return render_template('unified.html')

@app.route('/ask', methods=['POST'])
def ask_chatgpt():
    try:
        data = request.json
        question = data.get('question', '')
        
        if not question:
            return jsonify({'error': 'No question provided'}), 400
        
        response = openai_client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Provide clear, concise answers with code examples when relevant."},
                {"role": "user", "content": question}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        answer = response.choices[0].message.content
        
        # Convert markdown to HTML with syntax highlighting
        html_answer = markdown_to_html_with_syntax(answer)
        
        return jsonify({
            'answer': html_answer,
            'raw': answer
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/create-video', methods=['POST'])
def create_video():
    """Forward video creation to the video creator API"""
    try:
        data = request.json
        
        # Forward to video creator API with longer timeout for TTS generation
        response = requests.post(VIDEO_API_URL, json=data, timeout=300)  # 5 minutes
        result = response.json()
        
        return jsonify(result)
    
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Video generation timed out. Try shorter text or check video creator logs.'}), 500
    except requests.exceptions.ConnectionError:
        return jsonify({'error': 'Could not connect to video creator. Make sure it is running on port 5000.'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/upload-to-wordpress', methods=['POST'])
def upload_to_wordpress():
    """Upload content to WordPress"""
    try:
        data = request.json
        content = data.get('content', '')
        title = data.get('title', 'Untitled Post')
        
        if not WORDPRESS_APP_PASSWORD:
            return jsonify({'error': 'WordPress credentials not configured'}), 500
        
        wp_endpoint = f"{WORDPRESS_URL}/wp-json/wp/v2/posts"
        auth = (WORDPRESS_USERNAME, WORDPRESS_APP_PASSWORD)
        
        post_data = {
            'title': title,
            'content': content,
            'status': 'draft'
        }
        
        response = requests.post(wp_endpoint, json=post_data, auth=auth)
        
        if response.status_code == 201:
            post = response.json()
            return jsonify({
                'success': True,
                'post_id': post['id'],
                'post_url': post['link'],
                'edit_url': f"{WORDPRESS_URL}/wp-admin/post.php?post={post['id']}&action=edit"
            })
        else:
            return jsonify({'error': f'WordPress error: {response.text}'}), response.status_code
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def markdown_to_html_with_syntax(md_text):
    """Convert markdown to HTML with syntax highlighting"""
    
    def highlight_code(match):
        lang = match.group(1) or ''
        code = match.group(2)
        
        try:
            if lang:
                lexer = get_lexer_by_name(lang, stripall=True)
            else:
                lexer = guess_lexer(code)
            
            formatter = HtmlFormatter(style='monokai', noclasses=True, cssclass='codehilite')
            highlighted = highlight(code, lexer, formatter)
            
            return f'<pre><code class="language-{lang}">{highlighted}</code></pre>'
        except:
            return f'<pre><code>{code}</code></pre>'
    
    # Replace code blocks
    pattern = r'```(\w+)?\n(.*?)```'
    md_text = re.sub(pattern, highlight_code, md_text, flags=re.DOTALL)
    
    # Convert remaining markdown
    html = markdown.markdown(md_text, extensions=['extra', 'codehilite'])
    
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
