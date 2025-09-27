from flask import Flask, request, jsonify
import requests
import csv
from io import StringIO

app = Flask(__name__)

def process_csv_from_url(url: str) -> dict:
    """Descarga un CSV desde la URL y calcula el promedio de la primera columna numérica"""
    response = requests.get(url)
    response.raise_for_status()

    csv_data = response.text
    reader = csv.reader(StringIO(csv_data))
    header = next(reader)  # saltar cabecera

    numbers = []
    for row in reader:
        try:
            numbers.append(float(row[0]))  # primera columna
        except ValueError:
            continue  # si no es número, lo ignora

    if not numbers:
        raise ValueError("No se encontraron valores numéricos")

    avg = sum(numbers) / len(numbers)
    return {"average": avg, "count": len(numbers)}

@app.route("/process_csv", methods=["POST"])
def process_csv():
    data = request.get_json()
    if not data or "url" not in data:
        return jsonify({"error": "Falta la clave 'url' en el body"}), 400

    try:
        result = process_csv_from_url(data["url"])
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
