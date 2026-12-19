# Deploying Nimbus Bank to Render (free tier)

1. Create a free account at render.com (GitHub login is easiest).
2. Put this project in its own GitHub repository (public or private — Render works with either on the free tier). You can create the repo on github.com, then on your computer run:
   git init
   git add .
   git commit -m "Nimbus Bank"
   git branch -M main
   git remote add origin https://github.com/YOURUSERNAME/nimbus-bank.git
   git push -u origin main
3. In the Render dashboard, click New -> Web Service, then connect that repository.
4. Fill in:
   - Runtime: Python 3
   - Build Command: pip install -r requirements.txt && python init_db.py
   - Start Command: gunicorn app:app
5. Click Create Web Service. The first deploy takes a few minutes.
6. Render gives you a free link like https://nimbus-bank.onrender.com — that's your real, working, publicly reachable link with an actual Flask server and SQLite database behind it.

## Notes
- The free tier spins the service down after 15 minutes of no traffic, so the first request after a while takes ~30-50 seconds to wake up. That's normal.
- Every redeploy or restart resets the SQLite database back to the sample data (init_db.py runs again), which is actually convenient for repeated testing.
- Because this is a REAL backend reachable on the real internet, keep the link unlisted (don't post it publicly) and take the service down from the Render dashboard once your project/interview period is over.
- Do not enter any real personal or financial information into this site, ever.
