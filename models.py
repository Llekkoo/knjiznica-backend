from extensions import db


class Autor(db.Model):
    __tablename__ = "autori"

    id = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(50), nullable=False)
    prezime = db.Column(db.String(50), nullable=False)
    drzava = db.Column(db.String(50), nullable=True)

    knjige = db.relationship("Knjiga", backref="autor", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "ime": self.ime,
            "prezime": self.prezime,
            "drzava": self.drzava or "",
        }


class Knjiga(db.Model):
    __tablename__ = "knjige"

    id = db.Column(db.Integer, primary_key=True)
    naslov = db.Column(db.String(120), nullable=False)
    isbn = db.Column(db.String(20), nullable=True)
    godina = db.Column(db.Integer, nullable=True)
    autor_id = db.Column(db.Integer, db.ForeignKey("autori.id"), nullable=True)

    posudbe = db.relationship("Posudba", backref="knjiga", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "naslov": self.naslov,
            "isbn": self.isbn or "",
            "godina": self.godina,
            "autor_id": self.autor_id,
            "autor_ime_prezime": (
                f"{self.autor.ime} {self.autor.prezime}" if self.autor else ""
            ),
        }


class Clan(db.Model):
    __tablename__ = "clanovi"

    id = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(50), nullable=False)
    prezime = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    telefon = db.Column(db.String(30), nullable=True)
    datum_uclanjenja = db.Column(db.String(10), nullable=True)

    posudbe = db.relationship("Posudba", backref="clan", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "ime": self.ime,
            "prezime": self.prezime,
            "email": self.email,
            "telefon": self.telefon or "",
            "datum_uclanjenja": self.datum_uclanjenja or "",
        }


class Posudba(db.Model):
    __tablename__ = "posudbe"

    id = db.Column(db.Integer, primary_key=True)
    datum_posudbe = db.Column(db.String(10), nullable=False)
    datum_vracanja = db.Column(db.String(10), nullable=True)
    aktivna = db.Column(db.Boolean, default=True, nullable=False)

    knjiga_id = db.Column(db.Integer, db.ForeignKey("knjige.id"), nullable=False)
    clan_id = db.Column(db.Integer, db.ForeignKey("clanovi.id"), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "datum_posudbe": self.datum_posudbe,
            "datum_vracanja": self.datum_vracanja or "",
            "aktivna": self.aktivna,
            "knjiga_id": self.knjiga_id,
            "clan_id": self.clan_id,
            "knjiga_naslov": self.knjiga.naslov if self.knjiga else "",
            "clan_ime_prezime": (
                f"{self.clan.ime} {self.clan.prezime}" if self.clan else ""
            ),
        }
