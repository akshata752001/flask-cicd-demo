from flask import Flask
app = Flask(__name__)
@app.route(&quot;/&quot;)
def home():
return &quot;Hello from GitHub Actions CI/CD&quot;
if __name__ == &quot;__main__&quot;:
app.run(host=&quot;0.0.0.0&quot;, port=80)