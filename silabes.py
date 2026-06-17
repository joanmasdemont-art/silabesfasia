from flask import Flask, render_template_string, jsonify
import random

app = Flask(__name__)

sillabes = [
    "a", "e", "i", "o", "u",
    "pa", "pe", "pi", "po", "pu",
    "pla", "ple", "pli", "plo", "plu",
    "pra", "pre", "pri", "pro", "pru",
    "ba", "be", "bi", "bo", "bu",
    "bla", "ble", "bli", "blo", "blu",
    "bra", "bre", "bri", "bro", "bru",
    "ta", "te", "ti", "to", "tu",
    "tra", "tre", "tri", "tro", "tru",
    "da", "de", "di", "do", "du",
    "dra", "dre", "dri", "dro", "dru",
    "ca", "que", "qui", "co", "cu",
    "cla", "cle", "cli", "clo", "clu",
    "cra", "cre", "cri", "cro", "cru",
    "ga", "gue", "gui", "go", "gu",
    "gla", "gle", "gli", "glo", "glu",
    "gra", "gre", "gri", "gro", "gru",
    "fa", "fe", "fi", "fo", "fu",
    "ma", "me", "mi", "mo", "mu",
    "na", "ne", "ni", "no", "nu",
    "la", "le", "li", "lo", "lu",
    "lla", "lle", "lli", "llo", "llu",
    "ra", "re", "ri", "ro", "ru",
    "sa", "se", "si", "so", "su",
    "xa", "xe", "xi", "xo", "xu",
    "ja", "je", "ji", "jo", "ju",
    "nya", "nye", "nyi", "nyo", "nyu",
    "txa", "txe", "txi", "txo", "txu",
    "ai", "au", "ei", "eu", "iu",
    "oi", "ou", "ua", "ue", "ui",
    "can", "cas", "car", "cal",
    "mar", "mes", "mel", "mil",
    "sol", "sur", "ser", "sis",
    "tor", "ter", "tal", "tic",
    "bar", "ben", "bon", "bus",
    "fer", "fin", "foc", "fum",
    "gat", "gel", "gir", "gos",
    "llop", "llum", "nyam"
]

ultima = ""

def nova_sillaba():
    global ultima
    nova = random.choice(sillabes)

    while nova == ultima:
        nova = random.choice(sillabes)

    ultima = nova
    return nova


html = """
<!DOCTYPE html>
<html lang="ca">
<head>
    <meta charset="UTF-8">
    <title>Síl·labes catalanes</title>

    <style>
        body {
            margin: 0;
            height: 100vh;
            background: white;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            font-family: Arial, sans-serif;
        }

        #sillaba {
            font-size: 120px;
            font-weight: bold;
            margin-bottom: 60px;
        }

        button {
            font-size: 28px;
            font-weight: bold;
            background: #4CAF50;
            color: white;
            border: none;
            padding: 15px 30px;
            border-radius: 10px;
            cursor: pointer;
        }

        button:hover {
            background: #3e8e41;
        }
    </style>
</head>

<body>

    <div id="sillaba">PREM EL BOTÓ</div>

    <button onclick="demanaSillaba()">NOVA SÍL·LABA</button>

    <script>
        async function demanaSillaba() {
            const resposta = await fetch("/nova");
            const dades = await resposta.json();
            document.getElementById("sillaba").innerText = dades.sillaba;
        }

        document.addEventListener("keydown", function(event) {
            if (event.code === "Space") {
                demanaSillaba();
            }
        });
    </script>

</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(html)


@app.route("/nova")
def nova():
    return jsonify({"sillaba": nova_sillaba()})


if __name__ == "__main__":
    app.run()
