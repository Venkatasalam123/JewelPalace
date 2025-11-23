# Free Hosting Guide for Sri Rajeswari Jewel Palace

This guide covers free hosting options for your Flask jewelry e-commerce website.

## Recommended Free Hosting Options

### 1. **Render** (Recommended - Easiest)
**Free Tier:** 750 hours/month (enough for 24/7 hosting)

#### Steps:
1. **Create a GitHub repository:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/srjp-website.git
   git push -u origin main
   ```

2. **Sign up at [render.com](https://render.com)**
   - Use GitHub to sign in

3. **Create a new Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name:** srjp-website
     - **Environment:** Python 3
     - **Build Command:** `pip install -r requirements.txt && python populate_db.py`
     - **Start Command:** `gunicorn app:app`
     - **Plan:** Free

4. **Add Environment Variables:**
   - `SECRET_KEY`: Generate a random string (use: `python -c "import secrets; print(secrets.token_hex(16))"`)

5. **Update requirements.txt:**
   Add gunicorn:
   ```
   gunicorn==21.2.0
   ```

6. **Deploy:**
   - Render will automatically deploy when you push to GitHub

---

### 2. **Railway** (Good Alternative)
**Free Tier:** $5 credit/month (usually enough for small sites)

#### Steps:
1. **Sign up at [railway.app](https://railway.app)**
   - Use GitHub to sign in

2. **Create New Project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Configure:**
   - Railway auto-detects Python
   - Add environment variable: `SECRET_KEY`
   - Add start command: `gunicorn app:app`

4. **Deploy:**
   - Railway automatically deploys

---

### 3. **PythonAnywhere** (Simple but Limited)
**Free Tier:** Limited to 1 web app, 512MB storage

#### Steps:
1. **Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)**

2. **Upload your files:**
   - Use Files tab to upload your project
   - Or use Git: `git clone https://github.com/yourusername/srjp-website.git`

3. **Create Web App:**
   - Go to Web tab
   - Click "Add a new web app"
   - Choose Flask
   - Select Python 3.10

4. **Configure:**
   - Set source code path
   - Set WSGI file path
   - Reload web app

---

## Pre-Deployment Checklist

### 1. Update requirements.txt
Make sure it includes:
```
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Flask-Login==0.6.3
Werkzeug==3.0.1
gunicorn==21.2.0
```

### 2. Create a .env file (for local development)
Create `.env` file:
```
SECRET_KEY=your-secret-key-here
```

### 3. Update config.py for production
```python
import os
from pathlib import Path

basedir = Path(__file__).parent.absolute()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Use environment variable for database URL in production
    database_url = os.environ.get('DATABASE_URL')
    if database_url:
        # Handle PostgreSQL URL format
        if database_url.startswith('postgres://'):
            database_url = database_url.replace('postgres://', 'postgresql://', 1)
        SQLALCHEMY_DATABASE_URI = database_url
    else:
        # Local SQLite for development
        instance_path = basedir / 'instance'
        instance_path.mkdir(exist_ok=True)
        database_path = instance_path / 'database.db'
        database_uri = str(database_path).replace('\\', '/')
        SQLALCHEMY_DATABASE_URI = f'sqlite:///{database_uri}'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

### 4. Create Procfile (for some platforms)
Create `Procfile` in root directory:
```
web: gunicorn app:app
```

### 5. Create runtime.txt (optional)
Create `runtime.txt`:
```
python-3.11.0
```

### 6. Update app.py for production
Add at the end of `app.py`:
```python
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

---

## Quick Start with Render (Recommended)

### Step-by-Step:

1. **Install Git** (if not installed):
   - Download from [git-scm.com](https://git-scm.com/)

2. **Initialize Git repository:**
   ```bash
   cd "C:\Users\venkatasalam\Projects\SRJP Website"
   git init
   git add .
   git commit -m "Initial commit"
   ```

3. **Create GitHub repository:**
   - Go to [github.com](https://github.com)
   - Create new repository (name it `srjp-website`)
   - Don't initialize with README

4. **Push to GitHub:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/srjp-website.git
   git branch -M main
   git push -u origin main
   ```

5. **Deploy on Render:**
   - Sign up at [render.com](https://render.com)
   - Click "New +" → "Web Service"
   - Connect GitHub repository
   - Use these settings:
     - **Build Command:** `pip install -r requirements.txt && python populate_db.py`
     - **Start Command:** `gunicorn app:app`
   - Add environment variable: `SECRET_KEY` (generate a random string)
   - Click "Create Web Service"

6. **Your site will be live at:** `https://srjp-website.onrender.com`

---

## Important Notes

### Database Considerations:
- **SQLite** works for small sites but has limitations
- For production, consider upgrading to PostgreSQL (free on Render/Railway)
- Update `DATABASE_URL` environment variable if using PostgreSQL

### Static Files:
- Images in `static/` folder will be served automatically
- Make sure all images are committed to Git

### Environment Variables:
Always set these in your hosting platform:
- `SECRET_KEY`: Random secure string
- `DATABASE_URL`: (if using PostgreSQL)

### Free Tier Limitations:
- **Render:** App sleeps after 15 minutes of inactivity (free tier)
- **Railway:** Limited to $5 credit/month
- **PythonAnywhere:** Limited bandwidth and storage

---

## Troubleshooting

### App not starting:
- Check build logs in hosting dashboard
- Ensure `gunicorn` is in requirements.txt
- Verify start command is correct

### Database issues:
- Run `populate_db.py` in build command
- Check database path permissions
- For SQLite, ensure instance folder is writable

### Static files not loading:
- Verify files are in Git repository
- Check file paths are correct
- Ensure Flask static folder is configured

---

## Need Help?

1. Check hosting platform documentation
2. Review build/deployment logs
3. Test locally first: `gunicorn app:app`
4. Check Flask logs for errors

---

## Recommended: Render.com

**Why Render?**
- ✅ Easiest setup
- ✅ Free tier with good limits
- ✅ Automatic deployments from GitHub
- ✅ Free SSL certificate
- ✅ Good documentation

**Get started:** [render.com](https://render.com)

