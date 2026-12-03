import pandas as pd
import numpy as np

from sklearn.tree import DecisionTreeRegressor
from machine_learning import prepare_data, train_models


def test_prepare_data():
    """Test that the prepared data meets model requirements."""
    data = prepare_data()

    assert len(data) > 0
    assert (data['budget'] > 0).all()
    assert (data['runtime'] > 0).all()
    assert (data['revenue'] > 0).all()
    assert (data['prior_count'] >= 0).all()

    assert data['release_month'].between(1, 12).all()
    assert data['release_date'].is_monotonic_increasing

    columns = [
        'budget',
        'runtime',
        'release_year',
        'release_month',
        'prior_count',
        'prior_revenue',
        'revenue'
    ]

    assert not data[columns].isna().any().any()

    print('Data preparation tests passed!')


def test_train_models():
    """Test model training using a small movie dataset."""
    data = pd.DataFrame({
        'budget': [100, 200, 300, 400, 500,
                   600, 700, 800, 900, 1000],
        'runtime': [100] * 10,
        'release_year': [2000] * 10,
        'release_month': [1] * 10,
        'prior_count': [0] * 10,
        'prior_revenue': [0] * 10,
        'revenue': [200, 400, 600, 800, 1000,
                    1200, 1400, 1600, 1800, 2000]
    })

    model, features = train_models(data)

    assert isinstance(model, DecisionTreeRegressor)
    assert len(model.feature_importances_) == len(features)
    assert (model.feature_importances_ >= 0).all()
    assert np.isclose(model.feature_importances_.sum(), 1)

    print('Model training tests passed!')


def main():
    """Run all machine learning tests."""
    test_prepare_data()
    test_train_models()

    print('All machine learning tests passed!')


if __name__ == '__main__':
    main()
