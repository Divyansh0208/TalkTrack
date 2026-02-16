def analyze_attendance(transcript, participants):
    attendance = {}

    for p in participants:
        attendance[p] = {
            "present": False,
            "speaking_turns": 0,
            "engagement": "Low"
        }

    for line in transcript.split("\n"):
        for p in participants:
            if line.lower().startswith(p.lower()):
                attendance[p]["present"] = True
                attendance[p]["speaking_turns"] += 1

    for p, data in attendance.items():
        if data["speaking_turns"] >= 5:
            data["engagement"] = "High"
        elif data["speaking_turns"] >= 2:
            data["engagement"] = "Medium"

    return attendance
