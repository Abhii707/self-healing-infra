# webhook.py
@"
from flask import Flask, request
import subprocess

app = Flask(__name__)

@app.route('/', methods=['POST'])
def webhook():
    data = request.json
    print("Alert received:", data)
    # Execute Ansible playbook
    subprocess.run(['ansible-playbook', 'ansible/restart_nginx.yml'])
    return "Alert received and Ansible playbook executed"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
"@ | Out-File -Encoding utf8 webhook\webhook.py
