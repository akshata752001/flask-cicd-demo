from app import app
def test_home():
client = app.test_client()
response = client.get(&quot;/&quot;)
assert response.status_code == 200