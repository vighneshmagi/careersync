import os
from datetime import datetime

from flask import Flask, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect, text

app = Flask(__name__)

database_url = os.getenv("DATABASE_URL", "sqlite:///careersync_dev.db")
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "careersync-dev-secret")
app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

DEFAULT_SKILLS = {
    "CSE-AIML": "Python, Java, HTML, CSS, Machine Learning",
    "CSE": "Python, Java, Data Structures, SQL, Web Development",
    "IT": "Python, SQL, HTML, CSS, Cloud Basics",
    "ECE": "Python, Networking, Embedded Systems, Problem Solving",
}

SEED_OPPORTUNITIES = [
    {
        "title": "Google SWE Intern",
        "company": "Google",
        "location": "Bengaluru",
        "opportunity_type": "Internship",
        "deadline": "April 12, 2026",
        "required_skills_text": "Python, Java, Data Structures, Algorithms, Git",
        "description": "Work on scalable engineering projects, collaborate with mentors, and ship production-ready features.",
        "source_name": "Google Careers",
        "source_link": "https://careers.google.com/jobs/results/",
    },
    {
        "title": "Smart India Hackathon",
        "company": "Government of India",
        "location": "Hybrid",
        "opportunity_type": "Hackathon",
        "deadline": "April 18, 2026",
        "required_skills_text": "Python, HTML, CSS, Problem Solving, Presentation",
        "description": "Build a practical solution for a public challenge and present it to a live review panel.",
        "source_name": "SIH Portal",
        "source_link": "https://www.sih.gov.in/",
    },
    {
        "title": "Data Science Intern",
        "company": "Microsoft",
        "location": "Hyderabad",
        "opportunity_type": "Internship",
        "deadline": "May 10, 2026",
        "required_skills_text": "Python, Machine Learning, Statistics, SQL",
        "description": "Support experiments, model analysis, and internal dashboards with a product data team.",
        "source_name": "Microsoft Careers",
        "source_link": "https://careers.microsoft.com/v2/global/en/home.html",
    },
    {
        "title": "Frontend Developer Intern",
        "company": "Adobe",
        "location": "Noida",
        "opportunity_type": "Internship",
        "deadline": "April 25, 2026",
        "required_skills_text": "HTML, CSS, JavaScript, UI Design, React",
        "description": "Create polished interfaces and responsive user flows for customer-facing product surfaces.",
        "source_name": "Adobe Careers",
        "source_link": "https://careers.adobe.com/us/en",
    },
    {
        "title": "Cloud Support Trainee",
        "company": "Amazon Web Services",
        "location": "Chennai",
        "opportunity_type": "Placement Prep",
        "deadline": "May 5, 2026",
        "required_skills_text": "Python, Linux, Networking, Communication",
        "description": "Learn cloud fundamentals, diagnose issues, and contribute to support-ready engineering workflows.",
        "source_name": "Amazon Jobs",
        "source_link": "https://www.amazon.jobs/",
    },
    {
        "title": "Product Analyst Intern",
        "company": "LinkedIn",
        "location": "Bengaluru",
        "opportunity_type": "Internship",
        "deadline": "May 14, 2026",
        "required_skills_text": "SQL, Product Thinking, Communication, Excel",
        "description": "Support product insights, dashboard reporting, and recommendation experiments for hiring products.",
        "source_name": "LinkedIn",
        "source_link": "https://careers.linkedin.com/",
    },
    {
        "title": "AI Research Intern",
        "company": "Intel",
        "location": "Bengaluru",
        "opportunity_type": "Internship",
        "deadline": "May 22, 2026",
        "required_skills_text": "Python, Machine Learning, Deep Learning, Data Analysis",
        "description": "Assist with prototype models, experiment tracking, and research reporting for AI acceleration teams.",
        "source_name": "Intel Careers",
        "source_link": "https://jobs.intel.com/",
    },
    {
        "title": "Full Stack Developer Intern",
        "company": "Walmart Global Tech",
        "location": "Chennai",
        "opportunity_type": "Internship",
        "deadline": "May 26, 2026",
        "required_skills_text": "JavaScript, React, Python, APIs, SQL",
        "description": "Build internal tools, full-stack dashboards, and service integrations for commerce workflows.",
        "source_name": "LinkedIn",
        "source_link": "https://www.linkedin.com/jobs/",
    },
    {
        "title": "Cybersecurity Analyst Intern",
        "company": "IBM",
        "location": "Pune",
        "opportunity_type": "Internship",
        "deadline": "June 1, 2026",
        "required_skills_text": "Networking, Linux, Security Basics, Problem Solving",
        "description": "Monitor security events, support incident triage, and document mitigation workflows.",
        "source_name": "IBM Careers",
        "source_link": "https://www.ibm.com/careers",
    },
    {
        "title": "DevOps Engineer Intern",
        "company": "Oracle",
        "location": "Bengaluru",
        "opportunity_type": "Internship",
        "deadline": "June 4, 2026",
        "required_skills_text": "Linux, Cloud, CI/CD, Python, Git",
        "description": "Help automate build pipelines, deployment workflows, and environment monitoring.",
        "source_name": "Oracle Careers",
        "source_link": "https://www.oracle.com/careers/",
    },
    {
        "title": "UI/UX Design Challenge",
        "company": "Unstop Originals",
        "location": "Remote",
        "opportunity_type": "Challenge",
        "deadline": "April 28, 2026",
        "required_skills_text": "UI Design, Figma, Design Thinking, Presentation",
        "description": "Create app flows, pitch a clean interface, and compete in a timed product design challenge.",
        "source_name": "Unstop",
        "source_link": "https://unstop.com/",
    },
    {
        "title": "Hack4Bengal Student Challenge",
        "company": "Hack4Bengal",
        "location": "Kolkata",
        "opportunity_type": "Hackathon",
        "deadline": "May 2, 2026",
        "required_skills_text": "Python, Web Development, Teamwork, Problem Solving",
        "description": "Build a quick proof of concept, pitch it live, and collaborate in a high-energy hackathon sprint.",
        "source_name": "Unstop",
        "source_link": "https://unstop.com/",
    },
    {
        "title": "CodeVita Programming Contest",
        "company": "TCS",
        "location": "Online",
        "opportunity_type": "Coding Contest",
        "deadline": "May 6, 2026",
        "required_skills_text": "C++, Java, Algorithms, Problem Solving",
        "description": "Compete in a national-level programming contest and improve placement visibility.",
        "source_name": "TCS Careers",
        "source_link": "https://www.tcs.com/careers",
    },
    {
        "title": "Technology Analyst Intern",
        "company": "Deloitte",
        "location": "Hyderabad",
        "opportunity_type": "Internship",
        "deadline": "June 8, 2026",
        "required_skills_text": "Python, SQL, Power BI, Communication",
        "description": "Work with consulting teams to analyze business data and prototype internal tools.",
        "source_name": "Deloitte Careers",
        "source_link": "https://apply.deloitte.com/",
    },
    {
        "title": "Flipkart GRID Challenge",
        "company": "Flipkart",
        "location": "Online",
        "opportunity_type": "Hackathon",
        "deadline": "May 18, 2026",
        "required_skills_text": "DSA, Machine Learning, Case Solving, Presentation",
        "description": "Solve engineering and business rounds in a flagship student challenge with internship visibility.",
        "source_name": "Unstop",
        "source_link": "https://unstop.com/",
    },
    {
        "title": "Salesforce Developer Intern",
        "company": "Salesforce",
        "location": "Hyderabad",
        "opportunity_type": "Internship",
        "deadline": "June 12, 2026",
        "required_skills_text": "Java, APIs, Web Development, Communication",
        "description": "Support CRM feature development, platform integrations, and quality checks across cloud teams.",
        "source_name": "Salesforce Careers",
        "source_link": "https://careers.salesforce.com/en/jobs/",
    },
    {
        "title": "Infosys Springboard Hackathon",
        "company": "Infosys",
        "location": "Remote",
        "opportunity_type": "Hackathon",
        "deadline": "May 20, 2026",
        "required_skills_text": "Python, SQL, Problem Solving, Teamwork",
        "description": "Prototype a socially relevant solution and present it with business value and execution clarity.",
        "source_name": "Infosys Careers",
        "source_link": "https://www.infosys.com/careers.html",
    },
    {
        "title": "Network Automation Intern",
        "company": "Cisco",
        "location": "Bengaluru",
        "opportunity_type": "Internship",
        "deadline": "June 15, 2026",
        "required_skills_text": "Python, Networking, Automation, Linux",
        "description": "Automate network health checks and build scripts that simplify operations workflows.",
        "source_name": "Cisco Careers",
        "source_link": "https://jobs.cisco.com/",
    },
    {
        "title": "Software Engineer Program",
        "company": "JPMorgan Chase",
        "location": "Mumbai",
        "opportunity_type": "Placement Prep",
        "deadline": "June 20, 2026",
        "required_skills_text": "Java, Python, DSA, Communication",
        "description": "Prepare for software engineering assessment rounds with a strong focus on coding fundamentals.",
        "source_name": "JPMorgan Careers",
        "source_link": "https://careers.jpmorgan.com/",
    },
    {
        "title": "Embedded Systems Intern",
        "company": "Qualcomm",
        "location": "Hyderabad",
        "opportunity_type": "Internship",
        "deadline": "June 24, 2026",
        "required_skills_text": "C, Embedded Systems, Problem Solving, Debugging",
        "description": "Support firmware testing, low-level debugging, and embedded feature validation.",
        "source_name": "Qualcomm Careers",
        "source_link": "https://www.qualcomm.com/company/careers",
    },
]


def parse_skills(raw_text):
    return [skill.strip() for skill in raw_text.split(",") if skill.strip()]


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    branch = db.Column(db.String(80), nullable=False)
    skills_text = db.Column(db.Text, nullable=False)
    membership_status = db.Column(db.String(20), default="Free", nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    transactions = db.relationship("Transaction", back_populates="user", lazy=True)

    @property
    def skills(self):
        return parse_skills(self.skills_text)


class Opportunity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    company = db.Column(db.String(120), nullable=False)
    location = db.Column(db.String(80), nullable=False)
    opportunity_type = db.Column(db.String(50), nullable=False)
    deadline = db.Column(db.String(50), nullable=False)
    required_skills_text = db.Column(db.Text, nullable=False)
    description = db.Column(db.Text, nullable=False)
    source_name = db.Column(db.String(80))
    source_link = db.Column(db.String(500))

    @property
    def required_skills(self):
        return parse_skills(self.required_skills_text)


class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    payer_name = db.Column(db.String(120), nullable=False)
    amount = db.Column(db.Integer, nullable=False, default=499)
    card_last4 = db.Column(db.String(4), nullable=False, default="RZPY")
    status = db.Column(db.String(30), nullable=False, default="Success")
    razorpay_order_id = db.Column(db.String(120), nullable=True)
    razorpay_payment_id = db.Column(db.String(120), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    user = db.relationship("User", back_populates="transactions")


def seed_opportunities():
    existing_records = {(item.title, item.company): item for item in Opportunity.query.all()}
    for record in SEED_OPPORTUNITIES:
        existing = existing_records.get((record["title"], record["company"]))
        if existing:
            existing.location = record["location"]
            existing.opportunity_type = record["opportunity_type"]
            existing.deadline = record["deadline"]
            existing.required_skills_text = record["required_skills_text"]
            existing.description = record["description"]
            existing.source_name = record["source_name"]
            existing.source_link = record["source_link"]
        else:
            db.session.add(Opportunity(**record))
    db.session.commit()


def ensure_opportunity_columns():
    inspector = inspect(db.engine)
    if "opportunity" not in inspector.get_table_names():
        return

    columns = {column["name"] for column in inspector.get_columns("opportunity")}
    if "source_name" not in columns:
        db.session.execute(text("ALTER TABLE opportunity ADD COLUMN source_name VARCHAR(80)"))
    if "source_link" not in columns:
        db.session.execute(text("ALTER TABLE opportunity ADD COLUMN source_link VARCHAR(500)"))
    db.session.commit()


def ensure_transaction_columns():
    """Add razorpay columns to existing transaction tables (handles existing deployments)."""
    inspector = inspect(db.engine)
    if "transaction" not in inspector.get_table_names():
        return

    columns = {column["name"] for column in inspector.get_columns("transaction")}
    if "razorpay_order_id" not in columns:
        db.session.execute(text('ALTER TABLE "transaction" ADD COLUMN razorpay_order_id VARCHAR(120)'))
    if "razorpay_payment_id" not in columns:
        db.session.execute(text('ALTER TABLE "transaction" ADD COLUMN razorpay_payment_id VARCHAR(120)'))
    db.session.commit()


def get_current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return db.session.get(User, user_id)


def calculate_readiness(student_skills, required_skills):
    student_lookup = {skill.lower() for skill in student_skills}
    matched = [skill for skill in required_skills if skill.lower() in student_lookup]
    missing = [skill for skill in required_skills if skill.lower() not in student_lookup]
    score = round((len(matched) / len(required_skills)) * 100) if required_skills else 0
    return score, matched, missing


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        branch = request.form.get("branch", "CSE-AIML")
        skills_text = request.form.get("skills", "").strip() or DEFAULT_SKILLS.get(branch, DEFAULT_SKILLS["CSE-AIML"])

        if not name:
            return redirect(url_for("index"))

        user = User.query.filter_by(name=name, branch=branch).first()
        if user:
            user.skills_text = skills_text
        else:
            user = User(name=name, branch=branch, skills_text=skills_text)
            db.session.add(user)

        db.session.commit()
        session["user_id"] = user.id
        return redirect(url_for("dashboard"))

    return render_template("index.html", default_skills=DEFAULT_SKILLS)


@app.route("/dashboard")
def dashboard():
    user = get_current_user()
    if not user:
        return redirect(url_for("index"))

    cards = []
    for opportunity in Opportunity.query.order_by(Opportunity.id.asc()).all():
        score, matched, missing = calculate_readiness(user.skills, opportunity.required_skills)
        cards.append(
            {
                "record": opportunity,
                "score": score,
                "matched": matched,
                "missing": missing,
            }
        )

    cards.sort(key=lambda item: item["score"], reverse=True)
    recent_transactions = (
        Transaction.query.filter_by(user_id=user.id).order_by(Transaction.created_at.desc()).limit(3).all()
    )
    return render_template(
        "dashboard.html",
        student=user,
        opportunity_cards=cards,
        transaction_count=len(recent_transactions),
        recent_transactions=recent_transactions,
    )


@app.route("/details/<int:opportunity_id>")
def details(opportunity_id):
    user = get_current_user()
    if not user:
        return redirect(url_for("index"))

    opportunity = db.session.get(Opportunity, opportunity_id)
    if not opportunity:
        return redirect(url_for("dashboard"))

    score, matched, missing = calculate_readiness(user.skills, opportunity.required_skills)
    return render_template(
        "details.html",
        student=user,
        internship=opportunity,
        score=score,
        matches=matched,
        missing=missing,
    )


@app.route("/premium/checkout", methods=["GET"])
def premium_checkout():
    user = get_current_user()
    if not user:
        return redirect(url_for("index"))
    return render_template("checkout.html", student=user)


@app.route("/premium/verify", methods=["POST"])
def premium_verify():
    """Receives payment_id and order_id from the checkout popup and records the transaction."""
    user = get_current_user()
    if not user:
        return redirect(url_for("index"))

    payment_id = request.form.get("razorpay_payment_id", "").strip()
    order_id   = request.form.get("razorpay_order_id", "").strip()

    if not payment_id or not order_id:
        return redirect(url_for("premium_checkout"))

    transaction = Transaction(
        user_id=user.id,
        payer_name=user.name,
        amount=499,
        card_last4="RZPY",
        status="Success",
        razorpay_order_id=order_id,
        razorpay_payment_id=payment_id,
    )
    user.membership_status = "Premium"
    db.session.add(transaction)
    db.session.commit()

    return redirect(url_for("payment_success", transaction_id=transaction.id))


@app.route("/payment/success/<int:transaction_id>")
def payment_success(transaction_id):
    user = get_current_user()
    if not user:
        return redirect(url_for("index"))

    transaction = db.session.get(Transaction, transaction_id)
    if not transaction or transaction.user_id != user.id:
        return redirect(url_for("dashboard"))

    return render_template("success.html", student=user, transaction=transaction)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


with app.app_context():
    db.create_all()
    ensure_opportunity_columns()
    ensure_transaction_columns()
    seed_opportunities()


if __name__ == "__main__":
    app.run(debug=True)
