from pathlib import Path

import pandas as pd
from sqlalchemy import inspect

from app.extensions import db
from app.models.official_stat import OfficialStatistic

CSV_PATH = Path(__file__).resolve().parents[2] / "data/official/kalaburagi_official_statistics.csv"


def import_statistics(path=CSV_PATH):
    """Insert or update rows; safe to run repeatedly. Returns (added, updated)."""
    frame = pd.read_csv(path)
    if frame.isna().any().any() or not set(frame.unit) <= {"District", "City"}:
        raise ValueError("The CSV has empty cells or an unknown reporting unit.")
    OfficialStatistic.__table__.create(db.engine, checkfirst=True)
    added = updated = 0
    for r in frame.to_dict("records"):
        key = {"year": int(r["year"]), "unit": r["unit"], "metric": r["metric"]}
        row = OfficialStatistic.query.filter_by(**key).first()
        if row is None:
            db.session.add(OfficialStatistic(**key, value=float(r["value"]), source=r["source"]))
            added += 1
        elif (row.value, row.source) != (float(r["value"]), r["source"]):
            row.value, row.source = float(r["value"]), r["source"]
            updated += 1
    db.session.commit()
    return added, updated


def get_statistics():
    if not inspect(db.engine).has_table(OfficialStatistic.__tablename__):
        return []
    rows = OfficialStatistic.query.order_by(OfficialStatistic.year).all()
    return [{"year": r.year, "unit": r.unit, "metric": r.metric,
             "value": r.value, "source": r.source} for r in rows]
