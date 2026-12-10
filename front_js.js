const kysymykset = [
    {
        nimi: "Kaupungin kallein yksittäinen ostos",
        selitys: "Helsingin kaupungin suurimmat yksittäiset ostokset.",
        osoite: "kallein_ostos",
        sarakkeet: ["Vuosi", "Kausi", "Summa (€)"]
    },
    {
        nimi: "Helsinkiläisten juomatottumukset",
        selitys: "Helsingin kaupungin suurimmat alkoholiostot, järjestettynä summan mukaan suurimmasta pienimpään",
        osoite: "alkoholiostot",
        sarakkeet: ["Kirjaus", "Vuosi", "Kausi", "Summa (€)"]
    },
    {
        nimi: "Kalleimmat kuukaudet",
        selitys: "Kuukaudet, joiden aikana Helsinki on tehnyt eniten ostoja",
        osoite: "kalleimmat_kuukaudet",
        sarakkeet: ["Kausi", "Ostojen määrä"]
    },
    {
        nimi: "Talvikunnossapito",
        selitys: "Kaupungin vuosittaisten suolausostojen lukumäärä",
        osoite: "talvikunnossapito",
        sarakkeet: ["Vuosi", "Ostojen määrä"]
    },
    {
        nimi: "Ulkomaiset ostokset",
        selitys: "Kaupungin suurimpia ostoksia ulkomaalaisilta toimittajilta",
        osoite: "ulkomaiset_ostokset",
        sarakkeet: ["Toimittaja", "Toimiala", "Vuosi", "Summa (€)"]
    },
    {
        nimi: "Kaupungin kukkabudjetti",
        selitys: "Kukkiin liittyvät toimittajat, joille kaupunki on tehnyt eniten ostoja",
        osoite: "kukkabudjetti",
        sarakkeet: ["Toimittaja", "Ostojen määrä"]
    },
    {
        nimi: "Joulukuun suurin kuluttaja",
        selitys: "Toimittajat, joilta kaupunki on ostanut eniten joulukuussa",
        osoite: "joulukuun_suurin_kuluttaja",
        sarakkeet: ["Toimittaja", "Ostojen määrä"]
    }
]

async function hae_kysymys(){
    console.log("hae kysymys funktio")
    const valikko = document.getElementById("kysymysvalikko")
    const kysymys = kysymykset[valikko.value]
    document.getElementById("tulos").hidden = false
    document.getElementById("otsikko").innerHTML = kysymys.nimi
    document.getElementById("selitys").innerHTML = kysymys.selitys
    document.getElementById("viesti").innerHTML = "Haetaan tietoja..."
    document.getElementById("taulukko").innerHTML = ""
    try{
        const vastaus = await fetch('http://127.0.0.1:3000/' + kysymys.osoite)
        const data = await vastaus.json();
        console.log(data)
        document.getElementById("viesti").innerHTML = ""
        teeTaulukko(kysymys.sarakkeet, data)
    }
    catch(error){
        console.log(error.message)
        document.getElementById("viesti").innerHTML = "Palvelimeen ei saatu yhteyttä. Käynnistä back_end.py."
    }
}
function teeTaulukko(sarakkeet, jsonRivit){
    let htmlTaulukko = "<tr>"
    for (let i = 0; i < sarakkeet.length; i++){
        htmlTaulukko = htmlTaulukko + "<th>" + sarakkeet[i] + "</th>"
    }
    htmlTaulukko = htmlTaulukko + "</tr>"
    for (let i = 0; i < jsonRivit.length; i++){
        htmlTaulukko = htmlTaulukko + "<tr>"
        for (let j = 0; j < jsonRivit[i].length; j++){
            let arvo = jsonRivit[i][j]
            if (sarakkeet[j].includes("€")){
                arvo = Number(arvo).toLocaleString("fi-FI") + " €"
                htmlTaulukko = htmlTaulukko + "<td class = 'luku'>" + arvo + "</td>"
            }
            else{
                htmlTaulukko = htmlTaulukko + "<td>" + arvo + "</td>"
            }
        }
        htmlTaulukko = htmlTaulukko + "</tr>"
    }
    document.getElementById("taulukko").innerHTML = htmlTaulukko
}
function taytaVetolaatikko(jsonKysymykset){
    let htmlVetolaatikko = ""
    for (let i = 0; i < jsonKysymykset.length; i++){
        let kysymys = jsonKysymykset[i]
        htmlVetolaatikko = htmlVetolaatikko + "<option value = '" + i + "'>" + kysymys.nimi + "</option>"
    }
    document.getElementById("kysymysvalikko").innerHTML = htmlVetolaatikko
}
taytaVetolaatikko(kysymykset)
const hae_kysymys_button = document.getElementById("nayta")
hae_kysymys_button.addEventListener('click', hae_kysymys)
