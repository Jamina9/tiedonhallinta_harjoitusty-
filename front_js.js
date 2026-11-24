async function nayta_kysymys() {
    const numero = document.getElementById("kysymykset").value
    const tulos = document.getElementById("tulos")
    const viesti = document.getElementById("viesti")
    const taulukko = document.getElementById("taulukko")
    tulos.hidden = false
    viesti.innerHTML = "Haetaan tietoja..."
    taulukko.innerHTML = ""
    try {
        const vastaus = await fetch("http://127.0.0.1:3000/kysymys/" + numero)
        const data = await vastaus.json()
        if (!vastaus.ok) {
            viesti.innerHTML = data.virhe
            return
        }
        document.getElementById("otsikko").innerHTML = data.otsikko
        document.getElementById("selitys").innerHTML = data.selitys
        if (data.rivit.length == 0) {
            viesti.innerHTML = "Kysymykseen ei löytynyt tuloksia."
            return
        }
        viesti.innerHTML = ""
        teeTaulukko(data.sarakkeet, data.rivit)
    }
    catch (error) {
        viesti.innerHTML = "Palvelimeen ei saatu yhteyttä. Käynnistä back_end.py."
    }
}

function teeTaulukko(sarakkeet, rivit) {
    let html = "<tr>"
    for (let i = 0; i < sarakkeet.length; i++) {
        html = html + "<th>" + sarakkeet[i] + "</th>"
    }
    html = html + "</tr>"
    for (let i = 0; i < rivit.length; i++) {
        html = html + "<tr>"
        for (let j = 0; j < rivit[i].length; j++) {
            let arvo = rivit[i][j]
            if (sarakkeet[j].includes("€")) {
                arvo = Number(arvo).toLocaleString("fi-FI") + " €"
                html = html + "<td class='luku'>" + arvo + "</td>"
            }
            else {
                html = html + "<td>" + arvo + "</td>"
            }
        }
        html = html + "</tr>"
    }
    document.getElementById("taulukko").innerHTML = html
}

document.getElementById("nayta").addEventListener("click", nayta_kysymys)