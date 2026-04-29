# jsonify is to handle the json format
# request is to make the http request
from flask import Flask, jsonify, request
# sqlalchemy is our ORM
from flask_sqlalchemy import SQLAlchemy

# to create an app object

app = Flask(__name__)

# create database
# we set up the configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///travel.db"

# we create the db object, we'll give it our flask application
db = SQLAlchemy(app)

# a model holds a row of the database
# the class below will inherit a model, which is a db.Model
class Destination(db.Model):
    # we need columns for each model
    id = db.Column(db.Integer, primary_key = True)
    destination = db.Column(db.String(50), nullable = False)
    country = db.Column(db.String(50), nullable = False)
    rating = db.Column(db.Float, nullable = False)

    # we're creating a method to convert the data into a dict format
    def to_dict(self):
        return {
            "id" : self.id,
            "destination" : self.destination, 
            "country" : self.country,
            "rating" : self.rating
        }

# we need a context manager to set the file up
with app.app_context():
    db.create_all()


# create routes
# we're unsing the app decorator
# / is home
@app.route("/")
def home():
    return jsonify({"message" : "Welcome to the travel API"})

@app.route("/destinations", methods = ["GET"])
def get_destinations():
    # we'll give all the destinations
    destinations = Destination.query.all()
    return jsonify([destination.to_dict() for destination in destinations])

@app.route("/destinations/<int:destination_id>", methods = ["GET"])
def get_destination(destination_id):
    destination = Destination.query.get(destination_id)
    if destination:
        return jsonify(destination.to_dict())
    else:
        return jsonify({"error" : "Destination not found"}), 404
    

# we'll now send info to the api
@app.route("/destinations", methods = ["POST"])
def add_destination():
    # we need to parse the incoming json body to extract the data
    data = request.get_json()

    new_destination = Destination(destination = data["destination"],
                                  country = data["country"], 
                                  rating = data["rating"])

    # we need to insert this new record / object into the database
    # we want to tap into the current session that we're on
    db.session.add(new_destination)
    db.session.commit()

    return jsonify(new_destination.to_dict()), 201

# PUT, we'll update a record
@app.route("/destinations/<int:destination_id>", methods = ["PUT"])
def update_destination(destination_id):
    data = request.get_json()

    destination = Destination.query.get(destination_id)

    if destination:
        # we get the destination and access the property
        destination.destination = data.get("destination", destination.destination)
        destination.country = data.get("country", destination.country)
        destination.rating = data.get("rating", destination.rating)

        # we commit the current changes
        db.session.commit()

        return jsonify(destination.to_dict())
    
    else:
        return jsonify({"error" : "Destination not found"}), 404

# DELETE
@app.route("/destinations/<int:destination_id>", methods = ["DELETE"])
def delete_destination(destination_id):
    destination = Destination.query.get(destination_id)
    if destination:
        db.session.delete(destination)
        db.session.commit()

        return jsonify({"message" : "destination was deleted"})
    else: 
        return jsonify({"error" : "destination was not found!"}), 404




# so that things run smoothly. To keep it running debug=True
if __name__ == "__main__":
    app.run(debug=True)