from flask import Blueprint, request, jsonify, current_app
from services.summarizer import generate_summary, generate_mom
from routes.meetings import MEETINGS_DB

summaries_bp = Blueprint("summaries", __name__)

@summaries_bp.route("/generate", methods=["POST", "OPTIONS"])
def generate():

    if request.method == "OPTIONS":
        return jsonify({}), 200

    data = request.get_json(force=True)
    meeting_id = data.get("meeting_id")
    output_type = data.get("type", "both")

    meeting = MEETINGS_DB.get(meeting_id)
    if not meeting:
        return jsonify({"error": "Meeting not found"}), 404

    transcript = meeting["transcript"]
    api_key = current_app.config["GEMINI_API_KEY"]

    result = {}

    if output_type in ["summary", "both"]:
        result["summary"] = generate_summary(transcript, api_key)

    if output_type in ["mom", "both"]:
        result["mom"] = generate_mom(transcript, api_key)

    return jsonify(result)
