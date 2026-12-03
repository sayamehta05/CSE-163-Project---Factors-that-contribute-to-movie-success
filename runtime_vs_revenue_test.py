
import pandas as pd
import runtime_vs_revenue


def test_runtime_revenue():
    """Test runtime and revenue data."""
    movies = runtime_vs_revenue.load_data()

    assert len(movies) > 0
    assert movies["runtime"].notna().all()
    assert movies["revenue"].notna().all()
    assert (movies["runtime"] > 0).all()
    assert (movies["revenue"] > 0).all()


def main():
    """Run tests."""
    test_runtime_revenue()
    print("All tests passed!")


if __name__ == "__main__":
    main()
