from app.extensions import db


class OfficialStatistic(db.Model):
    """Published annual totals. Never individual incidents."""
    __tablename__ = "official_statistics"
    __table_args__ = (db.UniqueConstraint("year", "unit", "metric"),)

    id = db.Column(db.Integer, primary_key=True)
    year = db.Column(db.Integer, nullable=False)
    unit = db.Column(db.String(10), nullable=False)
    metric = db.Column(db.String(30), nullable=False)
    value = db.Column(db.Float, nullable=False)
    source = db.Column(db.String(120), nullable=False)
