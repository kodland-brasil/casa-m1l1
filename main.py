width = 0
length = 0
height = 0
"""

Координаты начала дома

"""

def on_on_chat():
    global width, length, height
    z0 = 0
    y0 = 0
    x0 = 0
    # Телепорт игрока перед домом
    player.teleport(pos(0, 0, -5))
    blocks.fill(AIR, pos(0, 0, 0), pos(6, 6, 6), FillOperation.REPLACE)
    # Размеры дома
    width = 5
    length = 5
    height = 3
    # Строим стены (земля)
    # Передняя и задняя стена
    blocks.fill(DIRT,
        pos(x0, y0, z0),
        pos(x0 + 4, y0 + 1, z0),
        FillOperation.REPLACE)
    # передняя, 1 уровень
    blocks.fill(DIRT,
        pos(x0, y0, z0 + 4),
        pos(x0 + 4, y0 + 1, z0 + 4),
        FillOperation.REPLACE)
    # задняя, 1 уровень
    blocks.fill(DIRT,
        pos(x0, y0 + 1, z0),
        pos(x0 + 4, y0 + 1, z0),
        FillOperation.REPLACE)
    # передняя, 2 уровень
    blocks.fill(DIRT,
        pos(x0, y0 + 1, z0 + 4),
        pos(x0 + 4, y0 + 1, z0 + 4),
        FillOperation.REPLACE)
    # задняя, 2 уровень
    # Левая и правая стена
    blocks.fill(DIRT,
        pos(x0, y0, z0 + 1),
        pos(x0, y0 + 1, z0 + 3),
        FillOperation.REPLACE)
    # левая, уровни 1-2
    blocks.fill(DIRT,
        pos(x0 + 4, y0, z0 + 1),
        pos(x0 + 4, y0 + 1, z0 + 3),
        FillOperation.REPLACE)
    # правая, уровни 1-2
    # Убираем место под дверь (по центру передней стены)
    blocks.place(AIR, pos(x0 + 2, y0, z0))
    blocks.place(AIR, pos(x0 + 2, y0 + 1, z0))
    blocks.place(OAK_DOOR, pos(x0 + 2, y0, z0))
    # Устанавливаем окна (по центру, на 2 уровне)
    blocks.place(GLASS, pos(x0 + 2, y0 + 1, z0 + 4))
    # задняя
    blocks.place(GLASS, pos(x0, y0 + 1, z0 + 2))
    # левая
    blocks.place(GLASS, pos(x0 + 4, y0 + 1, z0 + 2))
    # правая
    # Крыша (уровень 2 + 1 = 3)
    blocks.fill(DIRT,
        pos(x0, y0 + 2, z0),
        pos(x0 + 4, y0 + 2, z0 + 4),
        FillOperation.REPLACE)
player.on_chat("Home", on_on_chat)
# Начальная точка
x = 0
y = 0
z = 0

# Телепортируем игрока перед домом
player.teleport(pos(x + 2, y, z - 2))

# Размеры дома
size = 5
roof_height = y + 2  # Крыша на третьем уровне (0, 1, 2)

# 1. Стены — только периметр
for dx in range(size):
    for dy in range(2):  # Только 2 уровня стены (0 и 1)
        # Передняя (с дверью)
        if not (dx == 2 and dy == 0):  # Пропускаем место под дверь
            blocks.place(DIRT, pos(x + dx, y + dy, z))
        # Задняя
        blocks.place(DIRT, pos(x + dx, y + dy, z + size - 1))
    # Боковые стены (без углов)
    for dy in range(2):
        if dx != 0 and dx != size - 1:
            blocks.place(DIRT, pos(x, y + dy, z + dx))
            blocks.place(DIRT, pos(x + size - 1, y + dy, z + dx))

# 2. Крыша
blocks.fill(DIRT, pos(x, roof_height, z), pos(x + size - 1, roof_height, z + size - 1))

# 3. Дверь (по центру передней стены)
blocks.place(OAK_DOOR, pos(x + 2, y, z))

# 4. Окна (по центру на втором уровне)
blocks.place(GLASS, pos(x + 2, y + 1, z + size - 1))         # Задняя
blocks.place(GLASS, pos(x, y + 1, z + 2))                    # Левая
blocks.place(GLASS, pos(x + size - 1, y + 1, z + 2))         # Правая