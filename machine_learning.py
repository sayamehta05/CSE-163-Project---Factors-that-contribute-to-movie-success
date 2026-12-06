import pandas as pd
import matplotlib.pyplot as plt

from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, r2_score

from cast_analysis import load_data, add_prior_revenue


def prepare_data():
    """Prepare movie data for machine learning."""
    data = add_prior_revenue(load_data())

    data['budget'] = pd.to_numeric(
        data['budget'], errors='coerce'
    )
    data['runtime'] = pd.to_numeric(
        data['runtime'], errors='coerce'
    )

    data = data.dropna(subset=['budget', 'runtime'])
    data = data[(data['budget'] > 0) & (data['runtime'] > 0)].copy()

    data['release_month'] = data['release_date'].dt.month
    data['release_year'] = data['release_date'].dt.year
    data['prior_revenue'] = data['prior_revenue'].fillna(0)

    return data.sort_values('release_date')


def train_models(data):
    """Train and evaluate three revenue prediction models."""
    features = [
        'budget',
        'runtime',
        'release_year',
        'prior_count',
        'prior_revenue'
    ]

    X = data[features + ['release_month']]
    X = pd.get_dummies(
        X, columns=['release_month'], dtype=int
    )
    y = data['revenue']

    split = int(len(data) * 0.8)

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]
    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    models = {
        'Baseline': DummyRegressor(strategy='median'),
        'Linear Regression': LinearRegression(),
        'Decision Tree': DecisionTreeRegressor(
            max_depth=5, random_state=42
        )
    }

    print('Total movies:', len(data))
    print('Training movies:', len(X_train))
    print('Testing movies:', len(X_test))

    for name, model in models.items():
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        mae = mean_absolute_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)

        print('\n' + name)
        print('MAE:', round(mae, 2))
        print('R-squared:', round(r2, 4))

    return models['Decision Tree'], X.columns


def plot_feature_importance(model, features):
    """Plot the decision tree's feature importance."""
    importance = pd.Series(
        model.feature_importances_,
        index=features
    )

    importance.sort_values().plot(
        kind='barh', figsize=(10, 7)
    )

    plt.title('Feature Importance for Movie Revenue')
    plt.xlabel('Feature Importance')
    plt.ylabel('Movie Features')
    plt.tight_layout()
    plt.savefig('feature_importance.png')
    plt.close()


def main():
    """Run the machine learning analysis."""
    data = prepare_data()
    model, features = train_models(data)
    plot_feature_importance(model, features)


if __name__ == '__main__':
    main()
