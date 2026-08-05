# render-practice

A small Render-ready dynamic website built with Flask. No database or credentials needed.

## Run Locally

1. Create a virtual environment:
```bash
default=""; python -m venv venv
```
2. Activate it:
```bash
venv\Scripts\activate
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```
4. Start the app:
```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Render Deployment

Render can deploy this repo using the Python service settings. The `Procfile` and `render.yaml` are included to make deploy configuration straightforward.

## Git Commands

```bash
echo "# render-practice" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Universal-codeweb/render-practice.git
git push -u origin main
```
