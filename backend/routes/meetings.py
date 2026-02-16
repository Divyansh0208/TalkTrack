from flask import Blueprint, request, jsonify
from services.meet_stub import generate_meeting_metadata
from services.audio_service import process_transcript
from services.attendance_service import analyze_attendance

meetings_bp = Blueprint("meetings", __name__)

MEETINGS_DB = {}

@meetings_bp.route("/create", methods=["POST", "OPTIONS"])
def create_meeting():

    if request.method == "OPTIONS":
        return jsonify({}), 200

    data = request.get_json(force=True)

    title = data.get("title")
    participants = data.get("participants", [])
    transcript = data.get("transcript")

    if not title or not transcript:
        return jsonify({"error": "Title and transcript required"}), 400

    metadata = generate_meeting_metadata(title, participants)
    clean_transcript = process_transcript(transcript)

    # 🧠 AUTONOMOUS ATTENDANCE BOT RUNS HERE
    attendance = analyze_attendance(clean_transcript, participants)

    metadata["transcript"] = clean_transcript
    metadata["attendance"] = attendance

    MEETINGS_DB[metadata["meeting_id"]] = metadata

    return jsonify({
        "message": "Meeting created",
        "meeting_id": metadata["meeting_id"]
    })
