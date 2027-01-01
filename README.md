# Kalpa-AI
AI-powered Sustainable Coconut Ecosystem
# Kalpa AI – An AI Powered Sustainable Coconut Ecosystem

A web application that brings coconut farming information, tools, market prices and products together on one platform.

## Features

- **Knowledge Hub** covering four topics
- **Cultivation Guide** in eight chapters
- **Kalpa AI** question assistant, which accepts English, Kannada and Hindi
- **Farm Tools** for planting, fertiliser, water and income estimates
- **Shop** for coconut products, with cart, checkout and order lookup (demo payment only, no real money)
- **Market Prices** for coconut and copra from data.gov.in (AGMARKNET), with filters and trend charts

## How Kalpa AI works

Kalpa AI is a retrieval-based assistant, not a generative AI model. It splits the website text into passages, weights them with TF-IDF and ranks them against the question using cosine similarity. It shows the matching passages with a link to the source, or says when there is no close match.

## Tech stack

Python, Flask, Jinja2, HTML, CSS, JavaScript, SVG and SQLite.

## Run it on Windows

1. Install Python 3.
2. Open a command prompt in the folder that contains `app.py`.
3. Install the dependencies:
   ```
   py -m pip install -r requirements.txt
   ```
4. Optional, for market prices: get a free API key from [data.gov.in](https://data.gov.in). Copy `api_key_EXAMPLE.txt` to `api_key.txt` and paste the key in it, or set the `DATA_GOV_API_KEY` environment variable. Never upload `api_key.txt`.
5. Start the app:
   ```
   py app.py
   ```
6. Open http://127.0.0.1:5000 in your browser. The database is created on the first run.

## Team

Vemana Institute of Technology, Department of AI & ML, 5th semester mini project, 2026–27.

- Lavanya G 
- Pavana A 
- Sanjana G L 

**Guide:** Mrs. Sowjanya S
