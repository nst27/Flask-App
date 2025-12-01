from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    aws_info = {
        "service": "Amazon Web Services",
        "description": "AWS provides reliable, scalable, and inexpensive cloud computing services.",
        "popular_services": ["EC2", "S3", "Lambda", "RDS", "CloudFront"]
    }
    return render_template("index.html", aws=aws_info)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

