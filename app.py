from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Temporary in-memory data (will reset when server restarts)
posts = [
    {
        "id": 1,
        "category": "Love",
        "content": "I think I'm falling for someone I shouldn't.",
        "likes": 15,
        "comments": ["Stay strong!", "Follow your heart."]
    },
    {
        "id": 2,
        "category": "School",
        "content": "University is stressing me lately.",
        "likes": 8,
        "comments": ["Same here!", "Take breaks!"]
    }
]

love_posts = [
    {
        "id": 101,
        "category": "Love",
        "content": "I still think about my first love every day.",
        "likes": 21,
        "comments": ["Same here…", "First love never dies."]
    },
    {
        "id": 102,
        "category": "Love",
        "content": "I'm secretly in love with my best friend but scared to say it.",
        "likes": 34,
        "comments": ["Tell them!", "Shoot your shot!", "Don't wait too long."]
    }
]

work_posts = [
    {
        "id": 201,
        "category": "Work",
        "content": "I feel like quitting my job every Monday morning.",
        "likes": 12,
        "comments": ["Same here 😩", "Hang in there!", "Take a break"]
    },
    {
        "id": 202,
        "category": "Work",
        "content": "My boss takes credit for everything I do.",
        "likes": 30,
        "comments": ["That’s unfair!", "Talk to HR!", "It happens a lot sadly."]
    }
]


@app.route("/")
def homepage():
    return render_template("index.html", posts=posts)

# love page route


@app.route("/love")
def love_page():
    return render_template("love.html", posts=love_posts)


@app.route("/work")
def work_page():
    return render_template("work.html", posts=work_posts)

# ROUTE TO ADD LIKE


@app.route("/like/<int:post_id>", methods=["POST"])
def like_post(post_id):

    # Search in main posts
    for post in posts:
        if post["id"] == post_id:
            post["likes"] += 1
            return jsonify({"likes": post["likes"]})

    # Search in love posts
    for post in love_posts:
        if post["id"] == post_id:
            post["likes"] += 1
            return jsonify({"likes": post["likes"]})

    # Search in work posts
    for post in work_posts:
        if post["id"] == post_id:
            post["likes"] += 1
            return jsonify({"likes": post["likes"]})

    return jsonify({"error": "Post not found"}), 404


# ROUTE TO ADD COMMENT
@app.route("/comment/<int:post_id>", methods=["POST"])
def add_comment(post_id):
    comment = request.form.get("comment", "").strip()
    if comment == "":
        return jsonify({"error": "Empty comments not allowed"}), 400

    # Search in main posts
    for post in posts:
        if post["id"] == post_id:
            post["comments"].append(comment)
            return jsonify({"comments": post["comments"]})

    # Search in love posts
    for post in love_posts:
        if post["id"] == post_id:
            post["comments"].append(comment)
            return jsonify({"comments": post["comments"]})

    # Search in work posts
    for post in work_posts:
        if post["id"] == post_id:
            post["comments"].append(comment)
            return jsonify({"comments": post["comments"]})

    return jsonify({"error": "Post not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
