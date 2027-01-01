# daniel-obare-careers-website

Careers site from the [Coddcore journal](https://coddcore.com/blog/daniel-obare-careers-website). It lists open roles and accepts applications.

The Azure App Service at `https://danielobarecareers.azurewebsites.net` no longer answers. This repo now runs without that database. If `DB_CONNECTION_STRING` is unset, the app uses a local SQLite file and seeds four sample roles.

## Run locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

To use MySQL instead, set `DB_CONNECTION_STRING` in the environment before starting the app.

## Public demo

The public demo is a static site:

https://danielobare.github.io/blog/careers/

It shows the same roles and a working apply form. Applications on that page are confirmed in the browser and are not stored.

Flask is the app to run when you want applications saved in SQLite or MySQL.
