# app/routes/footer.py
from flask import Blueprint, jsonify, request
from app.extensions import db
from app.models.footer import FooterInfo
from status_codes import (
    HTTP_201_CREATED, HTTP_400_BAD_REQUEST, HTTP_404_NOT_FOUND, HTTP_200_OK
)

footer_bp = Blueprint("footer", __name__, url_prefix="/api/v1/footer")

# GET footer info
@footer_bp.route("/", methods=["GET"])
def get_footer():
    footer = FooterInfo.query.first()
    if not footer:
        return jsonify({"message": "No footer info found"}), HTTP_404_NOT_FOUND

    return jsonify({
        "id": footer.id,
        "address": footer.address,
        "phone": footer.phone,
        "email": footer.email,
        "facebook": footer.facebook,
        "twitter": footer.twitter,
        "instagram": footer.instagram,
        "youtube": footer.youtube,
    }), HTTP_200_OK


# CREATE footer info
@footer_bp.route("/", methods=["POST"])
def create_footer():
    data = request.get_json()

    # prevent multiple entries 
    existing = FooterInfo.query.first()
    if existing:
        return jsonify({"error": "Footer info already exists. Use PUT to update."}), HTTP_400_BAD_REQUEST

    footer = FooterInfo(
        address=data.get("address"),
        phone=data.get("phone"),
        email=data.get("email"),
        facebook=data.get("facebook"),
        twitter=data.get("twitter"),
        instagram=data.get("instagram"),
        youtube=data.get("youtube"),
    )

    db.session.add(footer)
    db.session.commit()

    return jsonify({
        "message": "Footer info created successfully",
        "id": footer.id
    }), HTTP_201_CREATED


# UPDATE footer info
@footer_bp.route("/", methods=["PUT"])
def update_footer():
    data = request.get_json()
    footer = FooterInfo.query.first()

    if not footer:
        return jsonify({"error": "No footer info found. Use POST to create first."}), HTTP_404_NOT_FOUND

    footer.address = data.get("address", footer.address)
    footer.phone = data.get("phone", footer.phone)
    footer.email = data.get("email", footer.email)
    footer.facebook = data.get("facebook", footer.facebook)
    footer.twitter = data.get("twitter", footer.twitter)
    footer.instagram = data.get("instagram", footer.instagram)
    footer.youtube = data.get("youtube", footer.youtube)

    db.session.commit()

    return jsonify({"message": "Footer info updated successfully"}), HTTP_200_OK
