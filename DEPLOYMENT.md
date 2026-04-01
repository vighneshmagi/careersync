# CareerSync Deployment Notes

## Local Run

1. Create a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Run the app with `python app.py`.
4. Open `http://127.0.0.1:5000`.

If `DATABASE_URL` is not set, the app falls back to a local SQLite database for development. On Render, set `DATABASE_URL` to the managed PostgreSQL connection string.

## Render Deployment

1. Push this project to GitHub.
2. In Render, create a new Blueprint and point it to the repo.
3. Render will read `render.yaml`, create:
   - a Python web service named `careersync-web`
   - a managed PostgreSQL database named `careersync-db`
4. After deployment finishes, open the live Render URL.
5. Create a student on the login page.
6. Use `Go Premium (₹499)` to create a transaction record.

## Screenshot Checklist

- White UI login page
- White UI dashboard with premium button
- Dummy checkout form
- Payment success page with transaction ID
- `app.py` showing SQLAlchemy and `DATABASE_URL`
- Render PostgreSQL tables for `user`, `opportunity`, and `transaction`
