
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # السماح بالاتصال من Vercel أو أي موقع خارجي

@app.route("/command", methods=["POST"])
def command():
    data = request.get_json()
    cmd = data.get("command")
    uid = data.get("uid")

    if not uid:
        return jsonify({"result": "❌ الرجاء إدخال UID"}), 400

    if cmd == "like":
        return jsonify({"result": f"✅ تم تنفيذ LIKE على {uid}"})
    elif cmd == "visit":
        return jsonify({"result": f"✅ تم تنفيذ VISIT على {uid}"})
    elif cmd == "spam":
        return jsonify({"result": f"✅ تم تنفيذ SPAM على {uid}"})
    elif cmd == "team3":
        return jsonify({"result": f"✅ تم إنشاء فريق 3 لـ {uid}"})
    elif cmd == "team5":
        return jsonify({"result": f"✅ تم إنشاء فريق 5 لـ {uid}"})
    elif cmd == "team6":
        return jsonify({"result": f"✅ تم إنشاء فريق 6 لـ {uid}"})
    else:
        return jsonify({"result": "❌ أمر غير معروف"}), 400

@app.route("/", methods=["GET"])
def home():
    return "PIKO.BOT API is running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
