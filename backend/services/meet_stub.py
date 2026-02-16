import uuid
from datetime import datetime

def generate_meeting_metadata(title, participants):
    return {
        "meeting_id": str(uuid.uuid4()),
        "title": title,
        "participants": participants,
        "created_at": datetime.utcnow().isoformat()
    }
