from flask import Flask,request,render_template,request
# from uuid import UUID

app = Flask(__name__)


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
            return "Name is required"
        if not email:
            return "email is required"
        if not age:
            return "age is required"
        if not age.isdigit():
            return "age must be a number"
        age = int(age)
        return "Registration successful"
    return render_template("contact.html.j2")


if __name__ == "__main__":
    app.run(debug=True)