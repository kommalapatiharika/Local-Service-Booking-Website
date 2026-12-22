
from flask import Flask, render_template, request

app = Flask(__name__)

# Temporary demonstration data
# We will replace this with MySQL data later.

services_data = [
    {
        "name": "Electrical Services",
        "description": "Repairs and electrical installations",
        "price": 299,
        "icon": "⚡"
    },
    {
        "name": "Plumbing Services",
        "description": "Pipe and water system repairs",
        "price": 199,
        "icon": "🔧"
    },
    {
        "name": "Home Cleaning",
        "description": "Professional home cleaning",
        "price": 499,
        "icon": "🧹"
    },
    {
        "name": "Painting Services",
        "description": "Interior and exterior painting",
        "price": 999,
        "icon": "🎨"
    },
    {
        "name": "Tutoring Services",
        "description": "Personal educational tutoring",
        "price": 299,
        "icon": "📚"
    }
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/services")
def services():

    search = request.args.get("search", "").strip()

    if search:
        filtered_services = [
            service for service in services_data
            if search.lower() in service["name"].lower()
            or search.lower() in service["description"].lower()
        ]
    else:
        filtered_services = services_data

    return render_template(
        "services.html",
        services=filtered_services,
        search=search
    )


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/provider/1")
def provider_details():
    return render_template("provider_details.html")


@app.route("/booking/1")
def booking():
    return render_template("booking.html")


if __name__ == "__main__":
    app.run(debug=True)
