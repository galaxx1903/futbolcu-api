from pathlib import Path

from flask import Flask, current_app, g, jsonify, request
from werkzeug.exceptions import HTTPException

from db import connect_db, initialize_db


def get_db():
    """Geçerli istek için tek bir SQLite bağlantısı döndürür."""
    # Bağlantı istek boyunca paylaşılır ve istek sonunda kapatılır.
    if "database" not in g:
        g.database = connect_db(current_app.config["DATABASE"])
    return g.database


def close_db(_error=None):
    """İstek sonunda açık veritabanı bağlantısını kapatır."""
    database = g.pop("database", None)
    if database is not None:
        database.close()


def player_to_dict(player):
    """SQLite satırını JSON yanıtında kullanılacak sözlüğe dönüştürür."""
    return dict(player)


def validate_player_data(data):
    """Oyuncu alanlarını doğrular; geçersizse açıklama döndürür."""
    if not isinstance(data, dict):
        return None, "JSON gövdesi bir nesne olmalıdır."

    name = data.get("ad")
    team = data.get("takim")
    jersey_number = data.get("forma_no")

    if not isinstance(name, str) or not name.strip():
        return None, "'ad' alanı boş olmayan bir metin olmalıdır."
    if len(name) > 200:
        return None, "'ad' alanı en fazla 200 karakter olabilir."
    if not isinstance(team, str) or not team.strip():
        return None, "'takim' alanı boş olmayan bir metin olmalıdır."
    if "forma_no" in data:
        if (
            not isinstance(jersey_number, int)
            or isinstance(jersey_number, bool)
            or not 1 <= jersey_number <= 99
        ):
            return None, "'forma_no' alanı 1 ile 99 arasında bir tamsayı olmalıdır."
    else:
        jersey_number = None

    return {
        "ad": name.strip(),
        "takim": team.strip(),
        "forma_no": jersey_number,
    }, None


def create_app(db_path=None):
    """Testlerde farklı veritabanı yolu verilebilen Flask uygulamasını kurar."""
    app = Flask(__name__)

    if db_path is None:
        Path(app.instance_path).mkdir(parents=True, exist_ok=True)
        db_path = Path(app.instance_path) / "futbolcular.db"

    app.config["DATABASE"] = str(db_path)
    # Her uygulama oluşturulduğunda seçilen veritabanı şeması hazırlanır.
    initialize_db(app.config["DATABASE"])
    app.teardown_appcontext(close_db)

    @app.errorhandler(404)
    def handle_not_found(error):
        return jsonify({"hata": error.description}), 404

    @app.errorhandler(405)
    def handle_method_not_allowed(error):
        return jsonify({"hata": error.description}), 405

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        return jsonify({"hata": error.description}), error.code

    @app.errorhandler(500)
    def handle_internal_error(_error):
        return jsonify({"hata": "Sunucu hatası oluştu."}), 500

    @app.errorhandler(Exception)
    def handle_unexpected_error(_error):
        return jsonify({"hata": "Sunucu hatası oluştu."}), 500

    @app.get("/")
    def index():
        return jsonify({
            "api": "Futbolcu API",
            "endpointler": [
                "GET /api/futbolcular",
                "GET /api/futbolcular/<id>",
                "POST /api/futbolcular",
                "PUT /api/futbolcular/<id>",
                "DELETE /api/futbolcular/<id>",
            ],
        }), 200

    @app.get("/api/futbolcular")
    def list_players():
        database = get_db()
        search_term = request.args.get("q", "").strip()

        if search_term:
            players = database.execute(
                "SELECT * FROM futbolcu WHERE ad LIKE ? COLLATE NOCASE ORDER BY id",
                (f"%{search_term}%",),
            ).fetchall()
        else:
            players = database.execute(
                "SELECT * FROM futbolcu ORDER BY id"
            ).fetchall()

        return jsonify([player_to_dict(player) for player in players]), 200

    @app.get("/api/futbolcular/<int:player_id>")
    def get_player(player_id):
        player = get_db().execute(
            "SELECT * FROM futbolcu WHERE id = ?", (player_id,)
        ).fetchone()
        if player is None:
            return jsonify({"hata": "Futbolcu bulunamadı."}), 404
        return jsonify(player_to_dict(player)), 200

    @app.post("/api/futbolcular")
    def create_player():
        player_data, error = validate_player_data(request.get_json(silent=True))
        if error:
            return jsonify({"hata": error}), 400

        database = get_db()
        cursor = database.execute(
            "INSERT INTO futbolcu (ad, takim, forma_no) VALUES (?, ?, ?)",
            (player_data["ad"], player_data["takim"], player_data["forma_no"]),
        )
        database.commit()
        player = database.execute(
            "SELECT * FROM futbolcu WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
        return jsonify(player_to_dict(player)), 201

    @app.put("/api/futbolcular/<int:player_id>")
    def update_player(player_id):
        database = get_db()
        existing_player = database.execute(
            "SELECT id FROM futbolcu WHERE id = ?", (player_id,)
        ).fetchone()
        if existing_player is None:
            return jsonify({"hata": "Futbolcu bulunamadı."}), 404

        player_data, error = validate_player_data(request.get_json(silent=True))
        if error:
            return jsonify({"hata": error}), 400

        database.execute(
            "UPDATE futbolcu SET ad = ?, takim = ?, forma_no = ? WHERE id = ?",
            (
                player_data["ad"],
                player_data["takim"],
                player_data["forma_no"],
                player_id,
            ),
        )
        database.commit()
        player = database.execute(
            "SELECT * FROM futbolcu WHERE id = ?", (player_id,)
        ).fetchone()
        return jsonify(player_to_dict(player)), 200

    @app.delete("/api/futbolcular/<int:player_id>")
    def delete_player(player_id):
        database = get_db()
        cursor = database.execute(
            "DELETE FROM futbolcu WHERE id = ?", (player_id,)
        )
        database.commit()
        if cursor.rowcount == 0:
            return jsonify({"hata": "Futbolcu bulunamadı."}), 404
        return "", 204

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
