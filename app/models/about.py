from app.extensions import db

class AboutPage(db.Model):
    __tablename__ = 'about_page'
    id = db.Column(db.Integer, primary_key=True)
    hero_title = db.Column(db.String(255))
    hero_description = db.Column(db.Text)
    hero_image = db.Column(db.String(255))

    operations = db.relationship("Operation", backref="about_page", lazy=True, cascade="all, delete-orphan")
    focus_areas = db.relationship("FocusArea", backref="about_page", lazy=True, cascade="all, delete-orphan")
    core_pillars = db.relationship("CorePillar", backref="about_page", lazy=True, cascade="all, delete-orphan")
    team_members = db.relationship("TeamMember", backref="about_page", lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "hero_title": self.hero_title,
            "hero_description": self.hero_description,
            "hero_image": self.hero_image,
            "operations": [op.to_dict() for op in self.operations],
            "focus_areas": [fa.to_dict() for fa in self.focus_areas],
            "core_pillars": [cp.to_dict() for cp in self.core_pillars],
            "team_members": [tm.to_dict() for tm in self.team_members],
        }


class Operation(db.Model):
    __tablename__ = 'operations'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    description = db.Column(db.Text)
    image = db.Column(db.String(255))
    about_page_id = db.Column(db.Integer, db.ForeignKey('about_page.id'))

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "image": self.image,
            "about_page_id": self.about_page_id,
        }


class FocusArea(db.Model):
    __tablename__ = 'focus_areas'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    description = db.Column(db.Text)
    about_page_id = db.Column(db.Integer, db.ForeignKey('about_page.id'))

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "about_page_id": self.about_page_id,
        }


class CorePillar(db.Model):
    __tablename__ = 'core_pillars'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    description = db.Column(db.Text)
    icon = db.Column(db.String(255))
    about_page_id = db.Column(db.Integer, db.ForeignKey('about_page.id'))

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "icon": self.icon,
            "about_page_id": self.about_page_id,
        }


class TeamMember(db.Model):
    __tablename__ = 'team_members'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    role = db.Column(db.String(255))
    image = db.Column(db.String(255))
    facebook = db.Column(db.String(255))
    linkedin = db.Column(db.String(255))
    about_page_id = db.Column(db.Integer, db.ForeignKey('about_page.id'))

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "role": self.role,
            "image": self.image,
            "facebook": self.facebook,
            "linkedin": self.linkedin,
            "about_page_id": self.about_page_id,
        }
