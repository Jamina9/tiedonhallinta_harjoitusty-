import mysql.connector
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
cors = CORS(app)
app.config['CORS_HEADERS'] = 'Content-Type'

asetukset = {
    "host": "localhost",
    "port": 3306,
    "database": "hki24",
    "user": "root",
    "password": "Kakkapylly69",
    "use_pure": True,
}

kysymykset = {
    1: {
        "otsikko": "Kaupungin kallein yksittäinen ostos",
        "selitys": "Mikä on Helsingin kaupungin suurin yksittäinen ostos?",
        # Kaupungin kallein yksittäinen ostos
        "sql": """
            select vuosi as Vuosi, kausi as Kausi, toteuma as `Summa (€)`
            from osto
            order by toteuma desc
            limit 1;
        """,
    },
    2: {
        "otsikko": "Kuka on tehnyt kaupungin kalleimman ostoksen?",
        "selitys": "Mikä yritys on tehnyt kalleimman yksittäisen ostoksen?",
        # Kuka on tehnyt kaupungin kalleimman ostoksen?
        "sql": """
            select toimittaja.nimi as Yritys, osto.vuosi as Vuosi, osto.kausi as Kausi,
                   osto.toteuma as `Summa (€)`
            from osto, toimittaja
            where osto.toimittaja_id = toimittaja.toimittaja_id
            order by osto.toteuma desc
            limit 1;
        """,
    },
    3: {
        "otsikko": "Mitä Helsinkiläiset juo?",
        "selitys": "Mitkä ovat Helsingin suurimmat yksittäiset alkoholiostot?",
        # Mitä Helsinkiläiset juo?
        "sql": """
            select paakirja.nimi as Kirjaus, osto.vuosi as Vuosi, osto.kausi as Kausi,
                   osto.toteuma as `Summa (€)`
            from osto, paakirja
            where osto.paakirja_id = paakirja.paakirja_id
            and paakirja.paakirja_id in (454105, 454110)
            order by osto.toteuma desc
            limit 10;
        """,
    },
    4: {
        "otsikko": "Helsingin vuosilasku",
        "selitys": "Kuinka paljon Helsinki on ostanut vuosittain?",
        # Helsingin vuosilasku
        "sql": """
            select vuosi as Vuosi, sum(toteuma) as `Summa (€)`
            from osto
            group by vuosi
            order by vuosi;
        """,
    },
    5: {
        "otsikko": "Kalleimmat kuukaudet",
        "selitys": "Minkä kuukausien ostokertymä ylittää kaikkien kuukausien keskimääräisen ostokertymän?",
        # Kalleimmat kuukaudet
        "sql": """
            select kausi as Kausi, sum(toteuma) as `Summa (€)`
            from osto
            group by kausi
            having sum(toteuma) > (select sum(toteuma) / count(distinct kausi) from osto)
            order by sum(toteuma) desc
            limit 10;
        """,
    },
    6: {
        "otsikko": "Ulkomaiset ostokset",
        "selitys": "Mitkä ovat suurimmat kaupungin tekemät ostokset ulkomaalaisilta toimittajilta?",
        # Ulkomaiset ostokset
        "sql": """
            select toimittaja.nimi as Toimittaja, toimiala.nimi as Toimiala,
                   osto.vuosi as Vuosi, osto.toteuma as `Summa (€)`
            from osto, toimittaja, toimittaja_ryhma, toimiala
            where osto.toimittaja_id = toimittaja.toimittaja_id
            and toimittaja.toimittaja_ryhma_id = toimittaja_ryhma.toimittaja_ryhma_id
            and osto.toimiala_id = toimiala.toimiala_id
            and toimittaja_ryhma.nimi = 'Ulkomainen toimittaja'
            order by osto.toteuma desc
            limit 10;
        """,
    },
    7: {
        "otsikko": "Alkoholi, tupakka ja ruoka",
        "selitys": "Kuinka paljon Helsinki on käyttänyt rahaa alkoholiin, tupakkaan ja elintarvikkeisiin yhteensä?",
        # Alkoholi, tupakka ja ruoka
        "sql": """
            select paakirja.nimi as Kirjaus, sum(osto.toteuma) as `Summa (€)`
            from osto, paakirja
            where osto.paakirja_id = paakirja.paakirja_id
            and paakirja.paakirja_id in (454100, 454105, 454110, 454115)
            group by paakirja.nimi
            order by sum(osto.toteuma) desc;
        """,
    },
    8: {
        "otsikko": "Kaupungin kukkabudjetti",
        "selitys": "Kuinka paljon kaupunki on käyttänyt rahaa kukkakauppoihin?",
        # Kaupungin kukkabudjetti
        "sql": """
            select toimittaja.nimi as Kukkakauppa, sum(osto.toteuma) as `Summa (€)`
            from osto, toimittaja
            where osto.toimittaja_id = toimittaja.toimittaja_id
            and toimittaja.nimi like '%kukka%'
            group by toimittaja.nimi
            order by sum(osto.toteuma) desc
            limit 10;
        """,
    },
    9: {
        "otsikko": "Talvikunnossapito",
        "selitys": "Paljonko kaupunki on käyttänyt talvikunnossapitoon vuosittain?",
        # Talvikunnossapito
        "sql": """
            select vuosi as Vuosi,
                   sum(case when paakirja_id = 462800 then toteuma else 0 end) as `Suola (€)`,
                   sum(case when paakirja_id = 462750 then toteuma else 0 end) as `Hiekat (€)`,
                   sum(case when paakirja_id = 439300 then toteuma else 0 end) as `Talviurakointi (€)`,
                   sum(case when paakirja_id = 439150 then toteuma else 0 end) as `Kattolumien pudotus (€)`,
                   sum(toteuma) as `Yhteensä (€)`
            from osto
            where paakirja_id in (462800, 462750, 439150, 439300)
            group by vuosi
            order by vuosi;
        """,
    },
    10: {
        "otsikko": "Joulukuun suurin kuluttaja",
        "selitys": "Mikä on suurin joulukuun ostokirjaus, ja kuka sen on tehnyt?",
        # Joulukuun suurin kuluttaja
        "sql": """
            select osto.kausi as Kausi, toimiala.nimi as Toimiala, toimittaja.nimi as Toimittaja,
                   paakirja.nimi as Kirjaus, osto.toteuma as `Summa (€)`
            from osto, toimiala, toimittaja, paakirja
            where osto.toimiala_id = toimiala.toimiala_id
            and osto.toimittaja_id = toimittaja.toimittaja_id
            and osto.paakirja_id = paakirja.paakirja_id
            and osto.kausi like '%12'
            and osto.toteuma = (select max(toteuma) from osto where kausi like '%12');
        """,
    },
}


@app.route("/kysymys/<int:numero>")
def kysymys(numero):
    if numero not in kysymykset:
        return jsonify({"virhe": "Kysymystä ei löytynyt."}), 404
    valittu = kysymykset[numero]
    try:
        yhteys = mysql.connector.connect(**asetukset)
        kursori = yhteys.cursor()
        kursori.execute(valittu["sql"])
        rivit = kursori.fetchall()
        sarakkeet = kursori.column_names
        yhteys.close()
    except mysql.connector.Error as virhe:
        print(virhe)
        return jsonify({"virhe": "Tietokantayhteys tai kysely epäonnistui."}), 500
    return jsonify({
        "otsikko": valittu["otsikko"],
        "selitys": valittu["selitys"],
        "sarakkeet": sarakkeet,
        "rivit": rivit,
    })


if __name__ == "__main__":
    app.run(use_reloader=True, host="127.0.0.1", port=3000)

