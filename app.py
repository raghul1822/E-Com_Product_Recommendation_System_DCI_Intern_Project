import random
from pathlib import Path

import pandas as pd
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
TRENDING_PRODUCTS_PATH = BASE_DIR / "data" / "trending_products.csv"
TRAIN_DATA_PATH = BASE_DIR / "data" / "clean_data.csv"

# Professional fallback product image pool from Unsplash
FALLBACK_IMAGES = [
    "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
    "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600",
    "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
    "https://images.unsplash.com/photo-1585386959984-a4155224a1ad?w=600",
    "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=600",
    "https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=600",
]
PRICES = [24, 29, 34, 40, 49, 55, 68, 79, 95, 112]

app = Flask(__name__)
app.config.update(
    SECRET_KEY="alskdjfwoeieiurlskdjfslkdjf",
    SQLALCHEMY_DATABASE_URI="sqlite:///ecom.db",
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
)

db = SQLAlchemy(app)

trending_products = pd.read_csv(TRENDING_PRODUCTS_PATH)
train_data = pd.read_csv(TRAIN_DATA_PATH)
train_data["Tags"] = train_data["Tags"].fillna("")


class Signup(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)


class Signin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)


def truncate(text: str, length: int = 46) -> str:
    text = str(text)
    return text[:length] + "..." if len(text) > length else text


def get_product_image(raw_url) -> str:
    """Return the first valid URL from Walmart's pipe-separated ImageURL, or an internet fallback."""
    if pd.notna(raw_url):
        first_url = str(raw_url).split("|")[0].strip()
        if first_url.startswith("http"):
            return first_url
    return random.choice(FALLBACK_IMAGES)


def attach_display_fields(df: pd.DataFrame) -> pd.DataFrame:
    """Ensure every product row has a clean DisplayImage and DisplayPrice."""
    out = df.copy().reset_index(drop=True)
    out["DisplayImage"] = out["ImageURL"].apply(get_product_image)
    out["DisplayPrice"] = [random.choice(PRICES) for _ in range(len(out))]
    return out


def content_based_recommendations(
    data: pd.DataFrame,
    item_name: str,
    top_n: int = 8,
    add_variety: bool = True,
) -> pd.DataFrame:
    if item_name not in data["Name"].values:
        return pd.DataFrame()

    tfidf_vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf_vectorizer.fit_transform(data["Tags"])
    cosine_similarities = cosine_similarity(tfidf_matrix, tfidf_matrix)

    item_index = data.index[data["Name"] == item_name][0]
    similar_items = sorted(
        enumerate(cosine_similarities[item_index]),
        key=lambda item: item[1],
        reverse=True,
    )

    if add_variety:
        pool_size = min(top_n * 3, len(similar_items) - 1)
        candidate_indices = [index for index, _ in similar_items[1 : pool_size + 1]]
        recommended_indices = random.sample(
            candidate_indices, min(top_n, len(candidate_indices))
        )
    else:
        recommended_indices = [index for index, _ in similar_items[1 : top_n + 1]]

    return attach_display_fields(
        data.iloc[recommended_indices][
            ["Name", "ReviewCount", "Brand", "ImageURL", "Rating"]
        ]
    )


def render_index(signup_message: str | None = None):
    # Dynamic rotating trending products on every refresh
    sample_count = min(8, len(trending_products))
    top_trending = attach_display_fields(trending_products.sample(n=sample_count))
    return render_template(
        "index.html",
        trending_products=top_trending,
        truncate=truncate,
        fallback_images=FALLBACK_IMAGES,
        signup_message=signup_message,
    )


with app.app_context():
    db.create_all()


@app.route("/")
@app.route("/index")
def index():
    return render_index()


@app.route("/main")
def main():
    return render_template(
        "main.html",
        content_based_rec=pd.DataFrame(),
        truncate=truncate,
        fallback_images=FALLBACK_IMAGES,
        is_all_products=False,
    )


@app.route("/products")
def all_products():
    page = request.args.get("page", 1, type=int)
    per_page = 24

    unique_df = train_data.drop_duplicates(subset=["Name"]).reset_index(drop=True)
    total_products = len(unique_df)
    total_pages = max(1, (total_products + per_page - 1) // per_page)
    page = max(1, min(page, total_pages))

    start = (page - 1) * per_page
    end = start + per_page
    page_df = attach_display_fields(
        unique_df.iloc[start:end][["Name", "ReviewCount", "Brand", "ImageURL", "Rating"]]
    )

    return render_template(
        "main.html",
        content_based_rec=page_df,
        truncate=truncate,
        fallback_images=FALLBACK_IMAGES,
        page=page,
        total_pages=total_pages,
        total_products=total_products,
        is_all_products=True,
    )



@app.route("/signup", methods=["POST", "GET"])
def signup():
    if request.method == "POST":
        signup_record = Signup(
            username=request.form["username"],
            email=request.form["email"],
            password=request.form["password"],
        )
        db.session.add(signup_record)
        db.session.commit()
        return render_index("Account created successfully!")
    return render_index()


@app.route("/signin", methods=["POST", "GET"])
def signin():
    if request.method == "POST":
        signin_record = Signin(
            username=request.form["signinUsername"],
            password=request.form["signinPassword"],
        )
        db.session.add(signin_record)
        db.session.commit()
        return render_index("Signed in successfully!")
    return render_index()


@app.route("/recommendations", methods=["POST", "GET"])
def recommendations():
    if request.method != "POST":
        return render_template(
            "main.html",
            content_based_rec=pd.DataFrame(),
            truncate=truncate,
            fallback_images=FALLBACK_IMAGES,
            is_all_products=False,
        )

    product = request.form.get("prod", "").strip()
    number_of_products = int(request.form.get("nbr", 8) or 8)
    recommended_products = content_based_recommendations(
        train_data,
        product,
        top_n=number_of_products,
        add_variety=True,
    )

    if recommended_products.empty:
        return render_template(
            "main.html",
            content_based_rec=pd.DataFrame(),
            message="No recommendations found for that exact product name.",
            truncate=truncate,
            fallback_images=FALLBACK_IMAGES,
            is_all_products=False,
        )

    return render_template(
        "main.html",
        content_based_rec=recommended_products,
        truncate=truncate,
        fallback_images=FALLBACK_IMAGES,
        is_all_products=False,
    )


if __name__ == "__main__":
    app.run(debug=True)
