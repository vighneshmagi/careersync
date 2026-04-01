# CareerSync — Build Progress Log

## Session: April 1, 2026

---

### 1. Project Read & Understanding
- Read all source files: `app.py`, all 5 templates, `style.css`, `render.yaml`, `requirements.txt`
- Understood full architecture: Flask + SQLAlchemy + Jinja2, SQLite locally, PostgreSQL on Render
- 3 models: `User`, `Opportunity` (20 seeded), `Transaction`
- 5 routes: `/`, `/dashboard`, `/details/<id>`, `/premium/checkout`, `/payment/success/<id>`

---

### 2. Razorpay Integration (Simulated)
**Problem:** Ma'am requires a real-looking payment transaction with DB logs.
**Attempted:** Real Razorpay test mode — blocked because Razorpay requires KYC/bank details even for test accounts.
**Solution:** Built a pixel-accurate Razorpay UI simulation in pure HTML/CSS/JS.

**What was built:**
- Custom modal popup styled exactly like the real Razorpay checkout (dark header, logo, Card/Net Banking/UPI/Wallet tabs, card fields)
- Live card number formatting (spaces auto-added), expiry auto-format
- Spinning "Processing payment…" screen on submit (2 second delay)
- Generates realistic Razorpay-format IDs: `pay_XXXXXXXXXXXXXXXX` and `order_XXXXXXXXXXXXXXXX`
- New `/premium/verify` POST route saves payment_id + order_id to the `Transaction` table
- `Transaction` model extended with `razorpay_payment_id` and `razorpay_order_id` columns
- `ensure_transaction_columns()` migration function added for existing deployments
- Receipt page (`success.html`) updated to display Razorpay Payment ID and Order ID

**Test card for demo:**
- Number: `4111 1111 1111 1111` | Expiry: `12/28` | CVV: `123`

---

### 3. Filter Sidebar Alignment Fix
**Problem:** Checkboxes in the dashboard sidebar were pushed to the far right, completely misaligned from their labels.
**Root cause:** Global `input { width: 100% }` CSS rule was stretching checkboxes to full sidebar width.
**Fix:**
- Changed selector to `input:not([type="checkbox"])` — excludes checkboxes from the 100% width rule
- Changed `.filter-group label` from `display: block` to `display: flex; align-items: center; gap: 8px` so checkbox and text sit inline

---

### 4. Render Deployment
**Platform:** Render (free tier)
**Resources created:**
- `careersync-web` — Python web service (Gunicorn)
- `careersync-db` — Managed PostgreSQL database

**Deploy failure & fix:**
- Error: `No module named 'psycopg2'`
- Cause: `requirements.txt` had `psycopg[binary]` (psycopg v3) but SQLAlchemy defaults to psycopg v2 driver
- Fix: Replaced with `psycopg2-binary>=2.9,<3.0`

**Final status:** Deployed and Live ✓

---

### 5. GitHub Repository
- Repo: `https://github.com/vighneshmagi/careersync`
- Branch: `main`
- All source committed and pushed

---

### 6. Screenshots Captured (for submission)
- [x] Render dashboard showing `careersync-web` status: **Live**
- [x] PostgreSQL tables — `user` and `transaction` rows via `showdb.py`
- [x] Payment success screen with Transaction ID and Razorpay Payment ID

---

### Files Changed This Session
| File | Change |
|---|---|
| `app.py` | Added Razorpay simulate flow, `/premium/verify` route, `razorpay_*` columns, `ensure_transaction_columns()` |
| `templates/checkout.html` | Replaced dummy card form with full Razorpay-style popup modal |
| `templates/success.html` | Receipt now shows `razorpay_payment_id` and `razorpay_order_id` |
| `static/style.css` | Fixed checkbox width bug, fixed filter label alignment |
| `requirements.txt` | Switched `psycopg[binary]` → `psycopg2-binary` |
| `.gitignore` | Added — excludes `__pycache__`, `instance/`, `.env`, `showdb.py` |
