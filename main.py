from flask import Flask, jsonify # importing Flask 

app = Flask(__name__) # Instance of Flask 

# Endpoint
# GET http://127.0.0.1:5000/hola
# Decorator (step 1) HTTP Method (step 2)
@app.get('/hola') # Path (step 3)
def function_to_say_hola(): # Function (step 4)
    return jsonify("Hola cohort 72") # Flask method (step 5)


# GET http://127.0.0.1:5000/hey-boo
@app.get('/hey-boo')
def boo():
    return jsonify("Hey Booboo")

students_cohort_72 = ["Ryan-Anthony", "Aaron", "Shanee", "Kydani", "Jorden", "John", "Thai"]

# GET http://127.0.0.1:5000/students-72
@app.get('/students-72')
def get_student_names():
    return jsonify(students_cohort_72) # Returning a variable

# ----- COUPONS ----- #
coupons = [
  {"_id": 1, "code": "WELCOME10", "discount": 10},
  {"_id": 2, "code": "SPOOKY25", "discount": 25},
  {"_id": 3, "code": "VIP50", "discount": 50}
]

# GET /api/coupons
@app.get('/api/coupons')
def get_coupons():
    return jsonify(coupons)

# GET /api/coupons/count
@app.get('/api/coupons/count')
def get_coupons_count():
    return jsonify(f"Coupon Count: {len(coupons)}")

app.run(debug=True) # Hot reload