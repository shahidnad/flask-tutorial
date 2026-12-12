from flask import Flask,request,render_template,request,redirect,url_for,flash,session
import os
# from uuid import UUID

app = Flask(__name__)

app.secret_key = "change-this-in-prod"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER,exist_ok=True)

@app.route("/upload",methods=["GET","POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("file")
        if not file:
            return "Please select a file !"
        if file.filename == "":
            return "Please select a file !"
        file.save(
            os.path.join(UPLOAD_FOLDER,file.filename)
        )
        return "File uploaded successfully !"
    return render_template("upload.html")


@app.route("/login")
def login():
    session["username"] = "Mohit"
    return "Login successful!"

@app.route("/dashboard")
def dashboard():
    username = session.get("username")
    if not username:
        return "please login first"
    return f"Welcome, {username}"


@app.route("/logout")
def logout():
    session.pop("username",None)
    return "Logged out!"

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"),404

@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"),500


@app.route("/")
def home():
    return render_template("index.html.j2")

@app.route("/about")
def about():
    return render_template("about.html.j2")


@app.route("/contact",methods=["GET","POST"])
def contact():
    if request.method == 'POST':
        name = request.form.get("name","").strip() #method 1
        email = request.form.get("email","").strip()  #method 2 is recommanded
        age = request.form.get("age","").strip() 
        if not name:
            flash("name is required !","danger")
            return redirect(url_for("contact"))
        if not email:
            flash("email is required !","danger")
            return redirect(url_for("contact"))
        if not age:
            flash("age is required !","danger")
            return redirect(url_for("contact"))
        if not age.isdigit():
            return "age must be a number"
        age = int(age)
        flash("Registration successful !","success")
    return render_template("contact.html.j2")

@app.route("/reg-success")
def success():
    return "redirect successful"

if __name__ == "__main__":
    app.run(debug=False)