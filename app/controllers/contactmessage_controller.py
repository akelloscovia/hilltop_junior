from flask import Blueprint, request, jsonify, current_app
from datetime import datetime
from flask_jwt_extended import jwt_required
from status_codes import (
    HTTP_400_BAD_REQUEST,
    HTTP_500_INTERNAL_SERVER_ERROR,
    HTTP_201_CREATED,
    HTTP_200_OK,
    HTTP_404_NOT_FOUND,
)
from app.extensions import db
from app.models.contact_message import ContactMessage
import validators
import  requests

contact = Blueprint("contact", __name__, url_prefix="/api/v1/contact")


# --- Helper function for Brevo ---
def send_brevo_email(to_email, to_name, subject, body):
    url = "https://api.brevo.com/v3/smtp/email"
    payload = {
        "sender": {
            "name": current_app.config.get("SENDER_NAME", "Shamba Grains Limited"),
            "email": current_app.config.get("SENDER_EMAIL", "arindasherinah1@gmail.com"),
        },
        "to": [{"email": to_email, "name": to_name}],
        "subject": subject,
        "textContent": body,
    }
    headers = {
        "accept": "application/json",
        "api-key": current_app.config["BREVO_API_KEY"],
        "content-type": "application/json",
    }
    response = requests.post(url, json=payload, headers=headers)
    return response.json()


# --- Submit a contact message ---
@contact.route("", methods=["POST"])
def submit_contact():
    data = request.get_json(silent=True) or {}

    first_name = (data.get("first_name") or "").strip()
    last_name = (data.get("last_name") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    message = (data.get("message") or "").strip()

    if not first_name or not last_name or not message:
        return jsonify({"error": "first_name, last_name, and message are required."}), HTTP_400_BAD_REQUEST

    if email and not validators.email(email):
        return jsonify({"error": "Invalid email format."}), HTTP_400_BAD_REQUEST

    try:
        contact_msg = ContactMessage(
            first_name=first_name,
            last_name=last_name,
            email=email if email else None,
            phone=phone if phone else None,
            message=message,
        )
        db.session.add(contact_msg)
        db.session.commit()

        return jsonify({"message": "Message sent successfully."}), HTTP_201_CREATED
    except Exception:
        current_app.logger.exception("Failed to save contact message")
        db.session.rollback()
        return jsonify({"error": "Failed to submit message."}), HTTP_500_INTERNAL_SERVER_ERROR


# --- Get all messages ---
@contact.route("", methods=["GET"])
def get_messages():
    try:
        messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
        result = []
        for msg in messages:
            result.append({
                "id": msg.id,
                "first_name": msg.first_name,
                "last_name": msg.last_name,
                "email": msg.email,
                "phone": msg.phone,
                "message": msg.message,
                "reply": msg.reply,
                "created_at": msg.created_at.isoformat(),
            })
        return jsonify(result), HTTP_200_OK
    except Exception:
        current_app.logger.exception("Failed to fetch contact messages")
        return jsonify({"error": "Failed to load contact messages"}), HTTP_500_INTERNAL_SERVER_ERROR


# --- Reply to a message (and send email) ---
@contact.route("/<int:id>/reply", methods=["PUT"])
def update_reply(id):
    data = request.get_json()
    reply = (data.get("reply") or "").strip()

    if not reply:
        return jsonify({"error": "Reply text is required"}), HTTP_400_BAD_REQUEST

    contact_msg = ContactMessage.query.get(id)
    if not contact_msg:
        return jsonify({"error": "Message not found"}), HTTP_404_NOT_FOUND

    try:
        contact_msg.reply = reply
        contact_msg.replied_at = datetime.now()
        db.session.commit()

        # Send reply email if user provided one
        if contact_msg.email:
            try:
                result = send_brevo_email(
                    to_email=contact_msg.email,
                    to_name=contact_msg.first_name,
                    subject="Reply to your message",
                    body=f"Hi {contact_msg.first_name},\n\n"
                         f"Thanks for contacting us. Here's our reply:\n\n"
                         f"{reply}\n\n"
                         f"Best regards,\nShamba Grains Limited"
                )
                current_app.logger.info(f"Brevo send result: {result}")
            except Exception as e:
                current_app.logger.error(f"Email send failed: {e}")

        return jsonify({"message": "Reply updated and email sent"}), HTTP_200_OK

    except Exception:
        db.session.rollback()
        current_app.logger.exception("Failed to update reply")
        return jsonify({"error": "Failed to update reply"}), HTTP_500_INTERNAL_SERVER_ERROR


# --- Delete reply only ---
@contact.route("/<int:id>/reply", methods=["DELETE"])
def delete_reply(id):
    contact_msg = ContactMessage.query.get(id)
    if not contact_msg:
        return jsonify({"error": "Message not found"}), HTTP_404_NOT_FOUND

    contact_msg.reply = None
    db.session.commit()
    return jsonify({"message": "Reply deleted"}), HTTP_200_OK


# --- Delete entire message ---
@contact.route("/<int:id>", methods=["DELETE"])
def delete_message(id):
    contact_msg = ContactMessage.query.get(id)
    if not contact_msg:
        return jsonify({"error": "Message not found"}), HTTP_404_NOT_FOUND

    db.session.delete(contact_msg)
    db.session.commit()
    return jsonify({"message": "Message deleted"}), HTTP_200_OK
