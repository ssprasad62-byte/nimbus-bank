# Answer key (don't share with testers before the pentest)
| # | Vulnerability | Location | Example |
|---|---|---|---|
| 1 | SQL injection (auth bypass) | /login | username: `admin'--` |
| 2 | SQL injection (UNION) | /search?q= | `' UNION SELECT username,password FROM users--` |
| 3 | SQL injection | /account?id= | `0 OR 1=1` |
| 4 | IDOR | /account?id=1004 | view other users' accounts |
| 5 | Reflected XSS | /search?q= | `<script>alert(1)</script>` |
| 6 | Stored XSS | /feedback | script in message field |
| 7 | CSRF + missing authorization + negative amounts | /transfer | forged POST, from=someone else's account |
| 8 | Broken access control | /admin | any logged-in user sees plaintext passwords |
| 9 | Plaintext passwords + weak defaults | DB / admin:admin123 | |
| 10 | Path traversal | /download?file= | `../../app.py` |
| 11 | Verbose errors, debug console, weak secret key | global | forge session cookie with flask-unsign |
| 12 | No rate limiting / lockout | /login | brute force with Hydra/Intruder |
