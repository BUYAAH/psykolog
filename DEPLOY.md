# Deploy to PythonAnywhere

Domain: `julierahbekpsykolog.dk`. Repo: `github.com/<github-user>/psykolog`.

> A custom domain requires a paid PythonAnywhere plan (Hacker or above).

## 1. Clone and create virtualenv (Bash console on PythonAnywhere)

```bash
git clone https://github.com/<github-user>/psykolog.git ~/psykolog
cd ~/psykolog
mkvirtualenv --python=python3.13 psykolog-venv
pip install -r requirements.txt
```

## 2. Create `.env`

```bash
cp .env.example .env
python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
nano .env   # paste the key into SECRET_KEY, keep DEBUG=False
```

## 3. Database and static files

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

## 4. Web tab

1. **Add a new web app** → *Manual configuration* → Python 3.13, using the domain `www.julierahbekpsykolog.dk`.
2. **Virtualenv:** `/home/<pa-user>/.virtualenvs/psykolog-venv`
3. **Source code:** `/home/<pa-user>/psykolog`
4. **Static files mappings:**

   | URL       | Directory                                   |
   |-----------|---------------------------------------------|
   | `/static/` | `/home/<pa-user>/psykolog/staticfiles` |
   | `/media/`  | `/home/<pa-user>/psykolog/media`       |

5. **WSGI configuration file** (link in the Web tab): replace its content with:

   ```python
   import os
   import sys

   path = "/home/<pa-user>/psykolog"
   if path not in sys.path:
       sys.path.insert(0, path)

   os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

   `.env` is loaded by `settings.py`, so no secrets go in this file.

6. **Security:** enable *Force HTTPS* and set up the Let's Encrypt certificate.
7. **DNS** at your domain registrar: a CNAME for `www` pointing to the value PythonAnywhere shows. For the bare domain `julierahbekpsykolog.dk`, use the registrar's redirect to `www`.
8. Click **Reload**.

## Updates later

```bash
cd ~/psykolog
git pull
workon psykolog-venv
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

Then click **Reload** in the Web tab.

## HSTS

`SECURE_HSTS_SECONDS` starts at 3600 (1 hour). Once HTTPS is confirmed working, raise it to `31536000` in `.env`.
