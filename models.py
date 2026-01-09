class Spaceship:
    def __init__(self, spaceship_id, name, type_, status="available"):
        self.spaceship_id = spaceship_id
        self.name = name
        self.type_ = type_
        self.status = status

    def update_status(self, new_status):
        self.status = new_status

    # Метод для удобного преобразования в JSON
    def to_dict(self):
        return {
            "spaceship_id": self.spaceship_id,
            "name": self.name,
            "type": self.type_,
            "status": self.status
        }


class Mission:
    def __init__(self, mission_id, name, goal, status="planned"):
        self.mission_id = mission_id
        self.name = name
        self.goal = goal
        self.status = status
        self.spaceships = []  # Список объектов Spaceship

    def add_spaceship(self, spaceship):
        self.spaceships.append(spaceship)

    # Метод для удобного преобразования в JSON
    def to_dict(self):
        return {
            "mission_id": self.mission_id,
            "name": self.name,
            "goal": self.goal,
            "status": self.status,
            # Превращаем список объектов кораблей в список их данных
            "spaceships": [ship.to_dict() for ship in self.spaceships]
        }


class CrewMember:
    def __init__(self, member_id, name, role):
        self.member_id = member_id
        self.name = name
        self.role = role

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "role": self.role
        }


# --- Проверка работы (Шаг 4) ---
if __name__ == "__main__":
    # Создаем корабль
    ship1 = Spaceship(1, "Voyager", "research")
    print(f"Корабль создан: {ship1.name}, Статус: {ship1.status}")

    # Меняем статус
    ship1.update_status("in_mission")
    print(f"Новый статус: {ship1.status}")

    # Создаем миссию и добавляем туда корабль
    mission1 = Mission(1, "Mars Rover", "research")
    mission1.add_spaceship(ship1)
    print(f"В миссии '{mission1.name}' участвует кораблей: {len(mission1.spaceships)}")