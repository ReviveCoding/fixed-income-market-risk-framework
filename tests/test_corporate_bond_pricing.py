from fimrf.data_ingestion.synthetic_fallback import generate_market_data
from fimrf.instruments.corporate_bond import generate_corporate_bonds, compute_sensitivities


def test_corporate_bond_sensitivities_positive():
    rates, spreads = generate_market_data(n_days=300)
    positions = generate_corporate_bonds(n=20)
    sens = compute_sensitivities(positions, rates, spreads)
    assert len(sens) == 20
    assert sens["market_value"].sum() > 0
    assert sens["dv01"].sum() > 0
    assert sens["cs01"].sum() > 0


def test_shared_discount_shock_matches_independent_bumps(monkeypatch):
    import numpy as np
    from fimrf.instruments import corporate_bond as bonds

    positions = generate_corporate_bonds(n=100)
    positions = positions.drop_duplicates("rating")
    assert len(positions) == 5
    rates, spreads = generate_market_data(n_days=10)
    rate = rates.sort_values("date").iloc[-1]["DGS5"]
    spread_row = spreads.sort_values("date").iloc[-1]
    price = bonds.price_fixed_rate_bond
    calls = []

    def counted(*args):
        calls.append(args)
        return price(*args)

    monkeypatch.setattr(bonds, "price_fixed_rate_bond", counted)
    rows = compute_sensitivities(positions, rates, spreads)
    assert len(calls) == len(positions) * 2
    for row in rows.itertuples():
        spread = spread_row[row.rating + "_OAS"]
        args = (100, row.coupon_pct, int(row.maturity_years))
        base = price(*args, rate, spread)
        for value, bumped in [(row.dv01, price(*args, rate + .01, spread)),
                              (row.cs01, price(*args, rate, spread + .01))]:
            np.testing.assert_allclose(value, max((base - bumped) * row.notional / 100, 0), atol=1e-8)
        assert row.oas01 == row.cs01
