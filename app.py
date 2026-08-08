from flask import Flask,render_template

app = Flask(__name__)

todos = [
   { "Srno":1,"title":"sample task","desc":"This s a simple task for todo list","date_created":
    "08-08-2026","status":"Pending"}
]

@app.route("/")
def home():
   return render_template("index.html",allTodos = todos)

if __name__ == "__main__":
   app.run(debug=True, port=8000)