from app import create_app, db
from database.models import Device
from config import get_config
from datetime import datetime

config = get_config()
app = create_app(config)

with app.app_context():
    devices = Device.query.all()
    for device in devices:
        device.last_seen = datetime.utcnow()
    db.session.commit()
    print(f"Updated {len(devices)} device timestamps")