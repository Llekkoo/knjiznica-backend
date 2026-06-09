import os

from flask import Flask, jsonify, request
from flask_cors import CORS
from sqlalchemy import func, or_

from extensions import db, migrate
from models import Autor, Clan, Knjiga, Posudba

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URI",
    "mysql+pymysql://root@localhost/knjiznica",
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate.init_app(app, db)


def filter_int(name):
    value = request.args.get(name, "", type=str)
    if value == "":
        return None
    return int(value)


def filter_bool(name):
    value = request.args.get(name, "", type=str)
    if value == "":
        return None
    return value.lower() in ("1", "true", "da", "yes")


def paginiraj(upit):
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)
    paginacija = upit.paginate(page=page, per_page=per_page, error_out=False)

    if page > paginacija.pages and paginacija.pages > 0:
        paginacija = upit.paginate(
            page=paginacija.pages, per_page=per_page, error_out=False
        )

    return jsonify(
        {
            "items": [item.to_dict() for item in paginacija.items],
            "page": paginacija.page,
            "per_page": paginacija.per_page,
            "total": paginacija.total,
            "pages": paginacija.pages,
        }
    )


@app.route("/")
def index():
    return "Knjiznica API"


@app.route("/dashboard", methods=["GET"])
def dashboard():
    broj_autora = Autor.query.count()
    broj_knjiga = Knjiga.query.count()
    broj_clanova = Clan.query.count()
    aktivne_posudbe = Posudba.query.filter_by(aktivna=True).count()
    prosjecna_godina = db.session.query(func.avg(Knjiga.godina)).scalar()

    return jsonify(
        {
            "broj_autora": broj_autora,
            "broj_knjiga": broj_knjiga,
            "broj_clanova": broj_clanova,
            "aktivne_posudbe": aktivne_posudbe,
            "prosjecna_godina": round(prosjecna_godina, 1) if prosjecna_godina else 0,
        }
    )


@app.route("/autori", methods=["GET"])
def autori():
    q = request.args.get("q", "", type=str)
    drzava = request.args.get("drzava", "", type=str)
    upit = Autor.query

    if q:
        pojam = f"%{q}%"
        upit = upit.filter(
            or_(
                Autor.ime.ilike(pojam),
                Autor.prezime.ilike(pojam),
                Autor.drzava.ilike(pojam),
            )
        )

    if drzava:
        upit = upit.filter(Autor.drzava == drzava)

    return paginiraj(upit.order_by(Autor.id))


@app.route("/autori/<int:id>", methods=["GET"])
def autor(id):
    autor_obj = Autor.query.filter_by(id=id).first_or_404()
    return jsonify(autor_obj.to_dict())


@app.route("/autori", methods=["POST"])
def novi_autor():
    data = request.get_json() or {}
    autor_obj = Autor(
        ime=data.get("ime"),
        prezime=data.get("prezime"),
        drzava=data.get("drzava"),
    )
    db.session.add(autor_obj)
    db.session.commit()
    return jsonify({"poruka": "Autor dodan.", "id": autor_obj.id}), 201


@app.route("/autori/<int:id>", methods=["PUT"])
def uredi_autor(id):
    autor_obj = Autor.query.filter_by(id=id).first_or_404()
    data = request.get_json() or {}
    autor_obj.ime = data.get("ime", autor_obj.ime)
    autor_obj.prezime = data.get("prezime", autor_obj.prezime)
    autor_obj.drzava = data.get("drzava", autor_obj.drzava)
    db.session.commit()
    return jsonify({"poruka": "Autor azuriran."})


@app.route("/autori/<int:id>", methods=["DELETE"])
def izbrisi_autor(id):
    autor_obj = Autor.query.filter_by(id=id).first_or_404()
    db.session.delete(autor_obj)
    db.session.commit()
    return jsonify({"poruka": "Autor izbrisan."})


@app.route("/autori-dropdown", methods=["GET"])
def autori_dropdown():
    return jsonify(
        [
            {"title": f"{a.ime} {a.prezime}", "value": a.id}
            for a in Autor.query.order_by(Autor.prezime).all()
        ]
    )


@app.route("/drzave-dropdown", methods=["GET"])
def drzave_dropdown():
    drzave = (
        db.session.query(Autor.drzava)
        .filter(Autor.drzava.isnot(None), Autor.drzava != "")
        .distinct()
        .order_by(Autor.drzava)
        .all()
    )
    return jsonify([{"title": d[0], "value": d[0]} for d in drzave])


@app.route("/knjige", methods=["GET"])
def knjige():
    q = request.args.get("q", "", type=str)
    autor_id = filter_int("autor_id")
    upit = Knjiga.query.outerjoin(Autor, Knjiga.autor_id == Autor.id)

    if q:
        pojam = f"%{q}%"
        upit = upit.filter(
            or_(
                Knjiga.naslov.ilike(pojam),
                Knjiga.isbn.ilike(pojam),
                Autor.ime.ilike(pojam),
                Autor.prezime.ilike(pojam),
            )
        )

    if autor_id:
        upit = upit.filter(Knjiga.autor_id == autor_id)

    return paginiraj(upit.order_by(Knjiga.id))


@app.route("/knjige/<int:id>", methods=["GET"])
def knjiga(id):
    knjiga_obj = Knjiga.query.filter_by(id=id).first_or_404()
    return jsonify(knjiga_obj.to_dict())


@app.route("/knjige", methods=["POST"])
def nova_knjiga():
    data = request.get_json() or {}
    knjiga_obj = Knjiga(
        naslov=data.get("naslov"),
        isbn=data.get("isbn"),
        godina=data.get("godina"),
        autor_id=data.get("autor_id"),
    )
    db.session.add(knjiga_obj)
    db.session.commit()
    return jsonify({"poruka": "Knjiga dodana.", "id": knjiga_obj.id}), 201


@app.route("/knjige/<int:id>", methods=["PUT"])
def uredi_knjiga(id):
    knjiga_obj = Knjiga.query.filter_by(id=id).first_or_404()
    data = request.get_json() or {}
    knjiga_obj.naslov = data.get("naslov", knjiga_obj.naslov)
    knjiga_obj.isbn = data.get("isbn", knjiga_obj.isbn)
    knjiga_obj.godina = data.get("godina", knjiga_obj.godina)
    knjiga_obj.autor_id = data.get("autor_id", knjiga_obj.autor_id)
    db.session.commit()
    return jsonify({"poruka": "Knjiga azurirana."})


@app.route("/knjige/<int:id>", methods=["DELETE"])
def izbrisi_knjiga(id):
    knjiga_obj = Knjiga.query.filter_by(id=id).first_or_404()
    db.session.delete(knjiga_obj)
    db.session.commit()
    return jsonify({"poruka": "Knjiga izbrisana."})


@app.route("/knjige-dropdown", methods=["GET"])
def knjige_dropdown():
    return jsonify(
        [
            {"title": k.naslov, "value": k.id}
            for k in Knjiga.query.order_by(Knjiga.naslov).all()
        ]
    )


@app.route("/clanovi", methods=["GET"])
def clanovi():
    q = request.args.get("q", "", type=str)
    upit = Clan.query

    if q:
        pojam = f"%{q}%"
        upit = upit.filter(
            or_(
                Clan.ime.ilike(pojam),
                Clan.prezime.ilike(pojam),
                Clan.email.ilike(pojam),
                Clan.telefon.ilike(pojam),
            )
        )

    return paginiraj(upit.order_by(Clan.id))


@app.route("/clanovi/<int:id>", methods=["GET"])
def clan(id):
    clan_obj = Clan.query.filter_by(id=id).first_or_404()
    return jsonify(clan_obj.to_dict())


@app.route("/clanovi", methods=["POST"])
def novi_clan():
    data = request.get_json() or {}
    clan_obj = Clan(
        ime=data.get("ime"),
        prezime=data.get("prezime"),
        email=data.get("email"),
        telefon=data.get("telefon"),
        datum_uclanjenja=data.get("datum_uclanjenja"),
    )
    db.session.add(clan_obj)
    db.session.commit()
    return jsonify({"poruka": "Clan dodan.", "id": clan_obj.id}), 201


@app.route("/clanovi/<int:id>", methods=["PUT"])
def uredi_clan(id):
    clan_obj = Clan.query.filter_by(id=id).first_or_404()
    data = request.get_json() or {}
    clan_obj.ime = data.get("ime", clan_obj.ime)
    clan_obj.prezime = data.get("prezime", clan_obj.prezime)
    clan_obj.email = data.get("email", clan_obj.email)
    clan_obj.telefon = data.get("telefon", clan_obj.telefon)
    clan_obj.datum_uclanjenja = data.get(
        "datum_uclanjenja", clan_obj.datum_uclanjenja
    )
    db.session.commit()
    return jsonify({"poruka": "Clan azuriran."})


@app.route("/clanovi/<int:id>", methods=["DELETE"])
def izbrisi_clan(id):
    clan_obj = Clan.query.filter_by(id=id).first_or_404()
    db.session.delete(clan_obj)
    db.session.commit()
    return jsonify({"poruka": "Clan izbrisan."})


@app.route("/clanovi-dropdown", methods=["GET"])
def clanovi_dropdown():
    return jsonify(
        [
            {"title": f"{c.ime} {c.prezime}", "value": c.id}
            for c in Clan.query.order_by(Clan.prezime).all()
        ]
    )


@app.route("/posudbe", methods=["GET"])
def posudbe():
    q = request.args.get("q", "", type=str)
    knjiga_id = filter_int("knjiga_id")
    clan_id = filter_int("clan_id")
    aktivna = filter_bool("aktivna")
    upit = Posudba.query.outerjoin(Knjiga).outerjoin(Clan)

    if q:
        pojam = f"%{q}%"
        upit = upit.filter(
            or_(
                Knjiga.naslov.ilike(pojam),
                Clan.ime.ilike(pojam),
                Clan.prezime.ilike(pojam),
                Posudba.datum_posudbe.ilike(pojam),
            )
        )

    if knjiga_id:
        upit = upit.filter(Posudba.knjiga_id == knjiga_id)

    if clan_id:
        upit = upit.filter(Posudba.clan_id == clan_id)

    if aktivna is not None:
        upit = upit.filter(Posudba.aktivna == aktivna)

    return paginiraj(upit.order_by(Posudba.id))


@app.route("/posudbe/<int:id>", methods=["GET"])
def posudba(id):
    posudba_obj = Posudba.query.filter_by(id=id).first_or_404()
    return jsonify(posudba_obj.to_dict())


@app.route("/posudbe", methods=["POST"])
def nova_posudba():
    data = request.get_json() or {}
    posudba_obj = Posudba(
        datum_posudbe=data.get("datum_posudbe"),
        datum_vracanja=data.get("datum_vracanja"),
        aktivna=data.get("aktivna", True),
        knjiga_id=data.get("knjiga_id"),
        clan_id=data.get("clan_id"),
    )
    db.session.add(posudba_obj)
    db.session.commit()
    return jsonify({"poruka": "Posudba dodana.", "id": posudba_obj.id}), 201


@app.route("/posudbe/<int:id>", methods=["PUT"])
def uredi_posudba(id):
    posudba_obj = Posudba.query.filter_by(id=id).first_or_404()
    data = request.get_json() or {}
    posudba_obj.datum_posudbe = data.get("datum_posudbe", posudba_obj.datum_posudbe)
    posudba_obj.datum_vracanja = data.get("datum_vracanja", posudba_obj.datum_vracanja)
    posudba_obj.aktivna = data.get("aktivna", posudba_obj.aktivna)
    posudba_obj.knjiga_id = data.get("knjiga_id", posudba_obj.knjiga_id)
    posudba_obj.clan_id = data.get("clan_id", posudba_obj.clan_id)
    db.session.commit()
    return jsonify({"poruka": "Posudba azurirana."})


@app.route("/posudbe/<int:id>", methods=["DELETE"])
def izbrisi_posudba(id):
    posudba_obj = Posudba.query.filter_by(id=id).first_or_404()
    db.session.delete(posudba_obj)
    db.session.commit()
    return jsonify({"poruka": "Posudba izbrisana."})


if __name__ == "__main__":
    app.run(debug=True, port=5005)
