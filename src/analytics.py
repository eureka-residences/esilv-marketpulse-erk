
"""
MarketPulse - TD07: Financial Analytics

This module implements the five quantitative functions
introduced in notebooks/01_analytics.ipynb.

The functions operate on canonical market observations:
{
    "date": "2026-09-01",
    "ticker": "AAPL",
    "close": 250.00
}
"""


def index_by_date(prices):
    """Index price observations by date."""
    return {row["date"]: row for row in prices}


def align_series(instrument_prices, benchmark_prices):
    """
    Align instrument and benchmark on their common dates.

    Both returned series are sorted chronologically.
    """
    instrument_by_date = index_by_date(instrument_prices)
    benchmark_by_date = index_by_date(benchmark_prices)

    common_dates = sorted(
        set(instrument_by_date) & set(benchmark_by_date)
    )

    if not common_dates:
        raise ValueError(
            "No common dates between instrument and benchmark."
        )

    aligned_instrument = [
        instrument_by_date[date] for date in common_dates
    ]

    aligned_benchmark = [
        benchmark_by_date[date] for date in common_dates
    ]

    return aligned_instrument, aligned_benchmark


def calculate_period_return(prices):
    """
    Calculate the period return in percent.

    Formula: (last_close / first_close - 1) * 100
    """
    if not prices:
        raise ValueError("Cannot compute return on an empty series.")

    first_close = float(prices[0]["close"])
    last_close = float(prices[-1]["close"])

    if first_close == 0:
        raise ZeroDivisionError("Initial price cannot be zero.")

    return (last_close / first_close - 1.0) * 100.0


def calculate_base_100(prices):
    """
    Normalize a series to a common base of 100.

    Formula: (current_close / first_close) * 100
    """
    if not prices:
        raise ValueError("Cannot calculate Base 100 on an empty series.")

    first_close = float(prices[0]["close"])

    if first_close == 0:
        raise ZeroDivisionError("Initial price cannot be zero.")

    result = []

    for row in prices:
        result.append({
            "date": row["date"],
            "ticker": row["ticker"],
            "value": float(row["close"]) / first_close * 100.0,
        })

    return result


def calculate_relative_performance(
    instrument_return, benchmark_return
):
    """
    Calculate relative performance in percentage points.

    Formula: instrument_return - benchmark_return
    """
    return instrument_return - benchmark_return
