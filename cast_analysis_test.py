import pandas as pd
from cast_analysis import get_lead_actor, add_prior_revenue


def test_get_lead_actor():
    """Test that the correct lead actor is selected."""
    cast = str([
        {'id': 100, 'order': 1},
        {'id': 200, 'order': 0}
    ])

    assert get_lead_actor(cast) == 200
    assert get_lead_actor('[]') is None
    assert get_lead_actor('invalid') is None


def test_add_prior_revenue():
    """Test calculations of previous movie revenue."""
    data = pd.DataFrame({
        'lead_actor': [1, 1, 1, 2],
        'release_date': pd.to_datetime([
            '2000-01-01',
            '2001-01-01',
            '2002-01-01',
            '2002-01-01'
        ]),
        'revenue': [100, 200, 300, 400]
    })

    result = add_prior_revenue(data)

    assert result['prior_count'].tolist() == [0, 1, 2, 0]
    assert pd.isna(result.loc[0, 'prior_revenue'])
    assert result.loc[1, 'prior_revenue'] == 100
    assert result.loc[2, 'prior_revenue'] == 150
    assert pd.isna(result.loc[3, 'prior_revenue'])


def test_same_release_date():
    """Test that same-day releases are excluded from history."""
    data = pd.DataFrame({
        'lead_actor': [1, 1, 1],
        'release_date': pd.to_datetime([
            '2000-01-01',
            '2000-01-01',
            '2001-01-01'
        ]),
        'revenue': [100, 200, 300]
    })

    result = add_prior_revenue(data)

    assert result['prior_count'].tolist() == [0, 0, 2]
    assert result.loc[2, 'prior_revenue'] == 150


def main():
    """Run all cast analysis tests."""
    test_get_lead_actor()
    test_add_prior_revenue()
    test_same_release_date()

    print('All cast analysis tests passed!')


if __name__ == '__main__':
    main()
