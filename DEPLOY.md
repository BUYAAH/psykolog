# Deploy to PythonAnywhere

Domain: `julierahbekpsykolog.dk`. Repo: `github.com/BUYAAH/psykolog`.
Replace `<pa-user>` below with your PythonAnywhere username.

> A custom domain requires a paid PythonAnywhere plan (Hacker or above).
> Recommended order: get the site working on `<pa-user>.pythonanywhere.com` first (steps 1–5),
> then move the domain (step 6). The old site keeps running until DNS is switched.

## 1. Clone and create virtualenv (Bash console on PythonAnywhere)

```bash
git clone https://github.com/BUYAAH/psykolog.git ~/psykolog
cd ~/psykolog
mkvirtualenv --python=python3.13 psykolog-venv
pip install -r requirements.txt
```

If the repo is private, `git clone` asks for a username and password. Use your GitHub username and a
[personal access token](https://github.com/settings/tokens) (read-only "Contents" access to this repo) as the password.

## 2. Create `.env`

```bash
cp .env.example .env
python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
nano .env
```

- Paste the key into `SECRET_KEY` and keep `DEBUG=False`.
- Replace `<pa-user>` in `ALLOWED_HOSTS` with your username.

## 3. Database, users and static files

```bash
python manage.py migrate            # also fills in all page texts (migration core 0002)
python manage.py createsuperuser    # your own admin account
python manage.py collectstatic --noinput
python manage.py check --deploy     # expect only the two HSTS warnings
```

**Julie's account:** log in at `/admin/` and add a user for her.
- Tick **Staff status**, but not superuser.
- Give her the permissions for the `core` models: Hjemmesidens tekster, Emner, Ydelser, Priser, Trin and Spørgsmål og svar.

## 4. Web tab

1. **Add a new web app** → *Manual configuration* → Python 3.13.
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

6. **Security:** turn on *Force HTTPS*.
7. Click **Reload**.

## 5. Test on `https://<pa-user>.pythonanywhere.com`

- Check the page on desktop and on a phone: the burger menu, the FAQ accordion and the "Ring" button.
- Log in at `/admin/` and change a text to see that it updates.
- If something fails, look at the **error log** link in the Web tab.

## 6. Move the domain

1. In the Web tab, add the domain `www.julierahbekpsykolog.dk` (on a paid plan you can rename the app or add a new one with the same settings).
2. **DNS** at your domain registrar: a CNAME for `www` pointing to the value PythonAnywhere shows. For the bare domain `julierahbekpsykolog.dk`, use the registrar's redirect to `www`.
3. Once DNS works: set up the **Let's Encrypt** certificate in the Web tab, and keep *Force HTTPS* on.
4. Click **Reload**.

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

Note: texts Julie edits in the admin live in the database (`db.sqlite3` on the server), not in git. A `git pull` never overwrites them.
Back up `db.sqlite3` now and then (PythonAnywhere's *Files* tab → download).

## HSTS

`SECURE_HSTS_SECONDS` starts at 3600 (1 hour). Once HTTPS is confirmed working on the domain, raise it to `31536000` in `.env`.
