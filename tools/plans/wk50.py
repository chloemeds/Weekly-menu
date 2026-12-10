"""Menú WK50 (7 a 13 dic 2026). python3 tools/plans/wk50.py -> data/wk50.json
Martes y jueves carbs reducidos. Diciembre: sin onzas (calendario de adviento Lindt, ella apunta lo que come)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from menu import build_day, write_week  # noqa: E402

OIL = ('aceite', 5)
DAYS = []


def day(name, date, tipo, *meals):
    DAYS.append(build_day(name, date, tipo, [dict(zip(('meal', 'dish', 'items', 'recipe'), m)) for m in meals]))


MATCHA_D = ('leche_d', 150, '', 'Matcha con leche desnatada')
MATCHA_A = ('leche_a', 150, '', 'Matcha con bebida de almendra')


def cadi(g):
    return ('custom', [0, 0.25 * g, 0.33 * g, 0], 'Queso Cadí', '%d g (un trocito)' % g)


# ---------------- Lunes: regular
day('Lunes', '7 dic', 'reg',
    ('Desayuno', 'Tostada integral con jamón york + matcha latte (tomado)',
     [('pan_int', 45), ('york', 40), MATCHA_D]),
    ('Comida', 'Pechuga de pollo a la plancha con arroz y judías verdes + jamón ibérico y Lindt de postre (tomado)',
     [('pollo', 125), ('custom', [58.6, 4.6, 4.25, 0.6], 'Arroz redondo Nomen (vasito microondas)', '1 vasito (125 g)'), ('judias', 135), OIL, ('custom', [0, 7.8, 6.8, 0], 'Jamón ibérico de Jabugo', '25 g'), ('custom', [1.7, 0.5, 2.05, 0.6], 'Lindt Excellence 70% (postre, calendario)', '1 mini (5 g)')],
     ['Vasito de arroz al microondas, 1 min (abre una esquina de la tapa).',
      'Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Pechuga en filetes con sal y pimienta en sartén caliente con la cucharadita de aceite, 3–4 min por lado.']),
    ('Merienda', 'Yogur griego light con arándanos, granola y crema de avellana + matcha latte (tomado)',
     [('yog_light', 125, '1 ud (125 g)', 'Yogur griego light Mercadona'), ('granola', 14), ('arandanos', 30), ('crema_ave', 10), MATCHA_D]),
    ('Cena', 'Rodaballo a la plancha con calabacín + jamón ibérico y bombón Lindt de postre (tomado)',
     [('rodaballo', 100), ('calabacin', 100), OIL, ('custom', [0, 7.8, 6.8, 0], 'Jamón ibérico de Jabugo', '25 g'), ('custom', [5.6, 0.6, 5.9, 0.2], 'Bombón Lindor avellana (postre, calendario)', '1 ud (12,5 g)')],
     ['Calabacín en rodajas en sartén con la cucharadita de aceite y sal, 5 min, y reserva.',
      'Rodaballo con sal en la misma sartén, 3 min por cada lado.',
      'Sirve con unas gotas de limón.']),
    )

# ---------------- Martes: carbs reducidos
day('Martes', '8 dic', 'low',
    ('Desayuno', 'Tostada integral con paletilla y havarti light + 2 nueces + matcha latte (tomado)',
     [('pan_int', 25, '1 rebanada fina (25 g)'), ('serrano', 20, '20 g', 'Paletilla de jamón'), ('queso_l', 12.5, '½ loncha', 'Queso havarti light'), ('nueces', 8, '2 ud (8 g)'), MATCHA_A]),
    ('Comida', 'Hamburguesa de ternera Ametller con brócoli y aguacate + jamón ibérico, corazón Lindt y stick de postre (tomado)',
     [('custom', [1.9, 22.3, 11.2, 0], 'Hamburguesa de ternera ecológica Ametller Origen', '1 ud (120 g)'), ('brocoli', 150), ('aguacate', 70), OIL, ('custom', [5.3, 0.6, 3.5, 0], 'Corazón Lindt con leche y praliné (postre, calendario)', '1 ud (~10 g)'), ('custom', [0, 3.1, 2.7, 0], 'Jamón ibérico de Jabugo', '10 g'), ('custom', [3.45, 0.25, 1.1, 0.15], 'Barquillo relleno Antiu Xixona (postre)', '1 stick (5,5 g)')],
     ['Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Hamburguesa con sal en sartén muy caliente con la cucharadita de aceite, 3–4 min por lado.',
      'Sirve con el aguacate en láminas, sal y limón.']),
    ('Merienda', 'Fage 5% y Danone griego con arándanos, crema de avellana y chía (tomado)',
     [('custom', [3.0, 9.0, 5.0, 0], 'Fage 5%', '100 g'), ('custom', [2.2, 1.7, 3.5, 0], 'Danone griego natural', '50 g'), ('arandanos', 40), ('crema_ave', 10), ('chia', 10)]),
    ('Cena', 'Revuelto de setas y gambas + yogur griego light con crema de avellana de postre (tomado)',
     [('huevo', 110, '2 ud'), ('gambas', 60), ('setas', 140), OIL, ('yog_light', 125, '1 ud (125 g)', 'Yogur griego light Mercadona (postre)'), ('crema_ave', 5)],
     ['Setas troceadas en sartén con la cucharadita de aceite y sal, 5 min.',
      'Añade las gambas peladas, 2 min.',
      'Echa los huevos batidos con sal y remueve a fuego bajo hasta que cuajen, 1–2 min.']),
    )

# ---------------- Miércoles: regular
day('Miércoles', '9 dic', 'reg',
    ('Desayuno', 'Tostada integral con jamón york y queso light + matcha latte',
     [('pan_int', 45), ('york', 30), ('queso_l', 25, '1 loncha'), MATCHA_D]),
    ('Comida', 'Lentejas de casa con chorizo + pechuga de pollo a la plancha + kiwi y Lindt de postre (tomado)',
     [('lentejas', 69, '240 g de guiso (~69 g en crudo)', 'Lentejas (plato normal)'),
      ('custom', [1.2, 3, 6.5, 0.6], 'Chorizo y sofrito del guiso', '2 trocitos de chorizo'),
      ('pollo', 85), OIL, ('kiwi', 75, '1 ud', 'Kiwi (postre)'), ('custom', [2.3, 0.2, 4.2, 0], 'Lindt Les Pyrénéens negro (postre, calendario)', '1 ud (7,3 g)'), ('choco', 8)],
     ['Calienta un plato normal de lentejas (unos 260 g), con solo 2 trocitos de chorizo.',
      'Pechuga en filetes con sal y pimienta en sartén con la cucharadita de aceite, 3 min por lado.',
      'Primero las lentejas y de segundo el pollo.']),
    ('Merienda', 'Koukakis 0% con kiwi y granola + galleta (tomado)',
     [('custom', [6.0, 11.85, 0, 0], 'Koukakis 0%', '1 tarrina (150 g)'), ('kiwi', 75, '1 ud'), ('granola', 25), ('custom', [8.5, 1.1, 3.0, 1.6], 'Galleta Gullón Zero Digestive Avena Choco', '1 ud (14,2 g)')]),
    ('Cena', 'Lomo de cerdo a la plancha con brócoli + jamón ibérico y 2 sticks de postre (tomado)',
     [('lomo', 90), ('brocoli', 135), OIL, ('custom', [0, 4.7, 4.1, 0], 'Jamón ibérico de Jabugo', '15 g'), ('custom', [6.9, 0.5, 2.2, 0.3], 'Sticks de chocolate (postre)', '2 ud')],
     ['Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Filetes de lomo con sal y pimienta en sartén con la cucharadita de aceite, 2–3 min por lado.',
      'Sirve el lomo con el brócoli y unas gotas de limón.']),
    )

# ---------------- Jueves: carbs reducidos
day('Jueves', '10 dic', 'low',
    ('Desayuno', 'Huevo revuelto con jamón ibérico + 2 nueces + matcha latte (tomado)',
     [('huevo', 55, '1 ud'), ('custom', [0, 6.2, 5.4, 0], 'Jamón ibérico de Jabugo', '20 g'), ('nueces', 8, '2 ud (8 g)'), MATCHA_A]),
    ('Comida', 'Salmón y lomo a la plancha con judías verdes + osito Lindt y stick de postre (tomado)',
     [('salmon', 115), ('lomo', 30), ('judias', 150), OIL, ('custom', [5.2, 0.7, 3.6, 0], 'Osito Lindt Teddy de chocolate con leche (postre, calendario)', '1 ud (10 g)'), ('custom', [3.45, 0.25, 1.1, 0.15], 'Stick de chocolate (postre)', '1 ud')],
     ['Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 5–6 min.',
      'Salmón con sal en sartén con la cucharadita de aceite, 3–4 min por lado, con un chorro de limón.',
      'En la misma sartén, el lomo con sal y pimienta, 2–3 min por lado.',
      'Sirve con las judías verdes.']),
    ('Merienda', 'Danone griego natural con crema de avellana, chía y arándanos',
     [('custom', [6.6, 5.1, 10.5, 0], 'Danone griego natural', '150 g'), ('crema_ave', 15), ('chia', 15), ('arandanos', 40)]),
    ('Cena', 'Pollo al limón con brócoli',
     [('pollo', 150), ('brocoli', 150), OIL],
     ['Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Pechuga en tiras con sal y pimienta en sartén con la cucharadita de aceite, 5–6 min.',
      'Añade el zumo de medio limón y un poco de ralladura, 1 min, y sirve con el brócoli.']),
    )

# ---------------- Viernes: regular
day('Viernes', '11 dic', 'reg',
    ('Desayuno', 'Tostada integral con jamón serrano y queso Cadí + matcha latte',
     [('pan_int', 45), ('serrano', 20), cadi(16), MATCHA_D]),
    ('Comida', 'Pasta con gambas y calabacín',
     [('pasta', 80), ('gambas', 130), ('calabacin', 150), OIL],
     ['Pasta en agua con sal según el paquete (9–10 min) y escurre.',
      'Calabacín en dados en sartén con la cucharadita de aceite y sal, 4 min.',
      'Añade las gambas, 2–3 min, y mezcla con la pasta y pimienta.']),
    ('Merienda', 'Koukakis 0% con kiwi y chía',
     [('custom', [6.0, 11.85, 0, 0], 'Koukakis 0%', '1 tarrina (150 g)'), ('kiwi', 75, '1 ud'), ('chia', 10)]),
    ('Cena', 'Lubina a la plancha con judías verdes',
     [('lubina', 130), ('judias', 150), OIL],
     ['Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Lubina en lomos con sal, primero por la piel en sartén con la cucharadita de aceite, 3 min, y 1–2 min por el otro lado.',
      'Sirve con limón.']),
    )

# ---------------- Sábado: regular
day('Sábado', '12 dic', 'reg',
    ('Desayuno', 'Tostada integral con jamón york y queso Cadí + matcha latte',
     [('pan_int', 45), ('york', 30), cadi(16), MATCHA_D]),
    ('Comida', 'Bol de salmón con arroz y brócoli',
     [('salmon', 100), ('arroz', 70, '210 g cocido', 'Arroz (cocido)'), ('brocoli', 150), OIL, ('custom', [0.5, 0.5, 0, 0], 'Salsa de soja', '1 cucharadita')],
     ['Arroz en agua con sal 12 min (o según el paquete) y escurre.',
      'Salmón en dados con sal en sartén con la cucharadita de aceite, 4–5 min, y un chorrito de soja al final.',
      'Brócoli al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Monta el bol: arroz, salmón y brócoli.']),
    ('Merienda', 'Koukakis 0% con kiwi y chía',
     [('custom', [6.0, 11.85, 0, 0], 'Koukakis 0%', '1 tarrina (150 g)'), ('kiwi', 75, '1 ud'), ('chia', 10)]),
    ('Cena', 'Calamares a la plancha con alcachofas',
     [('calamar', 160), ('alcachofa', 150), OIL],
     ['Corazones de alcachofa escurridos y partidos en dos, en sartén con la cucharadita de aceite, 5 min hasta dorar, y reserva.',
      'Calamar en anillas o tiras con sal en la misma sartén muy caliente, 2–3 min.',
      'Sirve con perejil y limón.']),
    )

# ---------------- Domingo: regular
day('Domingo', '13 dic', 'reg',
    ('Desayuno', 'Tostada integral con pechuga de pavo y queso light + matcha latte',
     [('pan_int', 45), ('pavo_l', 30), ('queso_l', 25, '1 loncha'), MATCHA_D]),
    ('Comida', 'Lentejas de casa con chorizo + pechuga de pollo a la plancha',
     [('lentejas', 71, '~250 g de guiso (71 g en crudo)', 'Lentejas (plato normal)'),
      ('custom', [1.2, 3, 6.5, 0.6], 'Chorizo y sofrito del guiso', '2 trocitos de chorizo'),
      ('pollo', 70), OIL],
     ['Calienta un plato normal de lentejas (unos 250 g), con solo 2 trocitos de chorizo.',
      'Pechuga en filetes con sal y pimienta en sartén con la cucharadita de aceite, 3 min por lado.',
      'Primero las lentejas y de segundo el pollo.']),
    ('Merienda', 'Koukakis 0% con plátano y chía',
     [('custom', [6.0, 11.85, 0, 0], 'Koukakis 0%', '1 tarrina (150 g)'), ('platano', 60, '½ plátano (60 g)'), ('chia', 10)]),
    ('Cena', 'Pechuga de pavo a la plancha con judías verdes',
     [('pavo', 120), ('judias', 150), OIL],
     ['Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min, y saltéalas 1 min en la sartén con la cucharadita de aceite y sal.',
      'Pavo en filetes finos con sal y pimienta en la misma sartén, 3–4 min por lado.',
      'Sirve con unas gotas de limón.']),
    )

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    write_week(os.path.join(root, 'data', 'wk50.json'), 'WK50', 'Menú WK50 · 7 al 13 de diciembre', DAYS)
