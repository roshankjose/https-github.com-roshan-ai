
import os
import django
from django.conf import settings
from django.test import RequestFactory
import json

# Configure Django settings manually if not already configured
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_electricity.settings')
django.setup()

from recommendations.views import advice_view

def test_advice_endpoint():
    factory = RequestFactory()
    request = factory.get('/advice/')
    response = advice_view(request)
    
    print(f"Status Code: {response.status_code}")
    print("Content:")
    print(json.dumps(json.loads(response.content), indent=2))

if __name__ == "__main__":
    test_advice_endpoint()
