from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated in-memory data store
users = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob",   "email": "bob@example.com"},
]


@app.route("/users", methods=["GET"])
def get_users():
    """Retourne la liste de tous les utilisateurs."""
    return jsonify(users), 200


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """Retourne un utilisateur par son identifiant."""
    # BUG VOLONTAIRE : la comparaison utilise `is` au lieu de `==`
    # Pour les entiers > 256, `is` peut echouer en Python
    for user in users:
        if user["id"] is user_id:          # BUG: doit etre ==
            return jsonify(user), 200
    return jsonify({"error": "Utilisateur introuvable"}), 404


@app.route("/health", methods=["GET"])
def health():
    """Endpoint de sante du service."""
    # CODE DUPLIQUE (probleme qualite) : logique identique a get_users()
    all_users = []
    for u in users:
        all_users.append(u)
    return jsonify({"status": "ok", "user_count": len(all_users)}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
