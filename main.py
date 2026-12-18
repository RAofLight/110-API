from flask import Flask, jsonify, request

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

# PATH PARAMETERS
# Example 1
# GET http://127.0.0.1:5000/greet/<Ryan-Anthony>
@app.get("/greet/<string:student_name>")
def say_hola_to_student(student_name):
    return jsonify(f"Hola {student_name}") # Returning a string

# Example 2
#GET http://127.0.0.1:5000/cohorts/<72>
@app.get('/cohorts/<int:cohort_number>')
def get_cohort_number(cohort_number):
    return jsonify({"cohort_num": cohort_number}) # Returning a dictionary

# Example 3
# ----- PRODUCTS -----
products = [
    {
        "_id": 1,
        "name": "Nintendo Switch",
        "price": 499.99
    },
    {
        "_id": 2,
        "name": "Smart Refrigerator",
        "price": 999.99
    },
    {
        "_id": 3,
        "name": "Bluetooth Speaker",
        "price": 79.99
    }
]

# GET http://127.0.0.1:5000/api/products -> return all the products
@app.get('/api/products')
def get_products():
    return jsonify({"List of Products": products})

# Example 4
# GET http://127.0.0.1:5000/api/products/<2>
@app.get('/api/products/<int:product_id>')
def get_product_by_id(product_id):
    #logic here
    for product in products:
        print(product["_id"])
        if product["_id"] == product_id:
            return jsonify({
                "data": product
            })

    return jsonify("Product Not Found"), 404 # NOT FOUND

# Example 5
# POST http://127.0.0.1:5000/api/products -> Create a new product
@app.post('/api/products')
def create_product():
    new_product = request.get_json()
    print(new_product)

    new_product["_id"] = products[-1]["_id"]+1 # Creating _id key and its value
    products.append(new_product) # pushing new product to the products list(variable)

    return jsonify({
        "Message": "Product created Successfully"
    }), 201 # CREATED

# PUT http://127.0.0.1:5000/api/products/<2>
@app.put('/api/products/<int:product_id>')
def update_product_by_id(product_id):
    # logic here
    updated_product = request.get_json()
    for product in products:
        if product["_id"] == product_id:
            # update the product
            product["name"] = updated_product["name"]
            product["price"] = updated_product["price"]
            return jsonify({
                "Message": "Product Updated Successfully"
            }), 200

    return jsonify({"Message": "Product Not Found"}), 404

# DELETE http://127.0.0.1:5000/api/products/<2>
@app.delete('/api/products/<int:product_id>')
def delete_product_by_id(product_id):
    # logic here
    for product in products:
        if product["_id"] == product_id:
            products.remove(product)
            return jsonify({
                "Message": "Product removed Successfully"
            }), 204
        
    return jsonify({"Product Not Found"}), 404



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

# POST /api/coupons
@app.post('/api/coupons')
def create_new_coupon():
    new_coupon = request.get_json()
    print(new_coupon)

    new_coupon["_id"] = coupons[-1]["_id"]+1
    coupons.append(new_coupon)

    return jsonify({
        "Message": "Coupon created successfully"
    }), 201

# GET /api/coupons/<3>
@app.get('/api/coupons/<int:coupon_id>')
def get_coupon_by_id(coupon_id):
    for coupon in coupons:
        print(coupon["_id"])
        if coupon["_id"] == coupon_id:
            return jsonify({
                "data": coupon
            })

    return jsonify("Product Not Found"), 404

# PUT /api/coupons/<1>
@app.put('/api/coupons/<int:coupon_id>')
def update_coupon_by_id(coupon_id):
    updated_coupon = request.get_json()
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            coupon["code"] = updated_coupon["code"]
            coupon["discount"] = updated_coupon["discount"]
            return jsonify({
                "Message": "Coupon Successfully Updated"
            })

    return jsonify("Not Found"), 404


# DELETE /api/coupons/<2>
@app.delete('/api/coupons/<int:coupon_id>')
def delete_coupon_by_id(coupon_id):
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            coupons.remove(coupon)
            return jsonify({
                "Message": "Coupon Removed Successfully"
            }), 204


app.run(debug=True) # Hot reload