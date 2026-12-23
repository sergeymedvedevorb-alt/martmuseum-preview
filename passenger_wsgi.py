import os
import site
import sys
from pathlib import Path

app = Path("/var/www/u3713487/data/mart-release-5dc869d")
site.addsitedir(str(app / ".venv/lib/python3.12/site-packages"))
sys.path.insert(0, str(app))

os.environ["DJANGO_SETTINGS_MODULE"] = "museum.settings_regru"
os.environ["DJANGO_SECRET_KEY"] = (app / ".django-secret").read_text().strip()
os.environ["DJANGO_ALLOWED_HOSTS"] = "martmuseum.ru,www.martmuseum.ru"
os.environ["DJANGO_CSRF_TRUSTED_ORIGINS"] = "https://martmuseum.ru,https://www.martmuseum.ru"
os.environ["DJANGO_DEBUG"] = "0"
os.environ["DJANGO_HTTPS"] = "1"

from museum.wsgi import application
