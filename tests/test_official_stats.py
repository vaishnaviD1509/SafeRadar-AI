from app.services.official_stats import get_statistics, import_statistics


def test_values_and_no_duplicates(app):
    with app.app_context():
        assert get_statistics() == []
        assert import_statistics() == (30, 0)
        assert import_statistics() == (0, 0)
        values = {(r["year"], r["unit"], r["metric"]): r["value"] for r in get_statistics()}
        cases = [values[y, u, "cases"] for u in ("District", "City") for y in (2023, 2024, 2025)]
        assert cases == [343, 360, 434, 294, 263, 290]
        assert (values[2025, "District", "rape_victims"], values[2025, "City", "rape_victims"]) == (18, 11)
