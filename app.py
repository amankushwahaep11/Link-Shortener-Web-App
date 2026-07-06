from flask import Flask, render_template, request, redirect, jsonify
import random
import string
import json

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html", error=None)


@app.route("/shorten", methods=["POST"])
def shorten():

    long_url = request.form["url"].strip()

    # Validation
    if long_url == "":
        return render_template(
            "index.html",
            error="❌ URL cannot be empty!"
        )

    if not (
        long_url.startswith("http://")
        or long_url.startswith("https://")
    ):
        return render_template(
            "index.html",
            error="❌ URL must start with http:// or https://"
        )

    # Read existing links
    with open("links.json", "r") as file:
        links = json.load(file)

    # Generate unique 6-character code
    while True:
        code = "".join(
            random.choices(
                string.ascii_letters + string.digits,
                k=6
            )
        )

        if code not in links:
            break

    # Save new link
    links[code] = {
        "url": long_url,
        "clicks": 0
    }

    # Write back to JSON
    with open("links.json", "w") as file:
        json.dump(links, file, indent=4)

    short_url = request.host_url + "s/" + code

    return f"""
    <h2>✅ Link Shortened Successfully!</h2>

    <p><strong>Original URL:</strong></p>

    <p>{long_url}</p>

    <br>

    <p><strong>Short URL:</strong></p>

    <a href="{short_url}">
        {short_url}
    </a>

    <br><br>

    <a href="/">Shorten Another URL</a>
    """


@app.route("/s/<code>")
def redirect_link(code):

    # Read all stored links
    with open("links.json", "r") as file:
        links = json.load(file)

    # Check if the code exists
    if code not in links:
        return """
        <h2>404 - Link Not Found</h2>
        <p>The short URL does not exist.</p>
        <a href="/">Go Back</a>
        """, 404

    # Increase click count
    links[code]["clicks"] += 1

    # Save updated click count
    with open("links.json", "w") as file:
        json.dump(links, file, indent=4)

    # Redirect to original URL
    return redirect(links[code]["url"])

@app.route("/dashboard")
def dashboard():

    with open("links.json", "r") as file:
        links = json.load(file)

    return render_template(
        "dashboard.html",
        links=links
    )

@app.route("/api/links")
def api_links():

    with open("links.json", "r") as file:
        links = json.load(file)

    return jsonify(links)

if __name__ == "__main__":
    app.run(debug=True)