# INTENTIONALLY VULNERABLE - for local security training only. Never deploy.
import sqlite3, os
from flask import Flask, request, session, redirect, render_template, g, send_file
from markupsafe import Markup

ICONS = {
 "icon-bank": '<svg viewBox="0 0 64 64" fill="#fff"><path d="M32 6 58 20H6z"/><rect x="10" y="22" width="6" height="26"/><rect x="22" y="22" width="6" height="26"/><rect x="34" y="22" width="6" height="26"/><rect x="46" y="22" width="6" height="26"/><rect x="6" y="50" width="52" height="6"/></svg>',
 "icon-house": '<svg viewBox="0 0 64 64" fill="#fff"><path d="M32 8 58 30v26H6V30z"/><rect x="26" y="38" width="12" height="18" fill="#0b3d91"/></svg>',
 "icon-card": '<svg viewBox="0 0 64 64" fill="#fff"><rect x="6" y="16" width="52" height="34" rx="5"/><rect x="6" y="24" width="52" height="7" fill="#0b3d91"/><rect x="12" y="40" width="18" height="5" fill="#0b3d91"/></svg>',
 "icon-loan": '<svg viewBox="0 0 64 64" fill="#fff"><circle cx="22" cy="26" r="12"/><text x="22" y="31" font-size="14" fill="#0b3d91" text-anchor="middle">$</text><rect x="36" y="30" width="22" height="6"/><rect x="36" y="40" width="16" height="6"/></svg>',
 "icon-invest": '<svg viewBox="0 0 64 64" fill="#fff"><rect x="8" y="44" width="8" height="12"/><rect x="20" y="34" width="8" height="22"/><rect x="32" y="24" width="8" height="32"/><rect x="44" y="12" width="8" height="44"/></svg>',
 "icon-deposit": '<svg viewBox="0 0 64 64" fill="#fff"><rect x="8" y="18" width="48" height="32" rx="4"/><circle cx="32" cy="34" r="8" fill="#0b3d91"/></svg>',
 "icon-checking": '<svg viewBox="0 0 64 64" fill="#fff"><rect x="6" y="20" width="52" height="28" rx="4"/><line x1="6" y1="30" x2="58" y2="30" stroke="#0b3d91" stroke-width="4"/></svg>',
 "icon-services": '<svg viewBox="0 0 64 64" fill="#fff"><circle cx="32" cy="32" r="22"/><path d="M32 18v14l10 6" stroke="#0b3d91" stroke-width="4" fill="none"/></svg>',
 "icon-about": '<svg viewBox="0 0 64 64" fill="#fff"><circle cx="32" cy="32" r="22"/><text x="32" y="41" font-size="26" fill="#0b3d91" text-anchor="middle">i</text></svg>',
 "icon-contact": '<svg viewBox="0 0 64 64" fill="#fff"><rect x="6" y="16" width="52" height="34" rx="5"/><path d="M8 20l24 16 24-16" stroke="#0b3d91" stroke-width="3" fill="none"/></svg>',
 "icon-location": '<svg viewBox="0 0 64 64" fill="#fff"><path d="M32 6c-11 0-18 8-18 18 0 14 18 34 18 34s18-20 18-34c0-10-7-18-18-18z"/><circle cx="32" cy="24" r="7" fill="#0b3d91"/></svg>',
 "icon-press": '<svg viewBox="0 0 64 64" fill="#fff"><rect x="8" y="14" width="48" height="36" rx="4"/><rect x="14" y="22" width="20" height="6" fill="#0b3d91"/><rect x="14" y="32" width="36" height="4" fill="#0b3d91"/></svg>',
 "icon-careers": '<svg viewBox="0 0 64 64" fill="#fff"><rect x="14" y="24" width="36" height="26" rx="3"/><rect x="24" y="16" width="16" height="10" rx="2"/></svg>',
 "icon-privacy": '<svg viewBox="0 0 64 64" fill="#fff"><path d="M32 6l22 8v16c0 16-10 26-22 30-12-4-22-14-22-30V14z"/><rect x="26" y="28" width="12" height="10" fill="#0b3d91"/></svg>',
 "icon-security": '<svg viewBox="0 0 64 64" fill="#fff"><path d="M32 6l22 8v16c0 16-10 26-22 30-12-4-22-14-22-30V14z"/><path d="M22 32l7 7 13-14" stroke="#0b3d91" stroke-width="4" fill="none"/></svg>',
}
ICONS = {k: Markup(v) for k, v in ICONS.items()}

PAGES = {
 "deposit": ("Deposit Products", "icon-deposit", [
  "Opening a deposit account with Nimbus Bank takes just a few minutes online, with no paperwork and no branch visit required. Our Essential Checking account has no monthly minimum balance, while our Preferred Savings account currently earns a competitive annual yield.",
  "Every deposit account includes a free debit card, mobile check deposit, instant balance alerts and the ability to open linked sub-accounts for goals such as travel, a down payment or an emergency fund."]),
 "checking": ("Checking Accounts", "icon-checking", [
  "Our checking accounts are built around how people actually spend money today. Free online bill pay, mobile check deposit and a nationwide fee-free ATM network covering more than 40,000 machines keep you from needing to visit a branch.",
  "Overdraft protection can be linked to a savings account or a line of credit at no extra charge, and real-time purchase alerts are sent straight to the mobile app."]),
 "loans": ("Loan Products", "icon-loan", [
  "Whether you are financing a car, consolidating debt or renovating a kitchen, Nimbus Bank offers personal loans with fixed monthly payments so there are never any surprises.",
  "Our home-equity lines of credit let homeowners borrow against the value they have already built up, with flexibility to borrow only what is needed, when it is needed."]),
 "cards": ("Cards", "icon-card", [
  "Nimbus Bank issues rewards and cash-back credit cards with zero-liability fraud protection and free instant card freezing from the mobile app.",
  "Debit cards support contactless tap-to-pay and can be added to major digital wallets in seconds."]),
 "invest": ("Investments & Insurance", "icon-invest", [
  "Through our partners, customers can open retirement accounts, taxable brokerage accounts and education savings plans, all viewable from the same login as everyday banking.",
  "We also offer auto, home, renters and term life policies underwritten by licensed third-party carriers, with bundled discounts for multiple policies."]),
 "other": ("Other Personal Services", "icon-services", [
  "Beyond everyday banking, Nimbus Bank branches offer safe deposit boxes, notarization of personal documents, and both inbound and outbound wire transfers.",
  "Foreign currency exchange is available at select branches, and travel notifications can be set directly in the mobile app."]),
 "bizdeposit": ("Business Deposit Products", "icon-deposit", [
  "Our business checking accounts scale with your company, from a single-owner freelance account to a full treasury-management package.",
  "Business savings accounts earn a tiered rate that increases with balance, and sweep accounts can move excess operating cash automatically."]),
 "bizlending": ("Business Lending", "icon-loan", [
  "Nimbus Bank works with businesses at every stage, from a working-capital line of credit to a long-term loan for equipment or real estate.",
  "SBA-backed financing is available for qualifying small businesses, often with lower down payments than a conventional business loan."]),
 "bizcards": ("Business Cards", "icon-card", [
  "Corporate card programs let you issue individual cards to employees with per-card spending limits set by an administrator.",
  "Real-time spend notifications and the ability to instantly freeze a single employee card make it easier to control costs."]),
 "bizinsurance": ("Business Insurance", "icon-invest", [
  "Commercial coverage available through our partners includes general liability, commercial property, business interruption and workers compensation.",
  "A dedicated specialist can review your current coverage during a complimentary annual policy review."]),
 "about": ("About Nimbus Bank", "icon-about", [
  "Nimbus Bank is a fictional regional bank created to give students and professionals a realistic website to practise web-application security testing against.",
  "The site is intentionally built to resemble a real consumer and small-business banking site, with a homepage, product pages, a login, account pages, search and a feedback form."]),
 "contact": ("Contact Us", "icon-contact", [
  "Customer support is reachable at support@nimbusbank.example or by phone, Monday through Friday.",
  "For account-specific questions, signing in and using the secure message center is the fastest way to reach a representative."]),
 "locations": ("Locations", "icon-location", [
  "This demo site has no physical branch locations, since Nimbus Bank is not a real financial institution.",
  "On a real banking website, this page would typically include a branch and ATM locator with an interactive map."]),
 "investor": ("Investor Relations", "icon-invest", [
  "A real bank holding company would use this page to publish quarterly and annual financial results and shareholder materials.",
  "Since Nimbus Bank is a fictional entity, no real financial statements exist here."]),
 "press": ("Press Room", "icon-press", [
  "Media inquiries for a real financial institution would be directed to a communications team, along with a library of past press releases.",
  "This page exists to round out the site's navigation so it reads like a complete, realistic web application."]),
 "careers": ("Careers", "icon-careers", [
  "There are no actual job openings on this demo site.",
  "A real bank's careers page would normally list current openings by department and location, along with benefits information."]),
 "privacy": ("Privacy Policy", "icon-privacy", [
  "This demo site stores data such as feedback messages in its own database, used only for this training exercise.",
  "Because this is a training environment, avoid entering real passwords, real financial details or any other sensitive personal information."]),
 "security": ("Security Statement", "icon-security", [
  "This website exists purely for authorized security-testing practice and should only be tested by people with permission to do so.",
  "If you are using this site as part of a course, keep your findings private, and never reuse any password shown here for a real account."]),
}

app = Flask(__name__)
app.secret_key = "secret"          # VULN: weak, hardcoded session key
DB = os.path.join(os.path.dirname(__file__), "bank.db")

def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close(_):
    d = g.pop("db", None)
    if d: d.close()

@app.route("/")
def index():
    return render_template("index.html", icons=ICONS)

@app.route("/biz")
def biz():
    return render_template("biz.html", icons=ICONS)

@app.route("/page/<pid>")
def page(pid):
    p = PAGES.get(pid)
    if not p:
        return render_template("page.html", title="Page not found", icon=ICONS["icon-about"], paragraphs=[]), 404
    title, icon_key, paragraphs = p
    return render_template("page.html", title=title, icon=ICONS[icon_key], paragraphs=paragraphs)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        u, p = request.form["username"], request.form["password"]
        q = f"SELECT * FROM users WHERE username='{u}' AND password='{p}'"  # VULN: SQLi
        try:
            user = db().execute(q).fetchone()
        except Exception as e:
            return render_template("login.html", error=f"{e} | Query: {q}")  # VULN: verbose error
        if user:
            session["uid"], session["user"], session["role"] = user["id"], user["username"], user["role"]
            return redirect("/accounts")
        error = "Invalid credentials"   # no rate limiting / lockout (VULN)
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/accounts")
def accounts():
    if "uid" not in session: return redirect("/login")
    rows = db().execute("SELECT * FROM accounts WHERE user_id=?", (session["uid"],)).fetchall()
    return render_template("accounts.html", rows=rows)

@app.route("/account")
def account():
    if "uid" not in session: return redirect("/login")
    acc = db().execute("SELECT * FROM accounts WHERE id=" + request.args.get("id", "0")).fetchone()  # VULN: IDOR + SQLi
    return render_template("account.html", acc=acc)

@app.route("/transfer", methods=["GET", "POST"])
def transfer():
    if "uid" not in session: return redirect("/login")
    msg = None
    if request.method == "POST":           # VULN: no CSRF token
        f, t, a = request.form["from"], request.form["to"], float(request.form["amount"])
        c = db()                           # VULN: no ownership check on source, negative amounts allowed
        c.execute("UPDATE accounts SET balance=balance-? WHERE id=?", (a, f))
        c.execute("UPDATE accounts SET balance=balance+? WHERE id=?", (a, t))
        c.commit()
        msg = f"Transferred {a} from account {f} to {t}"
    return render_template("transfer.html", msg=msg)

@app.route("/search")
def search():
    q = request.args.get("q", "")
    rows, err = [], None
    if q:
        try:
            rows = db().execute(f"SELECT title, body FROM news WHERE title LIKE '%{q}%'").fetchall()  # VULN: SQLi
        except Exception as e:
            err = str(e)
    return render_template("search.html", q=q, rows=rows, err=err)  # VULN: reflected XSS (|safe in template)

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    c = db()
    if request.method == "POST":
        c.execute("INSERT INTO feedback(name,message) VALUES(?,?)", (request.form["name"], request.form["message"]))
        c.commit()
    return render_template("feedback.html", rows=c.execute("SELECT * FROM feedback").fetchall())  # VULN: stored XSS

@app.route("/admin")
def admin():
    if "uid" not in session: return redirect("/login")   # VULN: no role check (broken access control)
    return render_template("admin.html", users=db().execute("SELECT * FROM users").fetchall())

@app.route("/download")
def download():
    f = request.args.get("file", "statement.txt")
    return send_file(os.path.join(app.root_path, "static/docs", f))  # VULN: path traversal

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
