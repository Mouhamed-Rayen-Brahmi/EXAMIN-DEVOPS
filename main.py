from flask import Flask, jsonify, request
from datetime import datetime
import logging

print("examin devops!")

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# In-memory data storage
sessions = []
participants = []

@app.route('/')
def home():
	return jsonify({
		"message": "Training Center API",
		"version": "1.0",
		"endpoints": [
			"/api/sessions",
			"/api/participants",
			"/api/health"
		]
	})

@app.route('/api/health')
def health():
	return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})

@app.route('/api/sessions', methods=['GET', 'POST'])
def manage_sessions():
	if request.method == 'GET':
		return jsonify(sessions)
    
	if request.method == 'POST':
		session_data = request.get_json()
		session_data['id'] = len(sessions) + 1
		sessions.append(session_data)
		logger.info(f"Session created: {session_data.get('titre')}")
		return jsonify(session_data), 201

@app.route('/api/sessions/<int:session_id>', methods=['GET'])
def get_session(session_id):
	session = next((s for s in sessions if s['id'] == session_id), None)
	if session:
		return jsonify(session)
	return jsonify({"error": "Session not found"}), 404

@app.route('/api/participants', methods=['GET', 'POST'])
def manage_participants():
	if request.method == 'GET':
		return jsonify(participants)
    
	if request.method == 'POST':
		participant_data = request.get_json()
		participant_data['id'] = len(participants) + 1
		participants.append(participant_data)
		logger.info(f"Participant created: {participant_data.get('nom')}")
		return jsonify(participant_data), 201

@app.route('/api/sessions/<int:session_id>/participants/<int:participant_id>', methods=['PUT'])
def register_participant(session_id, participant_id):
	session = next((s for s in sessions if s['id'] == session_id), None)
	participant = next((p for p in participants if p['id'] == participant_id), None)
    
	if not session or not participant:
		return jsonify({"error": "Session or Participant not found"}), 404
    
	if 'participants' not in session:
		session['participants'] = []
    
	if participant_id not in session['participants']:
		session['participants'].append(participant_id)
		logger.info(f"Participant {participant.get('nom')} registered to {session.get('titre')}")
    
	return jsonify(session)

if __name__ == '__main__':
	print("examin devops!")
	app.run(host='0.0.0.0', port=5000, debug=True)