from flask import Flask, render_template , request
app = Flask(__name__)
@app.route('/')
def home():
    return render_template("login.html")

@app.route("/signup",methods=["GET","POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        with open ("users.txt","a") as file:
            file.write(username+","+password+"\n")
        return "Signup Succesfull"
    
    return render_template("signup.html")

@app.route('/login',methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    file = open("users.txt","r")
    users = file.readlines()
    file.close()

    for user in users:
        stored_user, stored_pass = user.strip().split(",")

        if username == stored_user and password == stored_pass:
            return "Login successfull"
        
    return "Invalid Login credentials"

if __name__ == "__main__":
    app.run(debug=True)