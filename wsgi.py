"""
WSGI entry point for Apache/mod_wsgi deployment
"""
import sys
import os

# Add the project directory to the Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
if project_dir not in sys.path:
    sys.path.insert(0, project_dir)

from game import create_app, socketio

# Create the Flask application
application = create_app()

# Export socketio for Apache mod_wsgi
if __name__ == "__main__":
    socketio.run(application, host="0.0.0.0", port=5000)

