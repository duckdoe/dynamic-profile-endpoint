import requests, datetime
from flask import Flask, jsonify

app = Flask(__name__)
ctime_iso_8601 = datetime.datetime.now(datetime.timezone.utc).isoformat()
cat_api = "https://catfact.ninja/fact"


def get_fact():
    return requests.get(cat_api).json()["fact"]


@app.get("/me")
def me():
    try:
        fact = get_fact()
    except requests.exceptions.ConnectionError:
        return jsonify({"status": "Connection Error"}), 400
    except requests.exceptions.Timeout:
        return jsonify({"status": "Request timed out!"}), 504
    except requests.exceptions.RequestException:
        return jsonify({"status": "Request Failed!"}), 400
    else:
        return (
            jsonify(
                {
                    "status": "success",
                    "user": {
                        "email": "fortunefoluso@gmail.com",
                        "name": "Fortune Foluso",
                        "stack": "Python/Flask",
                    },
                    "timestamp": ctime_iso_8601,
                    "fact": fact,
                }
            ),
            200,
        )


if __name__ == "__main__":
    app.run(debug=True)
