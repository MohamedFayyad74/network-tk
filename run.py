"""
Development server entry point
For production deployment, use wsgi.py with Apache/mod_wsgi
"""
import ssl
import os
from game import create_app, socketio
from exception import SSLCertificateError 

app = create_app()

# SSL is optional for development
# For Apache deployment, SSL should be handled by Apache
ssl_context = None
if os.path.exists("cert.pem") and os.path.exists("key.pem"):
    try:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain("cert.pem", "key.pem")
        ssl_context = context
        print("SSL enabled: Using cert.pem and key.pem")
    except (FileNotFoundError, ssl.SSLError) as e:
        print(f"Warning: SSL certificate error: {e}. Running without SSL.")
else:
    print("SSL certificates not found. Running without SSL (development mode).")

# Run development server
if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, ssl_context=ssl_context)