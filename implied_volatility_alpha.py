"""
Implied Volatility Alpha
=========================

This module defines alpha signals derived from options implied volatility (IV) data.

Data Fields Used:
    - implied_volatility_call_120 : IV for call options with 120-day maturity
    - implied_volatility_put_120  : IV for put options with 120-day maturity
    - implied_volatility_call_180 : IV for call options with 180-day maturity
    - implied_volatility_put_180  : IV for put options with 180-day maturity

Alpha Expressions:
    1. Volatility Skew (Put-Call Spread)
       Captures the difference between put and call IV at the same maturity.
       A higher put IV relative to call IV indicates greater demand for downside
       protection, often signaling bearish sentiment.

    2. IV Term Structure Slope
       Measures the difference between shorter-term and longer-term IV.
       Backwardation (short > long) can indicate near-term uncertainty or
       expected mean reversion.

    3. Normalized Skew Ratio
       Ratio of put IV to call IV, providing a scale-independent measure
       of the volatility skew.
"""


def volatility_skew_alpha(implied_volatility_put_120, implied_volatility_call_120):
    """
    Alpha 1: Volatility Skew (Put-Call IV Spread)

    Expression:
        implied_volatility_put_120 - implied_volatility_call_120

    Rationale:
        When put IV exceeds call IV, the market is pricing in higher demand
        for downside hedging. This skew tends to be predictive of future
        returns -- stocks with unusually high put skew often underperform.

    Expected Signal Direction: Negative (higher skew -> lower future returns)
    """
    return implied_volatility_put_120 - implied_volatility_call_120


def iv_term_structure_alpha(implied_volatility_call_120, implied_volatility_call_180):
    """
    Alpha 2: IV Term Structure Slope

    Expression:
        implied_volatility_call_120 - implied_volatility_call_180

    Rationale:
        A positive value (backwardation) means short-term IV is elevated
        relative to long-term IV, suggesting the market expects near-term
        volatility to subside. This often precedes a reversion in price,
        making it a contrarian signal.

    Expected Signal Direction: Negative (backwardation -> potential mean reversion)
    """
    return implied_volatility_call_120 - implied_volatility_call_180


def normalized_skew_ratio_alpha(implied_volatility_put_180, implied_volatility_call_180):
    """
    Alpha 3: Normalized Skew Ratio

    Expression:
        implied_volatility_put_180 / implied_volatility_call_180

    Rationale:
        A ratio above 1 indicates put IV dominates call IV, reflecting
        bearish sentiment. Using a ratio instead of a spread normalizes
        for the overall level of volatility, making the signal comparable
        across stocks with different IV regimes.

    Expected Signal Direction: Negative (ratio > 1 -> bearish outlook)
    """
    if implied_volatility_call_180 == 0:
        return 0
    return implied_volatility_put_180 / implied_volatility_call_180


# ---------------------------------------------------------------------------
# Alpha Summary Table
# ---------------------------------------------------------------------------
ALPHA_DEFINITIONS = [
    {
        "name": "Volatility Skew (Put-Call Spread)",
        "expression": "implied_volatility_put_120 - implied_volatility_call_120",
        "direction": "Short high-skew stocks",
        "fields": ["implied_volatility_put_120", "implied_volatility_call_120"],
    },
    {
        "name": "IV Term Structure Slope",
        "expression": "implied_volatility_call_120 - implied_volatility_call_180",
        "direction": "Short backwardated names",
        "fields": ["implied_volatility_call_120", "implied_volatility_call_180"],
    },
    {
        "name": "Normalized Skew Ratio",
        "expression": "implied_volatility_put_180 / implied_volatility_call_180",
        "direction": "Short high-ratio names",
        "fields": ["implied_volatility_put_180", "implied_volatility_call_180"],
    },
]

if __name__ == "__main__":
    print("Implied Volatility Alpha Definitions")
    print("=" * 50)
    for alpha in ALPHA_DEFINITIONS:
        print(f"\nAlpha : {alpha['name']}")
        print(f"  Expr : {alpha['expression']}")
        print(f"  Dir  : {alpha['direction']}")
        print(f"  Fields: {', '.join(alpha['fields'])}")
