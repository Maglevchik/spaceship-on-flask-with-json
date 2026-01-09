from flask import Flask, jsonify, request, abort

from models import Spaceship, Mission, CrewMember

app = Flask(__name__)

# --- Имитация Базы Данных ---
spaceships_db = []
missions_db = []


# --- Вспомогательные функции ---
def get_spaceship_by_id(ship_id):
    for ship in spaceships_db:
        if ship.spaceship_id == ship_id:
            return ship
    return None


def get_mission_by_id(mission_id):
    for mission in missions_db:
        if mission.mission_id == mission_id:
            return mission
    return None


# --- Обработка ошибок (Шаг 4) ---
@app.errorhandler(404)
def not_found_error(error):
    return jsonify({"error": "Resource not found"}), 404


@app.errorhandler(400)
def bad_request_error(error):
    return jsonify({"error": "Bad request"}), 400


# --- Главная страница ---
@app.route('/api/v1', methods=['GET'])
def home():
    return "Сервер управления космическим флотом работает!", 200


# --- Эндпоинты: Космические корабли (Шаг 2) ---

# 1. Получение списка всех кораблей
@app.route('/api/v1/spaceships', methods=['GET'])
def get_spaceships():
    return jsonify([ship.to_dict() for ship in spaceships_db])


# 2. Добавление нового корабля
@app.route('/api/v1/spaceships', methods=['POST'])
def create_spaceship():
    if not request.json or 'name' not in request.json or 'type' not in request.json:
        abort(400)

    # Генерируем ID: длина списка + 1
    new_id = len(spaceships_db) + 1

    new_ship = Spaceship(
        spaceship_id=new_id,
        name=request.json['name'],
        type_=request.json['type'],
        status=request.json.get('status', 'available')
    )
    spaceships_db.append(new_ship)
    return jsonify(new_ship.to_dict()), 201


# 3. Обновление статуса корабля
@app.route('/api/v1/spaceships/<int:ship_id>', methods=['PUT'])
def update_spaceship_status(ship_id):
    ship = get_spaceship_by_id(ship_id)
    if ship is None:
        abort(404)

    if not request.json or 'status' not in request.json:
        abort(400)

    ship.update_status(request.json['status'])
    return jsonify(ship.to_dict())


# 4. Удаление корабля
@app.route('/api/v1/spaceships/<int:ship_id>', methods=['DELETE'])
def delete_spaceship(ship_id):
    ship = get_spaceship_by_id(ship_id)
    if ship is None:
        abort(404)

    spaceships_db.remove(ship)
    return jsonify({"result": True})


# --- Эндпоинты: Миссии (Шаг 3) ---

# 1. Получение списка миссий
@app.route('/api/v1/missions', methods=['GET'])
def get_missions():
    return jsonify([mission.to_dict() for mission in missions_db])


# 2. Создание новой миссии
@app.route('/api/v1/missions', methods=['POST'])
def create_mission():
    if not request.json or 'name' not in request.json or 'goal' not in request.json:
        abort(400)

    new_id = len(missions_db) + 1

    new_mission = Mission(
        mission_id=new_id,
        name=request.json['name'],
        goal=request.json['goal']
    )
    missions_db.append(new_mission)
    return jsonify(new_mission.to_dict()), 201


# 3. Добавление корабля к миссии
@app.route('/api/v1/missions/<int:mission_id>/add_spaceship', methods=['POST'])
def add_spaceship_to_mission(mission_id):
    mission = get_mission_by_id(mission_id)
    if mission is None:
        abort(404)

    if not request.json or 'spaceship_id' not in request.json:
        abort(400)

    ship_id = request.json['spaceship_id']
    ship = get_spaceship_by_id(ship_id)

    if ship is None:
        return jsonify({"error": "Spaceship not found"}), 404

    mission.add_spaceship(ship)
    # Автоматически меняем статус корабля
    ship.update_status("in_mission")

    return jsonify(mission.to_dict())


if __name__ == "__main__":
    app.run(debug=True)