from flask import Flask, render_template

app = Flask(__name__)

# Basic routing: 
# When the user visits http://localhost:5000/, Flask renders the HTML game
@app.route("/")
def home():
    # render_template perfectly automatically looks inside the 'templates' folder
    return render_template("index.html")

if __name__ == "__main__":
    # Run the server locally on port 5000
    # True debugging allows the server to restart if we change python code
    app.run(host="0.0.0.0", port=5000, debug=True)
