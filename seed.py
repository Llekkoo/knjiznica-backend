import sys

from app import app
from extensions import db
from models import Autor, Clan, Knjiga, Posudba


def obrisi_sve():
    Posudba.query.delete()
    Knjiga.query.delete()
    Clan.query.delete()
    Autor.query.delete()
    db.session.commit()


def seed(force: bool = False):
    with app.app_context():
        if Autor.query.first() and not force:
            print("Baza vec ima podatke. Za ponovno punjenje: python seed.py --force")
            return

        if force:
            obrisi_sve()
            print("Stari podaci obrisani.")

        autori = [
            Autor(ime="Petar", prezime="Petrić", drzava="Hrvatska"),
            Autor(ime="Jana", prezime="Janić", drzava="Hrvatska"),
            Autor(ime="Ivan", prezime="Ivić", drzava="BiH"),
            Autor(ime="Maja", prezime="Marić", drzava="Hrvatska"),
            Autor(ime="Luka", prezime="Lukić", drzava="Srbija"),
            Autor(ime="Ana", prezime="Anić", drzava="Hrvatska"),
        ]
        db.session.add_all(autori)
        db.session.flush()

        knjige = [
            Knjiga(naslov="Uvod u programiranje", isbn="978-953-001-001-1", godina=2020, autor_id=autori[0].id),
            Knjiga(naslov="Python za pocetnike", isbn="978-953-001-002-8", godina=2021, autor_id=autori[0].id),
            Knjiga(naslov="Baze podataka – kraci vodic", isbn="978-953-001-003-5", godina=2019, autor_id=autori[0].id),
            Knjiga(naslov="Matematika 1", isbn="978-953-001-004-2", godina=2018, autor_id=autori[1].id),
            Knjiga(naslov="Matematika 2", isbn="978-953-001-005-9", godina=2019, autor_id=autori[1].id),
            Knjiga(naslov="Povijest Hrvatske", isbn="978-953-001-006-6", godina=2015, autor_id=autori[2].id),
            Knjiga(naslov="Povijest svijeta", isbn="978-953-001-007-3", godina=2016, autor_id=autori[2].id),
            Knjiga(naslov="100 jednostavnih recepata", isbn="978-953-001-008-0", godina=2022, autor_id=autori[3].id),
            Knjiga(naslov="Kuhanje za studente", isbn="978-953-001-009-7", godina=2023, autor_id=autori[3].id),
            Knjiga(naslov="Putovanja po Balkanu", isbn="978-953-001-010-3", godina=2017, autor_id=autori[4].id),
            Knjiga(naslov="Mostar i okolica", isbn="978-953-001-011-0", godina=2020, autor_id=autori[4].id),
            Knjiga(naslov="Kako nauciti engleski", isbn="978-953-001-012-7", godina=2021, autor_id=autori[5].id),
            Knjiga(naslov="Engleski za svakodnevicu", isbn="978-953-001-013-4", godina=2022, autor_id=autori[5].id),
            Knjiga(naslov="Na Drini cuprija", isbn="978-953-001-014-1", godina=1945, autor_id=autori[2].id),
            Knjiga(naslov="Lijepa nasa domovino – zbornik", isbn="978-953-001-015-8", godina=2010, autor_id=autori[1].id),
        ]
        db.session.add_all(knjige)

        clanovi = [
            Clan(ime="Ana", prezime="Anić", email="ana.anic@mail.com", telefon="061-100-001", datum_uclanjenja="2023-01-10"),
            Clan(ime="Ivan", prezime="Ivić", email="ivan.ivic@mail.com", telefon="061-100-002", datum_uclanjenja="2023-02-15"),
            Clan(ime="Marko", prezime="Marković", email="marko.markovic@mail.com", telefon="061-100-003", datum_uclanjenja="2023-03-20"),
            Clan(ime="Petra", prezime="Petrić", email="petra.petric@mail.com", telefon="061-100-004", datum_uclanjenja="2023-04-05"),
            Clan(ime="Luka", prezime="Lukić", email="luka.lukic@mail.com", telefon="061-100-005", datum_uclanjenja="2023-05-12"),
            Clan(ime="Maja", prezime="Marić", email="maja.maric@mail.com", telefon="061-100-006", datum_uclanjenja="2023-06-18"),
            Clan(ime="Sara", prezime="Sarić", email="sara.saric@mail.com", telefon="061-100-007", datum_uclanjenja="2024-01-08"),
            Clan(ime="Tomislav", prezime="Tomić", email="tomislav.tomic@mail.com", telefon="061-100-008", datum_uclanjenja="2024-02-22"),
            Clan(ime="Ivana", prezime="Ivanović", email="ivana.ivanovic@mail.com", telefon="061-100-009", datum_uclanjenja="2024-03-30"),
            Clan(ime="Josip", prezime="Jozić", email="josip.jozic@mail.com", telefon="061-100-010", datum_uclanjenja="2024-09-01"),
        ]
        db.session.add_all(clanovi)
        db.session.flush()

        posudbe = [
            Posudba(datum_posudbe="2025-01-05", datum_vracanja="2025-01-20", aktivna=False, knjiga_id=knjige[0].id, clan_id=clanovi[0].id),
            Posudba(datum_posudbe="2025-02-10", datum_vracanja="2025-02-24", aktivna=False, knjiga_id=knjige[1].id, clan_id=clanovi[1].id),
            Posudba(datum_posudbe="2025-03-01", datum_vracanja="2025-03-15", aktivna=False, knjiga_id=knjige[5].id, clan_id=clanovi[2].id),
            Posudba(datum_posudbe="2025-04-12", aktivna=True, knjiga_id=knjige[7].id, clan_id=clanovi[3].id),
            Posudba(datum_posudbe="2025-05-01", aktivna=True, knjiga_id=knjige[11].id, clan_id=clanovi[4].id),
            Posudba(datum_posudbe="2025-05-10", aktivna=True, knjiga_id=knjige[12].id, clan_id=clanovi[5].id),
            Posudba(datum_posudbe="2025-05-15", aktivna=True, knjiga_id=knjige[2].id, clan_id=clanovi[6].id),
            Posudba(datum_posudbe="2025-05-18", aktivna=False, datum_vracanja="2025-06-01", knjiga_id=knjige[9].id, clan_id=clanovi[7].id),
            Posudba(datum_posudbe="2025-06-01", aktivna=True, knjiga_id=knjige[13].id, clan_id=clanovi[8].id),
            Posudba(datum_posudbe="2025-06-05", aktivna=True, knjiga_id=knjige[4].id, clan_id=clanovi[9].id),
            Posudba(datum_posudbe="2025-06-10", aktivna=False, datum_vracanja="2025-06-20", knjiga_id=knjige[3].id, clan_id=clanovi[0].id),
            Posudba(datum_posudbe="2025-06-12", aktivna=True, knjiga_id=knjige[14].id, clan_id=clanovi[2].id),
        ]
        db.session.add_all(posudbe)
        db.session.commit()

        print("Ubaceno:")
        print(f"  - {len(autori)} autora")
        print(f"  - {len(knjige)} knjiga")
        print(f"  - {len(clanovi)} clanova")
        print(f"  - {len(posudbe)} posudbi")


if __name__ == "__main__":
    force = "--force" in sys.argv
    seed(force=force)
