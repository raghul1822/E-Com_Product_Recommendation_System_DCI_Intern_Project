<p align="center">
  <img src="static/images/logo.png" alt="PickPulse Logo" width="180"/>
</p>

<h1 align="center">PickPulse</h1>

<p align="center">
  An AI-powered e-commerce product discovery platform with content-based product recommendations
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white" alt="Flask"/>
  <img src="https://img.shields.io/badge/scikit--learn-TF--IDF-F7931E?logo=scikit-learn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/pandas-Data%20Processing-150458?logo=pandas&logoColor=white" alt="pandas"/>
  <img src="https://img.shields.io/badge/SQLite-Flask--SQLAlchemy-003B57?logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Bootstrap-4.5-7952B3?logo=bootstrap&logoColor=white" alt="Bootstrap"/>
</p>

---

## Overview

**PickPulse** is a full-stack e-commerce product discovery web application built with Python and Flask. It combines a modern storefront with a **Content-Based Recommendation Engine** that uses **TF-IDF vectorization** and **cosine similarity** to surface products similar to a user's selection.

The system is built on a cleaned Walmart product catalog of **4,041 unique items** (4,090 total rows) and demonstrates a complete machine learning workflow: data cleaning, NLP-based feature extraction, model prototyping, and deployment through a web interface.

> **Project Type:** Internship project developed at **Dot Com Infoway Ltd.** (Python AI Team)
> **Project Title:** Product Recommendation System using ML in Python
> **Internship Period:** 12 June 2025 to 14 July 2025
> **Developed by:** Raghul A.

---

## Table of Contents

- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [How the Recommendation Engine Works](#how-the-recommendation-engine-works)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Application Routes](#application-routes)
- [Data Pipeline](#data-pipeline)
- [Security Notes](#security-notes)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [License](#license)
- [Acknowledgements](#acknowledgements)

---

## Key Features

- **Modern Retail Interface:** Clean storefront with an integrated search bar, a hero banner, **Plus Jakarta Sans** typography, and custom PickPulse branding.
- **Dynamic Trending Picks (`/`):** Rotates through top-rated products on every page load, keeping the home page fresh without manual curation.
- **AI Similarity Search (`/main`, `/recommendations`):** Uses TF-IDF vectors and cosine similarity over product tags (Category, Brand, Description). Results are sampled from the top N × 3 closest matches to balance relevance with variety.
- **One-Click "Find Similar":** Each product card opens a quick-view modal with a Find Similar action that returns related products instantly.
- **Paginated Catalog (`/products`):** Browse all 4,041 unique products, 24 per page, with Previous/Next navigation.
- **Resilient Product Imagery:** Parses Walmart's pipe-separated image URLs, uses the first valid link, and falls back to curated images when a link is missing or broken.
- **User Accounts:** Sign-up and sign-in flows backed by SQLite through Flask-SQLAlchemy.

---

## System Architecture

```
┌──────────────────────┐        ┌────────────────────────────┐        ┌─────────────────────┐
│  Browser (Bootstrap) │ HTTP   │  Flask Application (app.py)│        │  data/              │
│  index.html          │◄──────►│  Routes & Controllers      │◄──────►│  clean_data.csv     │
│  main.html           │        │  TF-IDF Recommender        │        │  trending_products  │
└──────────────────────┘        │  SQLAlchemy ORM            │        └─────────────────────┘
                                └─────────────┬──────────────┘
                                              │
                                ┌─────────────▼──────────────┐
                                │  SQLite (users database)   │
                                └────────────────────────────┘
```

---

## Tech Stack

| Layer | Technologies |
| --- | --- |
| **Backend** | Python 3.12, Flask, Flask-SQLAlchemy, SQLite |
| **Machine Learning & NLP** | scikit-learn (`TfidfVectorizer`, `cosine_similarity`), spaCy |
| **Data Processing** | pandas |
| **Frontend** | HTML5, CSS3, Bootstrap 4.5, Font Awesome 5, Google Fonts |
| **Tooling** | `uv` (dependency and environment management), Jupyter Notebook |

---

## Project Structure

```text
E-Commerce_Product_MRS_DCi/
├── app.py                        # Flask server, routes, SQLAlchemy models, TF-IDF recommender
├── recommendation_system.ipynb   # Data cleaning, NLP tag extraction, and model prototyping
├── pyproject.toml                # Project dependencies (managed by uv)
├── uv.lock                       # Locked dependency versions
├── data/
│   ├── clean_data.csv            # Cleaned catalog (4,090 rows, 4,041 unique names)
│   └── trending_products.csv     # Top-rated products for the home page
├── static/
│   └── images/
│       ├── logo.png              # PickPulse brand logo
│       └── hero-product.png      # Hero banner image (transparent background)
├── templates/
│   ├── index.html                # Home page with hero banner and trending picks
│   └── main.html                 # AI similarity search and paginated catalog
└── README.md
```

---

## How the Recommendation Engine Works

### 1. Rating-Based Trending (`/`)
- The notebook groups `clean_data.csv` by product, computes the mean rating, and exports the top-rated products to `data/trending_products.csv`.
- On each request to `/`, the app samples up to 8 products so the home page rotates.

### 2. Content-Based Filtering (`/main`, `/recommendations`)
- **Vectorization:** Each product's `Tags` column is converted into numerical vectors with `TfidfVectorizer(stop_words="english")`.
- **Similarity:** Pairwise cosine similarity is computed between the selected product and every other item in the catalog.
- **Ranking and Variety:** Results are sorted by score, the selected product is excluded, and `top_n` items are sampled from the top `top_n × 3` matches.

### 3. Notebook Prototypes
The notebook `recommendation_system.ipynb` also explores:
- **Collaborative Filtering** using a user-item rating matrix and cosine similarity.
- **Hybrid Filtering** that combines content-based and collaborative results.

These are not yet wired into the web application (see [Roadmap](#roadmap)).

---

## Getting Started

### Prerequisites
- Python **3.12+**
- [`uv`](https://docs.astral.sh/uv/) package manager

### 1. Clone the Repository
```powershell
git clone https://github.com/<your-username>/E-Commerce_Product_MRS_DCi.git
cd E-Commerce_Product_MRS_DCi
```

### 2. Install Dependencies
```powershell
uv sync
```

*(Optional, only if you want the full spaCy model instead of the blank English pipeline used in the notebook:)*
```powershell
uv run python -m spacy download en_core_web_sm
```

### 3. Verify Static Assets
Confirm the following files exist:
- `static/images/logo.png`
- `static/images/hero-product.png`

### 4. (Optional) Rebuild the Datasets
Open `recommendation_system.ipynb` and run all cells to regenerate:
- `data/clean_data.csv`
- `data/trending_products.csv`

### 5. Run the Application
```powershell
uv run python app.py
```

Then open:
- **Home:** http://127.0.0.1:5000/
- **AI Search:** http://127.0.0.1:5000/main
- **Full Catalog:** http://127.0.0.1:5000/products

---

## Usage

1. Open the home page and browse the trending picks, or type a product name in the search bar.
2. Click any product to open its details modal.
3. Select **Find Similar** to get a list of related products ranked by content similarity.
4. Use the **All Products** page to browse the full catalog.

### Example Searches
Copy any of these exact names into the search bar:

- `Nicole by OPI Nail Lacquer, Next Stop the Bikini Zone A59, .5 fl oz`
- `R+Co Aircraft Pomade Mousse, 5.6 Oz`
- `Candle Warmers Etc. Rustic Brown Hurricane Candle Warmer Lantern`
- `Recovery Complex Anti-Frizz Shine Serum by Bain de Terre for Unisex, 4.2 oz`
- `Alba Botanica Very Emollient Herbal Healing Body Lotion, 32 oz.`
- `Alaffia Body Lotion, Vanilla, 32 Oz`

To export all unique product names to a text file:
```powershell
uv run python -c "import pandas as pd; df = pd.read_csv('data/clean_data.csv'); df['Name'].drop_duplicates().sort_values().to_csv('all_products.txt', index=False, header=False); print('Saved', df['Name'].nunique(), 'products')"
```

---

## Application Routes

| Route | Method | Description |
| --- | --- | --- |
| `/` or `/index` | GET | Home page with hero banner, search, and rotating trending products |
| `/main` | GET | AI product similarity search page |
| `/recommendations` | POST | Accepts `prod` (exact product name) and `nbr` (1–20); returns TF-IDF matches |
| `/products` | GET | Paginated catalog (`?page=1`, 24 products per page) |
| `/signup` | GET, POST | Creates a user account in the `Signup` table |
| `/signin` | GET, POST | Records a sign-in entry in the `Signin` table |

---

## Data Pipeline

The notebook `recommendation_system.ipynb` performs the following steps:

1. **Load** the raw TSV dataset and inspect missing values and duplicates.
2. **Rename** columns (`ID`, `ProdID`, `Rating`, `ReviewCount`, `Category`, `Brand`, `Name`, `ImageURL`, `Description`, `Tags`) and fill missing values.
3. **Generate IDs** with `pd.factorize()` for collision-free identifiers.
4. **Extract NLP tags** with spaCy using `nlp.pipe()` in batches, keeping the readable `Category`, `Brand`, and `Description` columns intact.
5. **Export** cleaned outputs to `data/clean_data.csv` and `data/trending_products.csv`.

---

## Security Notes

This project was built as a learning and portfolio prototype. Before any production use, the following should be addressed:

- Passwords are currently stored without hashing. Hashing with `werkzeug.security` is planned.
- Sign-in does not yet create a session, so no routes are protected.
- The app runs in Flask debug mode for development only.

---

## Troubleshooting

| Problem | Solution |
| --- | --- |
| `OSError: [E050] Can't find model 'en_core_web_sm'` | Run `uv run python -m spacy download en_core_web_sm`, or use `nlp = spacy.blank("en")` |
| `AssertionError: View function mapping is overwriting an existing endpoint function: all_products` | Keep only one `@app.route("/products")` / `def all_products():` in `app.py`, placed above `if __name__ == "__main__":` |
| `TemplateSyntaxError: Unexpected end of template` | Check that `templates/main.html` closes every `{% if %}` / `{% endif %}`, `<div>`, `<script>`, `<body>`, and `<html>` tag |
| Logo or hero image not displaying | Confirm the files exist at `static/images/logo.png` and `static/images/hero-product.png` |
| Product images missing | Broken or missing `ImageURL` values automatically fall back to the Unsplash URLs in `FALLBACK_IMAGES` inside `app.py` |

---

## Roadmap

- [ ] Add fuzzy keyword matching and live autocomplete on search inputs
- [ ] Hash passwords with `werkzeug.security` and implement session-based login
- [ ] Connect collaborative and hybrid recommendations to signed-in users
- [ ] Add a persistent shopping cart backed by SQLite
- [ ] Add automated tests for the recommendation engine and routes

---

## License

This project is open for educational, research, and portfolio use.

---

## Acknowledgements

- **Dot Com Infoway Ltd.** for the internship opportunity and project guidance.
- **Solamalai College of Engineering** for academic support.
- The **Walmart product dataset** used for the catalog.
- Open-source libraries: Flask, scikit-learn, pandas, spaCy, and Bootstrap.

---

<p align="center">
  Developed by <strong>Raghul A.</strong> during the Python AI internship at <strong>Dot Com Infoway Ltd.</strong>
</p>