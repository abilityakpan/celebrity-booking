from flask import Blueprint, render_template, request, jsonify
from flask_login import current_user, login_required
from app.models.chat import Message
from app.extensions import db
from app import socketio
from flask_socketio import emit

chat_bp = Blueprint('chat', __name__)


@chat_bp.route('/view')
def start_chat():
    history = Message.query.order_by(Message.id.asc()).all()
    return render_template('chat.html', history=history)


@socketio.on('message_event')
def handle_message(data):
    new_msg = Message(
        message_text=data['message'],
        sent_by=data['sent_by'],
        user_id=1
    )
    db.session.add(new_msg)
    db.session.commit()

    emit('display_message', data, broadcast=True)


@chat_bp.route('/send_message', methods=['POST'])
def send_message():
    # data sent via JavaScript
    data = request.get_json()

    if not data or 'message' not in data:
        return jsonify({"error": "No message provided"}), 400

    new_msg = Message(
        user_id=current_user.id,
        admin_id=1,
        message_text=data.get('message'),
        sent_by='user',
        payment_context=data.get('context', 'General')
    )
    db.session.add(new_msg)
    db.session.commit()

    return jsonify({'status': 'success', 'message': 'Message saved!'})
