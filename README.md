<p align="center">
  <img src="refrontend/src/assets/images/logol.png" alt="Resumate logo" width="200">
</p>

# Resumate

Resumate is a resume-builder web app in progress, with a React front end and a Django REST back end. I started it as my portfolio project for the foundations section of the ALX Software Engineering programme.

The account API and the landing page work today. **The resume builder itself is not built yet.**

![Resumate home page](docs/home.png)

## Status

| Part | State |
| --- | --- |
| Account API: register, log in, log out, current user | Working, covered by tests |
| Home page with template carousel | Working |
| Template preview pages | Working |
| Login and register pages | Layout only, not connected to the API |
| CV, jobs, education, blog, about and dashboard pages | Placeholders |
| Creating, editing and downloading a resume | Not started |

The home page text describes the finished product, so it mentions features that do not exist yet, such as uploading a CV and downloading a PDF.

## Built with

- **Front end:** React 18, React Router, Vite, Tailwind CSS, Material Tailwind
- **Back end:** Python, Django 4.2, Django REST Framework, SQLite
- **Checks:** GitHub Actions runs the back-end tests, the front-end lint and the build

## Run it locally

You need Python 3.12 and Node.js 20 or later. Use two terminals, both starting in the project folder.

### 1. Back end

```bash
cd rebackend
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
```

Paste the printed key between the quotes after `DJANGO_SECRET_KEY=` in `.env`, then:

```bash
python manage.py migrate
python manage.py runserver
```

The API is now at http://127.0.0.1:8000/api/. To use the admin site at `/admin/`, first run `python manage.py createsuperuser`.

### 2. Front end

```bash
cd refrontend
npm ci
npm run dev
```

Open http://localhost:5173.

## API

Requests and responses are JSON. Logging in sets a session cookie.

| Method | Path | Body | Result |
| --- | --- | --- | --- |
| POST | `/api/register` | `email`, `username`, `password` | `201` with email and username, or `400` with an error for each field |
| POST | `/api/login` | `email`, `password` | `200` and a session cookie, or `400` |
| POST | `/api/logout` | none | `200`, session ended |
| GET | `/api/user` | none | `200` with the current user, or `403` if not logged in |

Passwords are stored hashed, must be at least 8 characters, and are checked against Django's list of common passwords.

## Tests

```bash
cd rebackend && python manage.py test
cd refrontend && npm run lint && npm run build
```

Run each line from the project folder. The back-end tests need the `.env` file from the setup steps.

## Project layout

```
rebackend/             Django project
  rebackend/           Settings and URL configuration
  user_api/            User model, account API and tests
refrontend/            React app
  src/pages/           One folder per page
  src/components/      Navigation bar and footer
.github/workflows/     Continuous integration
```

## Next steps

1. Connect the login and register pages to the API.
2. Add a resume model and API for personal details, experience, education and skills.
3. Build the resume editor and show the result in a chosen template.
4. Export to PDF.

## Author

Fortunatus A. Wulnye, [Fortune-Labs](https://github.com/Fortune-Labs)

## License

MIT. See [LICENSE](LICENSE).
