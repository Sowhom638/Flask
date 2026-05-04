from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return {"message": "Welcome Ankita!"}

@app.route('/about')
def about_user():
    information = request.args.get("information")
    email = request.args.get("email")
    return {"information": information, "email": email}


# Write an API route to greet a person
# and take the name as an input
@app.route('/greet')
def greet():
    name = request.args.get("name")
    return {"Greetings": f"Hello {name}!"}

@app.route('/contact')
def contact_me():
    name = input("What is your name?") # We don't use input because we have to give input from our terminal, user can't give input here; That's why we use request.args.get() to get the input from the user through the URL
    age = input("What is your age?")
    return f"Hey! your name is {name} and your age is {age}"

# Write a API route '/check-score' [POST]
# variable name, score
# If score is greater than 80, return "Congratulations {name}! You have passed the exam."
# If score is less than or equal to 80, return "Sorry {name}, you have failed the exam. Better luck next time."
@app.route('/check-score', methods=['POST'])
def check_score():
    data = request.get_json()
    name = data.get('name')
    score = data.get('score')

    if score > 80:
        return {"message": f"Congratulations {name}! You have scored {score} and you have passed the exam."}
    else:
        return {"message": f"Sorry {name}, you have failed the exam. Better luck next time."}

if __name__ == '__main__':
    app.run(debug=True) 