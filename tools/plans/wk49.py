"""Menú WK49 (30 nov a 6 dic 2026). python3 tools/plans/wk49.py -> data/wk49.json
Solo de lunes a viernes a mediodía: el fin de semana Chloe está fuera. Martes y jueves carbs reducidos."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from menu import build_day, write_week  # noqa: E402

CH = ('choco', 8)
OIL = ('aceite', 5)
DAYS = []


def day(name, date, tipo, *meals):
    DAYS.append(build_day(name, date, tipo, [dict(zip(('meal', 'dish', 'items', 'recipe'), m)) for m in meals]))


MATCHA_D = ('leche_d', 150, '', 'Matcha con leche desnatada')
MATCHA_A = ('leche_a', 150, '', 'Matcha con bebida de almendra')
BUN = ('custom', [28.5, 5, 3, 1.5], 'Pan de hamburguesa', '1 ud (60 g)')

# ---------------- Lunes: regular
day('Lunes', '30 nov', 'reg',
    ('Desayuno', 'Tostada integral con pechuga de pavo + matcha latte',
     [('pan_int', 45), ('pavo_l', 40), MATCHA_D]),
    ('Comida', 'Hamburguesa Angus sin pan con patatas en airfryer y brócoli',
     [('burger_angus', 160, '1 ud (160 g)'), ('patata', 250), ('brocoli', 150), OIL, CH],
     ['Patata en gajos con la cucharadita de aceite, sal y pimentón: airfryer a 200 °C, 15 min (remueve a mitad).',
      'Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Hamburguesa con sal en sartén muy caliente, sin aceite, 3–4 min por lado.']),
    ('Merienda', 'Yogur griego light con plátano y granola',
     [('yog_light', 125, '1 ud (125 g)', 'Yogur griego light Mercadona'), ('platano', 100, '1 ud pequeña (100 g)'), ('granola', 15)]),
    ('Cena', 'Lubina a la plancha con calabacín',
     [('lubina', 120), ('calabacin', 150), OIL, CH],
     ['Calabacín en rodajas en sartén con la cucharadita de aceite y sal, 5 min, y reserva.',
      'Lubina en lomos con sal, primero por la piel a fuego medio-alto, 3 min, y 1–2 min por el otro lado.',
      'Sirve con el calabacín y unas gotas de limón.']),
    )

# ---------------- Martes: carbs reducidos
day('Martes', '1 dic', 'low',
    ('Desayuno', 'Huevo revuelto con jamón york + matcha latte',
     [('huevo', 55, '1 ud'), ('york', 30), MATCHA_A]),
    ('Comida', 'Salmón al horno con limón y judías verdes',
     [('salmon', 160), ('judias', 150), OIL, CH],
     ['Horno a 200 °C. Salmón con sal, pimienta, rodajas de limón y la cucharadita de aceite en una bandeja, 12–14 min.',
      'Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Sirve con un chorrito de limón por encima.']),
    ('Merienda', 'Koukakis griego con arándanos y una nuez',
     [('koukakis', 150), ('arandanos', 30), ('nueces', 5, '1 ud (5 g)')]),
    ('Cena', 'Pavo a la plancha con champiñones y aguacate',
     [('pavo', 130), ('champis', 150, '8 champiñones medianos'), ('aguacate', 50, '⅓ ud (50 g)'), OIL, CH],
     ['Champiñones laminados en sartén con la cucharadita de aceite y sal, 5 min, y reserva.',
      'Filetes de pavo con sal y pimienta en la misma sartén caliente, 3 min por lado.',
      'Sirve con los champiñones y el aguacate en láminas con sal y limón.']),
    )

# ---------------- Miércoles: regular
day('Miércoles', '2 dic', 'reg',
    ('Desayuno', 'Tostada integral con jamón york y queso light + matcha latte',
     [('pan_int', 45), ('york', 30), ('queso_l', 12.5), MATCHA_D]),
    ('Comida', 'Pasta con pesto, pollo y calabacín',
     [('pasta', 80), ('pollo', 110), ('calabacin', 150), ('pesto', 15, '1 cucharada (15 g)'), OIL, CH],
     ['Pasta en agua con sal 10–11 min (o según el paquete).',
      'Pollo en tacos con sal y pimienta en sartén con la cucharadita de aceite, 5 min.',
      'Añade el calabacín en dados, 4–5 min más.',
      'Escurre la pasta, mézclala con la sartén y, fuera del fuego, con el pesto.']),
    ('Merienda', 'Skyr con kiwi y granola',
     [('skyr', 150, '1,5 ud (150 g)'), ('kiwi', 75, '1 ud'), ('granola', 20)]),
    ('Cena', 'Merluza a la plancha con judías verdes',
     [('merluza', 150), ('judias', 150), OIL, CH],
     ['Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Merluza en lomos con sal y pimienta en sartén con la cucharadita de aceite, 3–4 min por lado.',
      'Sirve con perejil picado y limón.']),
    )

# ---------------- Jueves: carbs reducidos
day('Jueves', '3 dic', 'low',
    ('Desayuno', 'Huevo revuelto con jamón serrano + matcha latte',
     [('huevo', 55, '1 ud'), ('serrano', 25), MATCHA_A]),
    ('Comida', 'Lomo a la plancha con setas y aguacate',
     [('lomo', 150), ('setas', 150), ('aguacate', 70, '½ ud (70 g)'), OIL, CH],
     ['Setas troceadas en sartén con la cucharadita de aceite y sal, 5–6 min, y reserva.',
      'Lomo en filetes con sal y pimienta en la misma sartén muy caliente, 2–3 min por lado.',
      'Sirve con las setas y el aguacate en láminas con sal y limón.']),
    ('Merienda', 'Koukakis griego con crema de avellana y arándanos',
     [('koukakis', 150), ('crema_ave', 10), ('arandanos', 20)]),
    ('Cena', 'Dorada al horno con brócoli',
     [('dorada', 140), ('brocoli', 150), OIL, CH],
     ['Horno a 200 °C. Brócoli en ramilletes en la bandeja con la cucharadita de aceite y sal, 5 min.',
      'Añade la dorada en lomos con sal, pimienta y limón.',
      'Hornea 10–12 min más, hasta que el pescado se separe en láminas.']),
    )

# ---------------- Viernes: regular, solo hasta la comida (fin de semana fuera)
day('Viernes', '4 dic', 'reg',
    ('Desayuno', 'Tostada integral con pavo y queso light + matcha latte',
     [('pan_int', 45), ('pavo_l', 30), ('queso_l', 12.5), MATCHA_D]),
    ('Comida', 'Pechuga de pollo a la plancha con arroz y brócoli',
     [('pollo', 140), ('arroz', 80), ('brocoli', 150), OIL, CH],
     ['Arroz en agua con sal 12 min (o según el paquete) y escurre.',
      'Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Pechuga en filetes con sal y pimienta en sartén caliente con la cucharadita de aceite, 3–4 min por lado.']),
    )

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    write_week(os.path.join(root, 'data', 'wk49.json'), 'WK49', 'Menú WK49 · 30 de noviembre al 4 de diciembre', DAYS)
