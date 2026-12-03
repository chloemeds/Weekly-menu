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
    ('Desayuno', 'Tostada de pan payés con pechuga de pavo + matcha latte (tomado)',
     [('custom', [27.5, 5, 0.8, 1.4], 'Pan payés', '55 g'), ('pavo_l', 40), MATCHA_D]),
    ('Comida', 'Salmón al horno con limón, arroz y brócoli + stick de postre (tomado)',
     [('salmon', 150), ('custom', [58.6, 4.6, 4.25, 0.6], 'Arroz redondo Nomen (vasito microondas)', '1 vasito (125 g)'), ('brocoli', 150), OIL, ('custom', [3.45, 0.25, 1.1, 0.15], 'Barquillo relleno Antiu Xixona (postre)', '1 stick (5,5 g)')],
     ['Vasito de arroz al microondas, 1 min (abre una esquina de la tapa).',
      'Horno a 200 °C. Salmón con sal, pimienta, la cucharadita de aceite y rodajas de limón en una bandeja, 12–14 min.',
      'Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.']),
    ('Merienda', 'Fage 0% con kiwi, granola y miel + 2 sticks (tomado)',
     [('custom', [4.5, 15.45, 0, 0], 'Fage 0%', '150 g'), ('custom', [4.1, 0, 0, 0], 'Miel', '1 cucharadita pequeña (5 g)'), ('kiwi', 75, '1 ud'), ('granola', 15), ('custom', [6.9, 0.5, 2.2, 0.3], 'Barquillos rellenos Antiu Xixona', '2 sticks (11 g)')]),
    ('Cena', 'Pechuga de pavo a la plancha con calabacín + stick de postre (tomado)',
     [('pavo', 120), ('calabacin', 150), OIL, ('custom', [3.45, 0.25, 1.1, 0.15], 'Barquillo relleno Antiu Xixona (postre)', '1 stick (5,5 g)')],
     ['Calabacín en rodajas en sartén con la cucharadita de aceite y sal, 5 min, y reserva.',
      'Pechuga de pavo en filetes finos con sal y pimienta, en la misma sartén a fuego medio-alto, 3–4 min por cada lado.',
      'Sirve con el calabacín y unas gotas de limón.']),
    )

# ---------------- Martes: carbs reducidos
day('Martes', '1 dic', 'low',
    ('Desayuno', 'Huevo revuelto con queso light y fuet, dos nueces + matcha latte (tomado)',
     [('huevo', 55, '1 ud'), ('queso_l', 12.5), ('fuet', 5), ('nueces', 8, '2 ud (8 g)'), MATCHA_A]),
    ('Comida', 'Hamburguesa Angus sin pan con judías verdes + Lindor de postre (tomado)',
     [('burger_angus', 160, '1 ud (160 g)'), ('judias', 150), OIL, ('custom', [5.6, 0.6, 5.9, 0.2], 'Bombón Lindor rojo (postre)', '1 bola (12,5 g)')],
     ['Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Saltéalas 2 min en sartén con la cucharadita de aceite y sal, y reserva.',
      'Hamburguesa con sal en la misma sartén muy caliente, 3–4 min por lado.']),
    ('Merienda', 'Fage 0% con arándanos, granola y miel (tomado)',
     [('custom', [4.5, 15.45, 0, 0], 'Fage 0%', '150 g'), ('arandanos', 40), ('granola', 5, '5 g', 'Granola sin azúcar'), ('custom', [4.1, 0, 0, 0], 'Miel', '1 cucharadita pequeña (5 g)')]),
    ('Cena', 'Pavo a la plancha con champiñones, brócoli y fuet + 2 onzas (tomado)',
     [('pavo', 130), ('champis', 80, '4 champiñones medianos'), ('brocoli', 100), ('fuet', 10), OIL, ('choco', 16, '2 onzas (16 g)')],
     ['Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4 min.',
      'Champiñones laminados en sartén con la cucharadita de aceite y sal, 4 min; añade el brócoli 1 min y reserva.',
      'Filetes de pavo con sal y pimienta en la misma sartén caliente, 3 min por lado.',
      'Sirve con las verduras y el fuet en rodajas.']),
    )

# ---------------- Miércoles: regular
day('Miércoles', '2 dic', 'reg',
    ('Desayuno', 'Tostada integral con fuet y queso light + matcha latte (tomado)',
     [('pan_int', 45), ('fuet', 12), ('queso_l', 12.5), MATCHA_D]),
    ('Comida', 'Pavo con pimentón, boniato y calabacín + patatas fritas, Lindt y Reese\'s de postre (tomado)',
     [('boniato', 240), ('pavo', 140), ('calabacin', 140), ('aceite', 10, '2 cucharaditas'), ('custom', [10.4, 1.2, 6.4, 0.9], 'Patatas fritas artesanas Hacendado', '20 g'), ('custom', [3.8, 0.6, 4.0, 0.7], 'Lindt Excellence negro con sal (postre)', '1 cuadradito (10 g)'), ('custom', [4.4, 1.0, 2.6, 0.3], 'Mini figurita Reese\'s (postre, estimado)', '1 ud (9 g)')],
     ['Boniato pinchado con un tenedor al microondas, 7–8 min, y luego en dados a la airfryer a 200 °C, 5 min.',
      'Pavo en tacos con sal, pimentón dulce y orégano en sartén con la cucharadita de aceite, 5 min.',
      'Añade el calabacín en dados, 4–5 min más.',
      'Sirve con el boniato y unas gotas de limón.']),
    ('Merienda', 'Yogur griego light y Fage 5% con kiwi, granada, crema de avellana y chía (tomado)',
     [('yog_light', 125, '1 ud (125 g)', 'Yogur griego light Mercadona'), ('custom', [1.65, 4.95, 2.75, 0], 'Fage 5%', '55 g'), ('kiwi', 75, '1 ud'), ('granada', 15), ('crema_ave', 7), ('chia', 5)]),
    ('Cena', 'Dorada con judías verdes y brócoli + Fage 5% con crema de avellana (tomado)',
     [('dorada', 120), ('judias', 150), ('brocoli', 25), OIL, ('custom', [0.9, 2.7, 1.5, 0], 'Fage 5%', '30 g'), ('crema_ave', 6)],
     ['Judías verdes y brócoli al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Dorada en lomos con sal, primero por la piel en sartén con la cucharadita de aceite, 3 min, y 1–2 min por el otro lado.',
      'Sirve con limón.']),
    )

# ---------------- Jueves: carbs reducidos
day('Jueves', '3 dic', 'low',
    ('Desayuno', 'Huevo revuelto con pavo + matcha latte (tomado)',
     [('huevo', 55, '1 ud'), ('pavo_l', 40), MATCHA_A, ('leche_d', 10, '10 ml', 'Leche desnatada (en el matcha)'), ('custom', [0.8, 0, 0, 0], 'Miel', '1 gota (1 g)')]),
    ('Comida', 'Filete de ternera a la plancha con setas y aguacate + Lindt y 2 sticks de postre (tomado)',
     [('ternera', 130), ('setas', 150), ('aguacate', 65), OIL, ('custom', [2.5, 0.3, 4.2, 0], 'Lindt Les Pyrénéens con leche (postre, calendario)', '1 ud (7,3 g)'), ('custom', [6.9, 0.5, 2.2, 0.3], 'Barquillos rellenos Antiu Xixona (postre)', '2 sticks (11 g)')],
     ['Setas troceadas en sartén con la cucharadita de aceite y sal, 5–6 min, y reserva.',
      'Filete con sal y pimienta en la misma sartén muy caliente, 1–2 min por lado.',
      'Sirve con las setas y el aguacate en láminas con sal y limón.']),
    ('Merienda', 'Fage 5% con crema de avellana, chía y arándanos + 2 sticks',
     [('custom', [4.5, 13.5, 7.5, 0], 'Fage 5%', '150 g'), ('crema_ave', 15), ('chia', 5), ('arandanos', 40), ('custom', [6.9, 0.5, 2.2, 0.3], 'Barquillos rellenos Antiu Xixona', '2 sticks (11 g)')]),
    ('Cena', 'Dorada al horno con brócoli',
     [('dorada', 140), ('brocoli', 150), OIL],
     ['Horno a 200 °C. Brócoli en ramilletes en la bandeja con la cucharadita de aceite y sal, 5 min.',
      'Añade la dorada en lomos con sal, pimienta y limón.',
      'Hornea 10–12 min más, hasta que el pescado se separe en láminas.']),
    )

# ---------------- Viernes: regular, solo hasta la comida (fin de semana fuera)
day('Viernes', '4 dic', 'reg',
    ('Desayuno', 'Tostada de pan payés con pavo y queso light + matcha latte',
     [('custom', [27.5, 5, 0.8, 1.4], 'Pan payés', '55 g'), ('pavo_l', 30), ('queso_l', 12.5), MATCHA_D]),
    ('Comida', 'Pechuga de pollo a la plancha con arroz y brócoli',
     [('pollo', 140), ('arroz', 80, '240 g cocido'), ('brocoli', 150), OIL],
     ['Arroz en agua con sal 12 min (o según el paquete) y escurre.',
      'Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Pechuga en filetes con sal y pimienta en sartén caliente con la cucharadita de aceite, 3–4 min por lado.']),
    )

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    write_week(os.path.join(root, 'data', 'wk49.json'), 'WK49', 'Menú WK49 · 30 de noviembre al 4 de diciembre', DAYS)
