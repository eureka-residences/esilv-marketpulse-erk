from pathlib import Path
import csv
import json

from analytics import (
    align_series,
    calculate_period_return,
    calculate_base_100,
    calculate_relative_performance,
)


DATA_DIR = Path("data/sample")

LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        prices = list(csv.DictReader(file))

    # CSV values are strings. Convert prices to numeric values.
    for row in prices:
        row["close"] = float(row["close"])

    return prices


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def main():
    instruments = load_instruments()
    prices = load_prices()

    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices = filter_prices(
        prices, instrument["ticker"]
    )
    benchmark_prices = filter_prices(
        prices, benchmark["ticker"]
    )

    # TD07 - Align observations on common dates.
    aligned_instrument, aligned_benchmark = align_series(
        instrument_prices, benchmark_prices
    )

    # TD07 - Calculate period returns.
    instrument_return = calculate_period_return(
        aligned_instrument
    )
    benchmark_return = calculate_period_return(
        aligned_benchmark
    )

    # TD07 - Calculate relative performance.
    relative_performance = calculate_relative_performance(
        instrument_return, benchmark_return
    )

    # TD07 - Normalize both series to Base 100.
    instrument_base100 = calculate_base_100(aligned_instrument)
    benchmark_base100 = calculate_base_100(aligned_benchmark)

    instrument_latest = aligned_instrument[-1]
    benchmark_latest = aligned_benchmark[-1]

    print("=== MarketPulse ===")
    print()

    print("Instrument")
    print(f"{instrument['ticker']} - {instrument['name']}")
    print(
        f"Last price: {instrument_latest['close']:.2f} "
        f"{instrument['currency']}"
    )
    print()

    print("Benchmark")
    print(f"{benchmark['ticker']} - {benchmark['name']}")
    print(f"Last level: {benchmark_latest['close']:.2f}")
    print()

    print(f"Period: {LOOKBACK_LABEL}")
    print(f"Interval: {INTERVAL_LABEL}")
    print()

    print("Observations")
    print(f"{instrument['ticker']}: {len(instrument_prices)}")
    print(f"{benchmark['ticker']}: {len(benchmark_prices)}")
    print(f"Aligned dates: {len(aligned_instrument)}")
    print()

    print("=== Performance Analysis ===")
    print(f"{instrument['ticker']} return: {instrument_return:+.2f}%")
    print(f"{benchmark['ticker']} return: {benchmark_return:+.2f}%")
    print(
        f"Relative performance: "
        f"{relative_performance:+.2f} percentage points"
    )
    print()

    print("=== Base 100 ===")
    print(
        f"{instrument['ticker']}: "
        f"{instrument_base100[0]['value']:.2f} -> "
        f"{instrument_base100[-1]['value']:.2f}"
    )
    print(
        f"{benchmark['ticker']}: "
        f"{benchmark_base100[0]['value']:.2f} -> "
        f"{benchmark_base100[-1]['value']:.2f}"
    )


if __name__ == "__main__":
    main()
