Car Price Predictor Deployment

Name: Shaik Mohammad Sajjad
Reg No: 23BAI10809

Project structure:

app.py
model.py
train_model.py
car_price_model.pkl
requirements.txt
Procfile
templates/
    index.html
static/
    style.css

Local test:

1. Open this folder in terminal.
2. Run: pip install -r requirements.txt
3. Run: python train_model.py
4. Run: python app.py
5. Open: http://127.0.0.1:5000

GitHub:

1. git init
2. git add .
3. git commit -m "Deploy car price predictor"
4. Create a new GitHub repository.
5. git remote add origin YOUR_GITHUB_REPO_URL
6. git branch -M main
7. git push -u origin main

Render:

1. Open Render and create a new Web Service.
2. Connect the GitHub repository.
3. Build Command: pip install -r requirements.txt
4. Start Command: gunicorn app:app
5. Deploy and copy the public URL.
