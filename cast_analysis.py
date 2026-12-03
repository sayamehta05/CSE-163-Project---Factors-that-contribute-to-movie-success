import ast
import pandas as pd
import matplotlib.pyplot as plt


def get_lead_actor(value):
    """Return the ID of the first-billed actor, if available."""
    try:
        cast = ast.literal_eval(value)
        if cast:
            return min(cast, key=lambda actor: actor['order'])['id']
    except (ValueError, SyntaxError, TypeError, KeyError):
        pass
    return None


def load_data():
    """Clean and merge movie metadata and lead actor information."""
    movies = pd.read_csv('movies_metadata.csv', low_memory=False)
    credits = pd.read_csv('credits.csv', usecols=['id', 'cast'])
    movies['id'] = pd.to_numeric(movies['id'], errors='coerce')
    movies['revenue'] = pd.to_numeric(movies['revenue'], errors='coerce')
    movies['release_date'] = pd.to_datetime(
        movies['release_date'], errors='coerce'
    )
    movies = movies.dropna(subset=['id', 'release_date', 'revenue'])
    movies = movies[movies['revenue'] > 0].drop_duplicates('id')
    credits = credits.drop_duplicates('id')
    data = movies.merge(credits, on='id', how='inner')
    data['lead_actor'] = data['cast'].apply(get_lead_actor)
    return data.dropna(subset=['lead_actor']).copy()


def add_prior_revenue(data):
    """Calculate mean revenue of strictly earlier lead roles."""
    daily = data.groupby(['lead_actor', 'release_date'])['revenue']
    daily = daily.agg(['sum', 'count']).reset_index()
    daily = daily.sort_values(['lead_actor', 'release_date'])
    groups = daily.groupby('lead_actor')
    prior_sum = groups['sum'].cumsum() - daily['sum']
    daily['prior_count'] = groups['count'].cumsum() - daily['count']
    daily['prior_revenue'] = prior_sum / daily['prior_count'].replace(
        0, float('nan')
    )
    return data.merge(
        daily[['lead_actor', 'release_date', 'prior_count', 'prior_revenue']],
        on=['lead_actor', 'release_date']
    )


def main():
    """Print cast statistics and save a revenue comparison graph."""
    data = add_prior_revenue(load_data())
    experienced = data.dropna(subset=['prior_revenue'])
    print('Movies with lead actor:', len(data))
    print('Movies with recorded prior lead roles:', len(experienced))
    print('Correlation:', experienced['prior_revenue'].corr(
        experienced['revenue']))
    print(data.groupby(data['prior_count'] > 0)['revenue'].median())
    plt.figure()
    plt.scatter(experienced['prior_revenue'], experienced['revenue'],
                alpha=0.3)
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Average prior lead-role revenue ($)')
    plt.ylabel('Current movie revenue ($)')
    plt.title('Prior Lead Actor Revenue vs. Current Movie Revenue')
    plt.tight_layout()
    plt.savefig('cast_revenue.png')
    plt.close()


if __name__ == '__main__':
    main()
