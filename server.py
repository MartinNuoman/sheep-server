from flask import Flask
from flask import request
from flask import jsonify

app = Flask(__name__)

# 临时存储羊的位置
# 后面可以换数据库

sheep_locations = {}


@app.route("/")
def home():

    return "Hello GIK Server"


# ==========================
# 上传位置
# ==========================

@app.route("/location", methods=["POST"])
def receive_location():

    data = request.json

    sheep_id = data.get("sheep_id")
    lat = data.get("lat")
    lon = data.get("lon")

    sheep_locations[sheep_id] = {
        "sheep_id": sheep_id,
        "lat": lat,
        "lon": lon
    }

    print("\n===== LOCATION RECEIVED =====")
    print(sheep_locations[sheep_id])

    return jsonify({
        "status": "ok"
    })


# ==========================
# 获取所有羊的位置
# ==========================

@app.route("/locations", methods=["GET"])
def get_locations():

    return jsonify(
        list(sheep_locations.values())
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=8000,
        debug=True
    )