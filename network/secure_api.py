from flask import Flask, jsonify
import ssl

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to Zero Trust Secure API!"})

@app.route('/secure-data')
def secure_data():
    return jsonify({"message": "This is a secure API response over HTTPS 🔒"})

if __name__ == '__main__':
    # Path to the SSL certificate and key you created earlier
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile='certs/server.crt', keyfile='certs/server.key')

    print("🚀 Secure API running at https://localhost:5000")
    app.run(host='0.0.0.0', port=5000, ssl_context=context)
