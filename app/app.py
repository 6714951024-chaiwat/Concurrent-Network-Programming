from flask import Flask, render_template, request
import threading

app = Flask(__name__)
log_lock = threading.Lock()  # ใช้ Lock ป้องกันการเขียน log พร้อมกัน

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/button_click", methods=["POST"])
def button_click():
    button = request.form.get("button")
    with log_lock:  # เขียน log แบบ thread-safe
        with open("app/log.txt", "a") as log_file:
            log_file.write(f"Button {button} clicked\n")
    return "Logged", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # เปิดให้เซิร์ฟเวอร์สามารถเข้าถึงจากภายนอกได้
