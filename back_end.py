import mysql.connector
from flask import Flask, Response, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
cors = CORS(app)
app.config['CORS_HEADERS'] = 'Content-Type'


@app.route('/kallein_ostos')
def kallein_ostos():
    sql = (f"select vuosi, kausi, toteuma "
           f"from osto "
           f"where toteuma >= 30000000 "
           f"order by toteuma desc "
           f"limit 10")
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    paluujson = jsonify(tulos)
    return paluujson


@app.route('/alkoholiostot')
def alkoholiostot():
    sql = (f"select paakirja.nimi, osto.vuosi, osto.kausi, osto.toteuma "
           f"from osto, paakirja "
           f"where osto.paakirja_id = paakirja.paakirja_id "
           f"and paakirja.nimi like '%alkoholiostot%' "
           f"and osto.toteuma >= 5000 "
           f"order by osto.toteuma desc")
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    paluujson = jsonify(tulos)
    return paluujson


@app.route('/kalleimmat_kuukaudet')
def kalleimmat_kuukaudet():
    sql = (f"select kausi, count(*) "
           f"from osto "
           f"group by kausi "
           f"order by count(*) desc "
           f"limit 13")
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    paluujson = jsonify(tulos)
    return paluujson


@app.route('/talvikunnossapito')
def talvikunnossapito():
    sql = (f"select vuosi, count(*) "
           f"from osto "
           f"where paakirja_id in( "
           f"select paakirja_id "
           f"from paakirja "
           f"where nimi = 'Suola') "
           f"group by vuosi")
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    paluujson = jsonify(tulos)
    return paluujson


@app.route('/ulkomaiset_ostokset')
def ulkomaiset_ostokset():
    sql = (f"select toimittaja.nimi, toimiala.nimi, osto.vuosi, osto.toteuma "
           f"from osto, toimittaja, toimittaja_ryhma, toimiala "
           f"where osto.toimittaja_id = toimittaja.toimittaja_id "
           f"and toimittaja.toimittaja_ryhma_id = toimittaja_ryhma.toimittaja_ryhma_id "
           f"and osto.toimiala_id = toimiala.toimiala_id "
           f"and toimittaja_ryhma.nimi = 'Ulkomainen toimittaja' "
           f"and osto.toteuma >= 100000 "
           f"order by osto.toteuma desc "
           f"limit 7")
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    paluujson = jsonify(tulos)
    return paluujson


@app.route('/kukkabudjetti')
def kukkabudjetti():
    sql = (f"select toimittaja.nimi, count(*) "
           f"from osto, toimittaja "
           f"where osto.toimittaja_id = toimittaja.toimittaja_id "
           f"and toimittaja.nimi like '%kukka%' "
           f"group by toimittaja.nimi "
           f"order by count(*) desc "
           f"limit 8")
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    paluujson = jsonify(tulos)
    return paluujson


@app.route('/joulukuun_suurin_kuluttaja')
def joulukuun_suurin_kuluttaja():
    sql = (f"select toimittaja.nimi, count(*) as ostojen_maara "
           f"from osto, toimittaja "
           f"where osto.toimittaja_id = toimittaja.toimittaja_id "
           f"and osto.kausi like '%12' "
           f"group by toimittaja.nimi "
           f"having count(*) >= 300")
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    paluujson = jsonify(tulos)
    return paluujson


yhteys = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="hki24",
    user="root",
    password="Kakkapylly69",
    autocommit=True
)

if __name__ == "__main__":
    app.run(use_reloader=True, debug=True, host='127.0.0.1', port = 3000, threaded=False)