
import ast
import pandas as pd
import matplotlib.pyplot as plt


def load_data() -> pd.DataFrame:
    """Load and clean the movie dataset."""
    movies = pd.read_csv("movies_metadata.csv", low_memory=False)

    # Convert budget and revenue into numeric values
    movies["budget"] = pd.to_numeric(
        movies["budget"], errors="coerce"
    )
    movies["revenue"] = pd.to_numeric(
        movies["revenue"], errors="coerce"
    )
    movies["runtime"] = pd.to_numeric(
        movies["runtime"], errors="coerce"
    )

    # Keep movies with valid financial information
    movies = movies[
        (movies["budget"] > 0) &
        (movies["revenue"] > 0)
    ].copy()

    # Convert release dates into datetime values
    movies["release_date"] = pd.to_datetime(
        movies["release_date"], errors="coerce"
    )

    movies = movies.dropna(subset=["release_date"])

    return movies


def budget_revenue_graph(movies: pd.DataFrame) -> None:
    """Compare production budget and worldwide revenue."""
    plt.figure()
    plt.scatter(movies["budget"], movies["revenue"])

    plt.title("Production Budget vs. Worldwide Revenue")
    plt.xlabel("Production Budget ($)")
    plt.ylabel("Worldwide Revenue ($)")

    plt.tight_layout()
    plt.savefig("budget_revenue.png")
    plt.show()
    plt.close()


def runtime_revenue_graph(movies: pd.DataFrame) -> None:
    """Compare movie runtime and worldwide revenue."""
    data = movies.dropna(subset=["runtime"])

    plt.figure()
    plt.scatter(data["runtime"], data["revenue"])

    plt.title("Movie Runtime vs. Worldwide Revenue")
    plt.xlabel("Runtime (minutes)")
    plt.ylabel("Worldwide Revenue ($)")

    plt.tight_layout()
    plt.savefig("runtime_revenue.png")
    plt.show()
    plt.close()


def season_revenue_graph(movies: pd.DataFrame) -> None:
    """Compare median revenue across release seasons."""
    data = movies.copy()

    seasons = {
        12: "Winter", 1: "Winter", 2: "Winter",
        3: "Spring", 4: "Spring", 5: "Spring",
        6: "Summer", 7: "Summer", 8: "Summer",
        9: "Fall", 10: "Fall", 11: "Fall"
    }

    data["season"] = data["release_date"].dt.month.map(seasons)

    median_revenue = data.groupby("season")["revenue"].median()

    median_revenue = median_revenue.reindex(
        ["Winter", "Spring", "Summer", "Fall"]
    )

    plt.figure()
    median_revenue.plot(kind="bar")

    plt.title("Median Movie Revenue by Release Season")
    plt.xlabel("Release Season")
    plt.ylabel("Median Worldwide Revenue ($)")

    plt.tight_layout()
    plt.savefig("season_revenue.png")
    plt.show()
    plt.close()


def genre_revenue_graph(movies: pd.DataFrame) -> None:
    """Compare revenue across the most common movie genres."""

    def get_first_genre(value):
        try:
            genres = ast.literal_eval(value)
            if genres:
                return genres[0]["name"]
        except (ValueError, SyntaxError, TypeError):
            pass
        return None

    data = movies.copy()
    data["genre"] = data["genres"].apply(get_first_genre)
    data = data.dropna(subset=["genre"])

    # Select the five most common genres
    top_genres = data["genre"].value_counts().head(5).index
    data = data[data["genre"].isin(top_genres)]

    plt.figure()
    data.boxplot(column="revenue", by="genre")

    plt.title("Worldwide Revenue by Movie Genre")
    plt.suptitle("")
    plt.xlabel("Genre")
    plt.ylabel("Worldwide Revenue ($)")

    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("genre_revenue.png")
    plt.show()
    plt.close()


def main():
    movies = load_data()

    print("Dataset shape:", movies.shape)
    print(movies.head())

    budget_revenue_graph(movies)
    runtime_revenue_graph(movies)
    season_revenue_graph(movies)
    genre_revenue_graph(movies)


if __name__ == "__main__":
    main()
