from flask import Blueprint, jsonify
from routes.meetings import MEETINGS_DB

attendance_bp = Blueprint("attendance", __name__)

@attendance_bp.route("/<meeting_id>", methods=["GET"])
def get_attendance(meeting_id):

    meeting = MEETINGS_DB.get(meeting_id)
    if not meeting:
        return jsonify({"error": "Meeting not found"}), 404

    return jsonify(meeting["attendance"])
