from flask import Flask, request, jsonify, render_template
from crypto.cipher import caesar_encrypt, caesar_decrypt


# ==============================
# Flaskサーバーの作成
# ==============================
app = Flask(__name__)


# ==============================
# トップページ
# ==============================
@app.route("/")
def index():
    return render_template("index.html")


# ==============================
# 暗号化API
# ==============================
@app.route("/api/encrypt", methods=["POST"])
def encrypt():
    data = request.get_json()
    text = data["text"]
    shift = int(data["shift"])
    result = caesar_encrypt(text, shift)
    return jsonify({"result": result})


# ==============================
# 復号API
# ==============================
@app.route("/api/decrypt", methods=["POST"])
def decrypt():
    data = request.get_json()
    text = data["text"]
    shift = int(data["shift"])
    result = caesar_decrypt(text, shift)
    return jsonify({"result": result})


# ==============================
# サーバーの起動
# ==============================
if __name__ == "__main__":
    app.run(debug=True)