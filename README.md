# HODAN.DEV — Portfolio (Django + PostgreSQL)

Personal portfolio of **Abdullah Hodan**, Full Stack Developer (Django + React).
Public pages need no login. Projects and contact messages live in the database
and are managed from the Django admin panel.

- Public website: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

## Quick start (Windows, VS Code, SQLite — run in 2 minutes)

1. Unzip `hodan-portfolio-django.zip` and open the `hodan-portfolio-django`
   folder in VS Code (**File → Open Folder**).
2. Open a terminal in VS Code (**Terminal → New Terminal**) and create a
   virtual environment:

   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Create the database tables and load the 5 projects:

   ```powershell
   python manage.py migrate
   python manage.py seed_portfolio
   ```

5. Create your admin account (you choose the username and password):

   ```powershell
   python manage.py createsuperuser
   ```

6. Run the server:

   ```powershell
   python manage.py runserver
   ```

7. Open http://127.0.0.1:8000/ for the website and
   http://127.0.0.1:8000/admin/ for the admin panel.

With no `.env` file the project uses SQLite automatically — good for a first
run and for checking everything works.

## Use PostgreSQL (recommended)

1. Install PostgreSQL from https://www.postgresql.org/download/windows/
   (remember the password you set for the `postgres` user).
2. Create a database. Either:
   - **pgAdmin:** open pgAdmin → right-click **Databases → Create → Database**
     → name it `hodan_portfolio` → Save, or
   - **psql:** open "SQL Shell (psql)" from the Start menu, log in, then run:

     ```sql
     CREATE DATABASE hodan_portfolio;
     ```

3. Copy `.env.example` to `.env` (in VS Code: right-click → Copy, Paste,
   rename to `.env`) and fill in your values:

   ```env
   SECRET_KEY=<generate one, see below>
   DEBUG=True
   ALLOWED_HOSTS=127.0.0.1,localhost
   DB_NAME=hodan_portfolio
   DB_USER=postgres
   DB_PASSWORD=<your postgres password>
   DB_HOST=127.0.0.1
   DB_PORT=5432
   ```

   Generate a secret key:

   ```powershell
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

4. With the virtual environment active, run migrate, seed, createsuperuser
   and runserver again (steps 4–6 above). The tables and projects are now
   created in PostgreSQL. Note: the admin account must be created again in
   the new database.

To go back to SQLite, remove or comment out the `DB_NAME` line in `.env`.

## Managing content

Log in at http://127.0.0.1:8000/admin/ with your superuser account:

- **Projects** — add, edit, hide (`is_published`), reorder (`sort_order`),
  set the badge (Live / In production / Completed), live URL and screenshot.
  `python manage.py seed_portfolio` re-loads the original 5 projects and is
  safe to run repeatedly.
- **Contact messages** — every message from the public contact form is saved
  here. Mark them read as you reply.

Normal visitors never see the admin panel and never need to log in.

## Project structure

```
hodan-portfolio-django/
├── config/            # settings, urls, wsgi/asgi
├── portfolio/         # models, views, forms, admin, templates, seed command
├── static/            # css + images (portrait, project screenshots)
├── media/             # uploaded project images (created at runtime)
├── requirements.txt
├── .env.example       # copy to .env
└── manage.py
```

## Deployment: GitHub → Supabase → Vercel

Production setup: code on GitHub, PostgreSQL on Supabase, hosting on
Vercel (serverless, via `api/index.py` + `vercel.json`; static files are
served by WhiteNoise after `build_files.sh` runs `collectstatic`).

### 1. Push to GitHub

```powershell
git remote add origin https://github.com/abdullahhodan123/hodan-portfolio-django.git
git branch -M main
git push -u origin main
```

(Create the empty repository on GitHub first, with no README/.gitignore.)

### 2. Create the Supabase database

1. Supabase Dashboard → **New project** (choose a strong database password
   and save it somewhere safe).
2. **Project Settings → Database → Connection string → URI** — copy the
   **Transaction pooler** string (port `6543`, best for serverless). It
   looks like
   `postgresql://postgres.<project-ref>:<password>@aws-0-<region>.pooler.supabase.com:6543/postgres`.
   This is your `DATABASE_URL`. SSL is enforced automatically in settings.

### 3. Run migrations + seed against Supabase (once, from your PC)

The Vercel build does **not** run migrations. Do it once locally, pointing
at Supabase:

```powershell
$env:DATABASE_URL = "postgresql://postgres.<project-ref>:<password>@aws-0-<region>.pooler.supabase.com:6543/postgres"
python manage.py migrate
python manage.py seed_portfolio
python manage.py createsuperuser
Remove-Item Env:DATABASE_URL
```

Re-run `migrate` the same way whenever models change in future.

### 4. Deploy on Vercel

1. Vercel Dashboard → **Add New → Project** → import the GitHub repo.
2. Framework preset: **Other**. Build command is already set in
   `vercel.json` (`bash build_files.sh`).
3. Add these **Environment Variables** (Production):

   | Name | Value |
   |---|---|
   | `DATABASE_URL` | Supabase Transaction-pooler URI from step 2 |
   | `SECRET_KEY` | A fresh generated key (command in the PostgreSQL section above) — never reuse the dev fallback |
   | `DEBUG` | `False` |
   | `ALLOWED_HOSTS` | Your Vercel domain, e.g. `hodan-portfolio-django.vercel.app` (`.vercel.app` subdomains are always allowed in settings) |

4. **Deploy.** Public site: `https://<project>.vercel.app/`,
   admin: `https://<project>.vercel.app/admin/` (superuser from step 3).

Notes: uploaded media (admin image uploads) does not persist on Vercel's
serverless filesystem — use the bundled static screenshots, or add
Supabase Storage later if uploads are needed. Supabase free projects pause
after ~1 week of inactivity; open the Supabase dashboard to resume.

## Notes

- Never commit your real `.env` — it is already in `.gitignore`.
- The built-in `SECRET_KEY` fallback is for local development only; always
  set a real `SECRET_KEY` environment variable in production.
- Stack: Django 5.1, PostgreSQL via psycopg, dj-database-url, WhiteNoise,
  python-dotenv, Pillow.
