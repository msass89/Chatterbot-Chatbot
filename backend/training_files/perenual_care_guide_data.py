import requests
import json

# definiert url für daten
url = "https://perenual.com/api/species-care-guide-list"

# definiert API als parameter
params = {
    "key": "sk-ROUM6b166cc80ec9720974"
}

# startet einen HTTP-request und speichert das HTTP-response
response = requests.get(url, params=params)

if response.status_code == 200:
    # liest JSON aus dem HTTP response aus und speichert sie als Dictionary in eine Variable
    data = response.json()

    # Beispielsdatenauszug:
    # {
    #     "data": [
    #         {
    #             "id": 4,
    #             "species_id": 1,
    #             "common_name": "European Silver Fir",
    #             "scientific_name": [
    #                 "Abies alba bra2",
    #                 "Abies alba zas"
    #             ],
    #             "section": [
    #                 {
    #                     "id": 1,
    #                     "type": "sunlight",
    #                     "description": "Sunlight is the most important environmental factor controlling the growth and health of European silver fir (Abies alba). This species naturally grows in open, sunny habitats and is adapted to full sunlight or partial shade. Without adequate sunlight, the needles of a silver fir will fail to produce adequate amounts of chlorophyll, a key determinant of essential photosynthesis.\n\nWhen exposed to sunlight, the foliage of a European silver fir is usually thick, dense and lush. The needles are usually a deep green color, although in some areas the needles may take on a bluish hue. Sun-exposed needles are typically more abundant and tightly packed than those in more shaded areas. Furthermore, needles of silver fir trees normally grow more rapidly when exposed to direct sunlight.\n\nThe bark of a European silver fir exposed to direct sunlight typically has a more rugged and weathered appearance. Sun-exposed bark may contain lichens and moss, which act as a natural form of sun protection. In areas where the silver fir is shaded, the bark is typically smoother and lighter in color.\n\nSunlight is essential for the optimal growth and health of a European silver fir. Although this species can survive in both full sun and partial shade, it typically performs best when exposed to adequate sunlight."
    #                 },
    #                 {
    #                     "id": 3,
    #                     "type": "watering",
    #                     "description": "Watering European silver fir trees is essential for them to stay healthy. It is important to provide them with regular watering, especially during their first growing season, as they need to establish a good root system. A weekly deep watering is all they need, but they should be more frequently watered during periods of drought and heat. The soil should always be kept moist but never soggy.\n\nIf they are planted in a container, they should be watered more frequently as they can dry out quickly in containers. The soil should be kept moist but never overly wet. Overwatering can lead to root rot, so be sure not to overwater. When watering a container grown European Silver Fir, wait for the top 1-2 inches of soil to dry out before watering again.\n\nMulching around a European silver fir is a great way to help with water retention and help the soil stay moist. An organic mulch, such as wood chips or shredded bark, can help to keep the soil from drying out and also help reduce the amount of time spent watering. It also helps suppress weeds and keeps the roots protected from extreme temperatures.\n\nOverall, regular and consistent watering is important for young European silver fir trees to help them grow and thrive."
    #                 }
    #             ]
    #         }
    #     ],
    #     "to": 2,
    #     "per_page": 30,
    #     "current_page": 1,
    #     "from": 1,
    #     "last_page": 1,
    #     "total": 2
    # },

    training_data = list()

    # geht sämtliche Listeneinträge für data["data"] durch und speichert relevante Daten in Variablen
    for entry in data["data"]:
        common_name = entry["common_name"]
        scientific_name = entry["scientific_name"]
        pruning = entry["section"][0]["description"]
        sunlight = entry["section"][1]["description"]
        watering = entry["section"][2]["description"]

        # erzeugt verschiedene mögliche Frage-Antwort-Paare aus den extrahierten Daten und fügt sie an eine Liste an
        training_data.append([f"What ist the scientific name for {common_name}?", f"The scientific name for {common_name} is {scientific_name[0]}"])
        training_data.append([f"What is your favourite plant", f"My favourite plant is {common_name}"])
        training_data.append([f"Can you tell me something about {common_name}", f"{pruning}"])
        training_data.append([f"Can you tell me something about {common_name}", f"{sunlight}"])
        training_data.append([f"Can you tell me something about {common_name}", f"{watering}"])
        training_data.append([f"Can you tell me something about {common_name}", f"The scientific name for {common_name} is {scientific_name[0]}"])
        training_data.append([f"Can you tell me something about {scientific_name[0]}", f"{pruning}"])
        training_data.append([f"Can you tell me something about {scientific_name[0]}", f"{sunlight}"])
        training_data.append([f"Can you tell me something about {scientific_name[0]}", f"{watering}"])
        training_data.append([f"Can you tell me something about {scientific_name[0]}", f"The scientific name for {common_name} is {scientific_name[0]}"])
        training_data.append([f"How to prune {common_name}?", f"{pruning}"])
        training_data.append([f"How to prune {scientific_name[0]}?", f"{pruning}"])
        training_data.append([f"How to water {common_name}?", f"{watering}"])
        training_data.append([f"How to water {scientific_name[0]}?", f"{watering}"])
        training_data.append([f"How much sunligt does {common_name} need?", f"{sunlight}"])
        training_data.append([f"How much sunligt does {scientific_name[0]} need?", f"{sunlight}"])


    # schreibt die Liste in eine JSON-Datei
    with open("backend/training_files/perenual_care_guide_data.json", "w", encoding="utf-8") as file:
        json.dump(
            training_data,
            file,
            indent=4
        )

else:
    print("Fehler beim Laden der Daten.")
