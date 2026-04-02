# Import your dependencies
from flask import Flask, jsonify

# Define the create_app function
def create_app(test_config=None):
    # Create and configure the app
    app = Flask(__name__)

    # Define a route for the root URL ('/')
    @app.route('/')
    def hello_world():
        # Return a JSON response
        return jsonify({'message':'Hello, World!'})

    # Define a route for the smiley URL ('/smiley')
    @app.route('/smiley')
    def smiley():
        # Return a simple text smiley
        return ':)'

    # Return the app instance
    return app