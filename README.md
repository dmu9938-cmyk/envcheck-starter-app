# envcheck-starter-app

Minimal zero-framework Python HTTP service starter demonstrating fail-fast startup environment validation with [`envcheck-lite`](https://github.com/dmu9938-cmyk/envcheck-lite).

## Run

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

Requires Python 3.10+ and Git. Then open http://127.0.0.1:8000. `HOST`, `PORT` and `DEBUG` can be set in the environment or in a `.env` file.
