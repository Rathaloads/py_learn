from flask import Flask, render_template
from markupsafe import escape
app = Flask(__name__)

@app.route("/hello_world")
def hello_world():
    return """<p>Hello World!</p>"""

@app.route("/hello/<name>")
def index(name):
    return f"<h1>Hello {escape(name)}</h1>"


@app.route("/get_post_id/<int:post_id>")
def get_post_id(post_id):
    """
    转换器类型:
    string （字符串）（默认）接受任何不带斜杠的文本
    int （正整数）接受正整数
    float （浮点数）接受正浮点数
    path （路径）与 string 类似，但也接受斜杠
    uuid （唯一标识符）接受 UUID 字符串
    """
    return f"<h1>Post Id= {escape(post_id)}</h1>"

@app.route("/personal")
@app.route("/personal/<name>")
def personal(name=None):
    return render_template("personal.html", personal_name=name)

app.run()