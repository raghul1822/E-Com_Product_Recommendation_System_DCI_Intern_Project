# PickPulse — AI E-Commerce Product Recommendation System

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF%20%7C%20Cosine%20Similarity-F7931E?logo=scikit-learn&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-Data%20Processing-150458?logo=pandas&logoColor=white) ![Bootstrap](https://img.shields.io/badge/Bootstrap-4.5-7952B3?logo=bootstrap&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-Flask--SQLAlchemy-003B57?logo=sqlite&logoColor=white)

**PickPulse** is a full-stack e-commerce product discovery web application built with **Python**, **Flask**, **pandas**, and **scikit-learn**. It combines dynamic trending product rotation with **Content-Based Filtering (TF-IDF + Cosine Similarity)** to surface relevant products from a cleaned Walmart dataset of **4,041 unique items** (4,090 total rows).

---

## Table of Contents

* [Features](#features)
* [Tech Stack](#tech-stack)
* [Project Structure](#project-structure)
* [How the Recommendation Engine Works](#how-the-recommendation-engine-works)
* [Getting Started](#getting-started)
* [Application Routes](#application-routes)
* [Example Product Searches](#example-product-searches)
* [Data Pipeline (`recommendation_system.ipynb`)](#data-pipeline-recommendation_systemipynb)
* [Troubleshooting](#troubleshooting)
* [Future Enhancements](#future-enhancements)
* [License](#license)

---

## Features

* **Modern Retail UI:** Inspired by clean deal-discovery storefronts, featuring an integrated top search bar, electric blue & yellow split hero banner with a featured product image (`static/images/hero-product.png`), **Plus Jakarta Sans** typography, and custom **PickPulse** branding (`static/images/logo.png`).
* **Dynamic Trending Picks (`/`):** Samples and rotates 8 top-rated products from `data/trending_products.csv` on every page refresh so the storefront stays fresh.
* **AI Similarity Search (`/main` & `/recommendations`):** Uses TF-IDF vectorization and cosine similarity over cleaned product tags (`Category`, `Brand`, `Description`). Samples from the top $N \times 3$ closest matches to keep repeated searches relevant while adding variety.
* **One-Click "Find Similar" Modals:** Every product card opens a quick-view details modal with a working **Find Similar** button that posts directly to `/recommendations`.
* **Paginated Product Catalog (`/products`):** Browse all 4,041 unique products cleanly (24 items per page) with Previous/Next navigation controls.
* **Reliable Product Images:** Automatically parses Walmart's pipe-separated `ImageURL` strings (taking the first valid `http` URL) and falls back to curated Unsplash product images via `onerror` if any link is missing or broken.
* **User Accounts:** Working sign-up and sign-in modals backed by SQLite using Flask-SQLAlchemy.

---

## Tech Stack

| Layer | Technologies |
| --- | --- |
| **Backend** | Python 3.12, Flask, Flask-SQLAlchemy (SQLite) |
| **Machine Learning & NLP** | scikit-learn (`TfidfVectorizer`, `cosine_similarity`), spaCy (`spacy.blank("en")` / `en_core_web_sm`) |
| **Data Processing** | pandas |
| **Frontend** | HTML5, CSS3, Bootstrap 4.5, Font Awesome 5, Google Fonts (`Plus Jakarta Sans`) |
| **Tooling** | `uv` (dependency & virtual environment management), Jupyter Notebook |

---

## Project Structure

```text
E-Commerce_Product_MRS_DCi/
├── app.py                        # Flask server, routes, SQLite models & TF-IDF recommender
├── recommendation_system.ipynb   # Data cleaning, NLP tag extraction & prototype models
├── pyproject.toml                # Project dependencies (managed by uv)
├── uv.lock                       # Locked dependency versions
├── data/
│   ├── clean_data.csv            # Cleaned product catalog (4,090 rows, 4,041 unique names)
│   └── trending_products.csv     # Top 10 highest-rated products for the home page
├── static/
│   └── images/
│       ├── logo.png              # PickPulse brand logo
│       └── hero-product.png      # Featured hero banner image (transparent background)
├── templates/
│   ├── index.html                # Home page with hero banner & rotating trending picks
│   └── main.html                 # AI similarity search & paginated catalog view
└── README.md
```

---

## How the Recommendation Engine Works

1. **Rating-Based Trending (`/`):**

   * Groups `clean_data.csv` by `Name`, `ReviewCount`, `Brand`, and `ImageURL`, computes the mean `Rating`, and exports the top 10 products to `data/trending_products.csv`.
   * On each request to `/`, `app.py` samples up to 8 products so the home page rotates dynamically.

2. **Content-Based Filtering (`/main` & `/recommendations`):**

   * **Vectorization:** Converts every product's cleaned `Tags` column into numerical vectors using `TfidfVectorizer(stop_words="english")`.
   * **Similarity:** Computes pairwise cosine similarity scores between the searched product and all other items in the catalog.
   * **Ranking & Variety:** Sorts by similarity score, excludes the searched product itself (index `0`), and randomly samples `top_n` items from the top $top\_n \times 3$ closest matches.

3. **Notebook Prototypes (`recommendation_system.ipynb`):**

   * Also includes **Collaborative Filtering** (user-item rating matrix cosine similarity) and **Hybrid Filtering** (combining content-based and collaborative results).

---

## Getting Started

### Prerequisites

* Python **3.12+**
* [`uv`](https://docs.astral.sh/uv/) installed on your system

### 1. Clone the repository

```powershell
git clone <your-repo-url>
cd E-Commerce_Product_MRS_DCi
```

### 2. Install dependencies

```powershell
uv sync
```

*(Optional — only needed if you run the full spaCy model instead of `spacy.blank("en")` in the notebook):*

```powershell
uv run python -m spacy download en_core_web_sm
```

### 3. Verify static images

Ensure your custom assets are placed in `static/images/`:

* `static/images/logo.png` — PickPulse brand logo
* `static/images/hero-product.png` — Featured shoe image for the hero banner

### 4. (Optional) Regenerate CSV datasets

Open `recommendation_system.ipynb` and run all cells to rebuild:

* `data/clean_data.csv`
* `data/trending_products.csv`

### 5. Run the Flask server

```powershell
uv run python app.py
```

Open your browser and visit:

* **Home:** `http://127.0.0.1:5000/`
* **AI Search:** `http://127.0.0.1:5000/main`
* **All Products Catalog:** `http://127.0.0.1:5000/products`

---

## Application Routes

| Route | Method | Description |
| --- | --- | --- |
| `/` or `/index` | `GET` | Home page with hero banner, integrated search, and rotating trending products |
| `/main` | `GET` | AI product similarity search page |
| `/recommendations` | `POST` | Accepts `prod` (exact product name) and `nbr` (count, 1–20); returns TF-IDF matches |
| `/products` | `GET` | Paginated full catalog (`?page=1`, 24 unique products per page) |
| `/signup` | `POST` / `GET` | Saves a new user account to SQLite (`Signup` table) |
| `/signin` | `POST` / `GET` | Records a sign-in entry in SQLite (`Signin` table) |

---

## Example Product Searches

Copy and paste any of these exact names into the search bar on `/` or `/main`:

* `Nicole by OPI Nail Lacquer, Next Stop the Bikini Zone A59, .5 fl oz`
* `R+Co Aircraft Pomade Mousse, 5.6 Oz`
* `Candle Warmers Etc. Rustic Brown Hurricane Candle Warmer Lantern`
* `Recovery Complex Anti-Frizz Shine Serum by Bain de Terre for Unisex, 4.2 oz`
* `Alba Botanica Very Emollient Herbal Healing Body Lotion, 32 oz.`
* `Alaffia Body Lotion, Vanilla, 32 Oz`

To export all 4,041 unique product names to a local text file for easy reference:

```powershell
uv run python -c "import pandas as pd; df = pd.read_csv('data/clean_data.csv'); df['Name'].drop_duplicates().sort_values().to_csv('all_products.txt', index=False, header=False); print('Saved', df['Name'].nunique(), 'products')"
```

---

## Data Pipeline (`recommendation_system.ipynb`)

1. **Load raw TSV dataset** and inspect missing values and duplicates.
2. **Rename columns** cleanly (`ID`, `ProdID`, `Rating`, `ReviewCount`, `Category`, `Brand`, `Name`, `ImageURL`, `Description`, `Tags`) and fill missing values.
3. **Generate collision-free IDs** using `pd.factorize()` instead of regex digit extraction.
4. **Extract NLP tags** using spaCy (`nlp.pipe()` in batches) while keeping the original readable `Category`, `Brand`, and `Description` columns intact.
5. **Export outputs** to `data/clean_data.csv` and `data/trending_products.csv`.

---

## Troubleshooting

* **`OSError: [E050] Can't find model 'en_core_web_sm'`**
  * Run `uv run python -m spacy download en_core_web_sm`, or use `nlp = spacy.blank("en")`.
* **`AssertionError: View function mapping is overwriting an existing endpoint function: all_products`**
  * Ensure `@app.route("/products")` / `def all_products():` appears only **once** in `app.py` and above `if __name__ == "__main__":`.
* **`TemplateSyntaxError: Unexpected end of template`**
  * Verify `templates/main.html` ends with both closing `{% endif %}` tags, `</div>`, `<footer>`, `<script>` tags, `</body>`, and `</html>`.
* **Hero or logo image not displaying**
  * Confirm `static/images/logo.png` and `static/images/hero-product.png` exist in the exact paths listed above.
* **Missing product images**
  * Broken or missing Walmart `ImageURL` links automatically fall back to the Unsplash URLs listed in `FALLBACK_IMAGES` inside `app.py`.

---

## Future Enhancements

* \[ \] Add partial/fuzzy keyword matching and live autocomplete dropdown on search inputs
* \[ \] Hash passwords securely with `werkzeug.security` and implement session-based login
* \[ \] Wire Collaborative Filtering & Hybrid recommendations directly to the signed-in user
* \[ \] Add persistent shopping cart functionality backed by SQLite

---

## License

This project is open for educational, research, and portfolio use.