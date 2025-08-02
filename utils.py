from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup

def validate_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

def parse_form(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        forms = soup.find_all('form')
        
        form_data = {}
        for form in forms:
            for input_tag in form.find_all('input'):
                name = input_tag.get('name')
                if name:
                    form_data[name] = input_tag.get('value', '')
        
        return form_data if form_data else None
    except:
        return None

def colorize(text, color):
    colors = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'magenta': '\033[95m',
        'cyan': '\033[96m',
        'white': '\033[97m',
        'reset': '\033[0m'
    }
    return f"{colors.get(color, '')}{text}{colors['reset']}"