import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
print(BASE_DIR)

# =========================
# Load Dataset
# =========================
FILE_PATH = BASE_DIR / "data" / "Car_Cleaned_Data.csv"
df = pd.read_csv(FILE_PATH)

sns.set_style("whitegrid")


# =========================
# VISUALIZATIONS
# =========================

def price_distribution():

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.histplot(
        df["price"],
        bins=20,
        kde=True,
        color="steelblue",
        ax=ax
    )

    ax.set_title("Price Distribution")
    ax.set_xlabel("Price")
    ax.set_ylabel("Count")

    plt.tight_layout()
    return fig


def correlation_heatmap():

    fig, ax = plt.subplots(figsize=(12, 8))

    numeric_df = df.select_dtypes(include="number")

    sns.heatmap(
        numeric_df.corr(),
        cmap="coolwarm",
        annot=False,
        ax=ax
    )

    ax.set_title("Feature Correlation Heatmap")

    plt.tight_layout()
    return fig


def horsepower_vs_price():

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.scatterplot(
        data=df,
        x="horsepower",
        y="price",
        color="royalblue",
        ax=ax
    )

    ax.set_title("Horsepower vs Price")

    plt.tight_layout()
    return fig


def engine_size_vs_price():

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.regplot(
        data=df,
        x="engine-size",
        y="price",
        scatter_kws={"alpha": 0.6},
        line_kws={"color": "red"},
        ax=ax
    )

    ax.set_title("Engine Size vs Price")

    plt.tight_layout()
    return fig


def fuel_type_vs_price():

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.boxplot(
        data=df,
        x="fuel-type",
        y="price",
        palette="Set2",
        ax=ax
    )

    ax.set_title("Fuel Type vs Price")

    plt.tight_layout()
    return fig


def body_style_vs_price():

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.boxplot(
        data=df,
        x="body-style",
        y="price",
        palette="Set3",
        ax=ax
    )

    ax.set_title("Body Style vs Price")

    plt.tight_layout()
    return fig


def top_brands():

    fig, ax = plt.subplots(figsize=(10, 5))

    top = df["make"].value_counts().head(10)

    sns.barplot(
        x=top.values,
        y=top.index,
        hue=top.index,
        legend=False,
        ax=ax
    )

    ax.set_title("Top 10 Car Brands")
    ax.set_xlabel("Count")
    ax.set_ylabel("Brand")

    plt.tight_layout()
    return fig


def curb_weight_vs_price():

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.regplot(
        data=df,
        x="curb-weight",
        y="price",
        scatter_kws={"alpha": 0.6},
        line_kws={"color": "red"},
        ax=ax
    )

    ax.set_title("Curb Weight vs Price")

    plt.tight_layout()
    return fig


def width_vs_price():

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.regplot(
        data=df,
        x="width",
        y="price",
        scatter_kws={"alpha": 0.6},
        line_kws={"color": "red"},
        ax=ax
    )

    ax.set_title("Width vs Price")

    plt.tight_layout()
    return fig


# =========================
# PLOT ROUTER
# =========================

PLOTS = {
    "Price Distribution": price_distribution,
    "Correlation Heatmap": correlation_heatmap,
    "Horsepower vs Price": horsepower_vs_price,
    "Engine Size vs Price": engine_size_vs_price,
    "Fuel Type vs Price": fuel_type_vs_price,
    "Body Style vs Price": body_style_vs_price,
    "Top 10 Brands": top_brands,
    "Curb Weight vs Price": curb_weight_vs_price,
    "Width vs Price": width_vs_price
}


def generate_plot(choice):

    plot_function = PLOTS.get(choice)

    if plot_function:
        return plot_function()

    return price_distribution()


# =========================
# DATASET INSIGHTS
# =========================

def get_dataset_stats():

    total = len(df)
    avg_price = df["price"].mean()
    min_price = df["price"].min()
    max_price = df["price"].max()
    common_make = df["make"].mode()[0]

    return f"""
# 📊 Dataset Summary

### 🚗 Overview

✅ **Total Cars:** {total}

🏭 **Most Common Brand:** {common_make.title()}

---

### 💰 Price Statistics

📈 **Average Price:** ${avg_price:,.2f}

📉 **Minimum Price:** ${min_price:,.2f}

📊 **Maximum Price:** ${max_price:,.2f}

---

### 🔍 Key Insights

- Engine Size has a strong positive relationship with price.
- Horsepower is highly correlated with vehicle price.
- Heavier vehicles generally cost more.
- Toyota appears most frequently in the dataset.
"""