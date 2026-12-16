"""Menú WK51 (14 a 20 dic 2026). python3 tools/plans/wk51.py -> data/wk51.json
Martes y jueves carbs reducidos. Diciembre: sin onzas (calendario Lindt). Viernes cena fuera."""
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
NOMEN = ('custom', [58.6, 4.6, 4.25, 0.6], 'Arroz redondo Nomen (vasito microondas)', '1 vasito (125 g)')


def fage(g=150):
    return ('custom', [0.03 * g, 0.09 * g, 0.05 * g, 0], 'Fage 5%', '%d g' % g)


def danone(g=150):
    return ('custom', [0.044 * g, 0.034 * g, 0.07 * g, 0], 'Danone griego natural', '%d g' % g)


def jabugo(g):
    return ('custom', [0, 0.31 * g, 0.27 * g, 0], 'Jamón ibérico de Jabugo', '%d g' % g)


def cadi(g):
    return ('custom', [0, 0.25 * g, 0.33 * g, 0], 'Queso Cadí', '%d g (un trocito)' % g)


# ---------------- Lunes: regular
day('Lunes', '14 dic', 'reg',
    ('Desayuno', 'Tostada integral con queso light y jamón de Jabugo + matcha latte (tomado)',
     [('pan_int', 40), ('queso_l', 12.5), jabugo(22), MATCHA_D]),
    ('Comida', 'Pechuga de pollo a la plancha con arroz y judías verdes + yogur con crema de avellana Lindt Pyrénéens y stick de postre (tomado)',
     [('pollo', 150), NOMEN, ('judias', 150), OIL, ('yog_light', 125, '1 ud (125 g)', 'Yogur griego light Mercadona (postre)'), ('crema_ave', 8), ('custom', [2.5, 0.3, 4.2, 0], 'Lindt Les Pyrénéens con leche (postre, calendario)', '1 ud (7,3 g)'), ('custom', [3.45, 0.25, 1.1, 0.15], 'Barquillo relleno Antiu Xixona (postre)', '1 stick (5,5 g)')],
     ['Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Pechuga en filetes con sal y pimienta en sartén caliente con la cucharadita de aceite, 3–4 min por lado.',
      'Vasito de arroz al microondas, 1 min (abre una esquina de la tapa).']),
    ('Merienda', 'Koukakis 0% con kiwi, granola y chía',
     [('koukakis0', 150, '1 ud (150 g)'), ('kiwi', 75, '1 ud'), ('granola', 15), ('chia', 10)]),
    ('Cena', 'Dorada al horno con alcachofas',
     [('dorada', 100), ('alcachofa', 150), OIL],
     ['Horno a 200 °C. Corazones de alcachofa partidos en dos con sal y la cucharadita de aceite en la bandeja, 8 min.',
      'Añade los lomos de dorada con sal y limón, 10 min más.',
      'Sirve con unas gotas de limón.']),
    )

# ---------------- Martes: carbs reducidos
day('Martes', '15 dic', 'low',
    ('Desayuno', 'Queso light y jamón york + matcha latte (tomado)',
     [('queso_l', 25, '1 loncha'), ('york', 25), MATCHA_A, ('leche_d', 20, '', 'Leche desnatada (en el matcha)')]),
    ('Comida', 'Muslos de pollo con judías verdes + jamón ibérico, Lindt Pyrénéens y onza de chocolate negro (tomado)',
     [('muslo', 150, '2 muslos (~150 g sin hueso)', 'Muslos de pollo'), ('judias', 150), OIL, jabugo(10), ('custom', [2.5, 0.3, 4.2, 0], 'Lindt Les Pyrénéens (postre, calendario)', '1 ud (7,3 g)'), ('choco', 8)],
     ['Muslos con sal y pimienta en airfryer a 200 °C, 18–20 min, dándoles la vuelta a mitad.',
      'Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min, con la cucharadita de aceite.',
      'Sirve juntos.']),
    ('Merienda', 'Reset Matcha Cinnamon Cloud + medio plátano, almendras y nueces (tomado)',
     [('custom', [8.8, 4.9, 6.6, 0], 'Matcha Cinnamon Cloud con leche entera (+ espuma de canela)', '1 vaso (~155 ml + espuma)'), ('platano', 60, '½ plátano (60 g)'), ('almendras', 6, '5 ud (6 g)'), ('nueces', 8, '2 ud (8 g)')]),
    ('Cena', 'Salmón a la plancha con limón y brócoli',
     [('salmon', 150), ('brocoli', 150), OIL],
     ['Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Salmón con sal en sartén con la cucharadita de aceite, 3–4 min por lado (o airfryer 200 °C, 10 min).',
      'Sirve con el brócoli y un buen chorro de limón.']),
    )

# ---------------- Miércoles: regular
day('Miércoles', '16 dic', 'reg',
    ('Desayuno', 'Tostada de pan de pagès con jamón york y queso light + matcha latte (tomado)',
     [('custom', [22.0, 3.8, 0.5, 1.3], 'Pan de pagès', '45 g'), ('york', 35), ('queso_l', 25, '1 loncha'), MATCHA_D]),
    ('Comida', 'Chuletas de paletilla de cordero con raviolis de carrillera, judías verdes, champiñones y jamón ibérico + bombón Lindor negro y onza de chocolate negro (tomado)',
     [('custom', [0, 14.0, 12.0, 0], 'Paletilla de cordero', '2 chuletas (~80 g sin hueso)'), ('custom', [28.0, 9.1, 9.6, 2.8], 'Raviolis de carrillera Hacendado', '4 raviolis (100 g)'), ('judias', 100), ('champis', 80, '4 champiñones medianos'), jabugo(15), OIL, ('custom', [4.1, 0.7, 6.1, 0.8], 'Lindt Lindor chocolate negro 60%', '1 bola (12,5 g)'), ('choco', 8)],
     ['Raviolis en agua hirviendo a fuego medio, 5 min, y escúrrelos.',
      'Judías verdes y champiñones laminados en sartén con la cucharadita de aceite, 6–7 min.',
      'Chuletas de cordero con sal a la plancha, 3 min por lado, y sirve con el jamón.']),
    ('Merienda', 'Overnight oats con arándanos, chía y crema de avellana',
     [('avena', 40, '40 g (4 cucharadas)'), ('leche_a', 100, '100 ml', 'Leche de almendras Ametller'), ('chia', 10), ('arandanos', 40), ('crema_ave', 10), ('custom', [0, 0, 0, 0], 'Canela', 'una pizca')],
     ['La noche antes, mezcla en un tarro la avena, la leche de almendras, la chía y la canela.',
      'Tápalo y déjalo en la nevera toda la noche (mínimo 4 h).',
      'Por la tarde, remueve y pon por encima los arándanos y la crema de avellana.']),
    ('Cena', 'Lubina a la plancha con calabacín salteado + natilla proteína de chocolate (tomado)',
     [('lubina', 130, '1 lomo (~130 g)'), ('calabacin', 200, '200 g (1 calabacín pequeño)'), OIL, ('custom', [12.1, 6.0, 1.9, 0], 'Natilla de chocolate proteína Danone', '1 ud (120 g)')],
     ['Calabacín en rodajas finas salteado en sartén con la cucharadita de aceite, sal y pimienta, 6–7 min.',
      'Lubina con sal y pimienta a la plancha, primero por la piel 3 min y 1–2 min por el otro lado.',
      'Sirve juntos.']),
    )

# ---------------- Jueves: carbs reducidos
day('Jueves', '17 dic', 'low',
    ('Desayuno', 'Huevo revuelto con jamón de Jabugo y pavo + matcha latte',
     [('huevo', 55, '1 ud'), jabugo(20), ('pavo_l', 30), ('nueces', 8, '2 ud (8 g)'), MATCHA_A]),
    ('Comida', 'Hamburguesa de ternera Ametller con boniato, champiñones y aguacate',
     [('custom', [1.9, 22.3, 11.2, 0], 'Hamburguesa de ternera ecológica Ametller Origen', '1 ud (120 g)'), ('boniato', 100), ('champis', 160, '8 champiñones medianos'), ('aguacate', 100, '½ aguacate (100 g)'), OIL],
     ['Boniato pinchado al microondas, 5 min; luego en dados a la airfryer a 200 °C, 5 min.',
      'Champiñones laminados en sartén con la cucharadita de aceite y sal, 5 min, y reserva.',
      'Hamburguesa con sal en la misma sartén muy caliente, 3–4 min por lado.',
      'Sirve con el boniato, los champiñones y el aguacate en láminas con sal y limón.']),
    ('Merienda', 'Danone griego natural con crema de avellana, chía y arándanos',
     [danone(), ('crema_ave', 10), ('chia', 10), ('arandanos', 30)]),
    ('Cena', 'Lubina a la plancha con judías verdes',
     [('lubina', 180), ('judias', 150), OIL],
     ['Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Lubina en lomos con sal, primero por la piel en sartén con la cucharadita de aceite, 3 min, y 1–2 min por el otro lado.',
      'Sirve con limón.']),
    )

# ---------------- Viernes: regular, cena fuera
day('Viernes', '18 dic', 'reg',
    ('Desayuno', 'Tostada integral con jamón york y queso Cadí + matcha latte',
     [('pan_int', 60), ('york', 30), cadi(15), MATCHA_D]),
    ('Comida', 'Lomo a la plancha con boniato y judías verdes',
     [('lomo', 120), ('boniato', 200), ('judias', 150), OIL],
     ['Boniato pinchado al microondas, 6–7 min; luego en dados a la airfryer a 200 °C, 5 min.',
      'Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Lomo con sal y pimienta en sartén caliente con la cucharadita de aceite, 2–3 min por lado.']),
    ('Merienda', 'Danone griego natural con kiwi y chía',
     [danone(), ('kiwi', 75, '1 ud'), ('chia', 10)]),
    ('Cena', 'Cena fuera (dime lo que tomes y lo apunto)',
     [('custom', [0, 0, 0, 0], 'Lo que pidas', '—')]),
    )

# ---------------- Sábado: regular
day('Sábado', '19 dic', 'reg',
    ('Desayuno', 'Tostada integral con pechuga de pavo y queso Cadí + matcha latte',
     [('pan_int', 60), ('pavo_l', 20), cadi(15), MATCHA_D]),
    ('Comida', 'Quesadillas de pollo y champiñones',
     [('tortilla_trigo', 120, '3 ud'), ('pollo', 100), ('champis', 120, '6 champiñones medianos'), ('queso_l', 12.5, '½ loncha'), OIL],
     ['Champiñones laminados y pollo en tiras con sal y pimienta en sartén con la cucharadita de aceite, 6–7 min.',
      'Reparte el relleno y la loncha de queso en media tortilla, dobla y repite con las otras dos.',
      'Dóralas en la sartén sin aceite, 2 min por lado, y córtalas en triángulos.']),
    ('Merienda', 'Danone griego natural con arándanos, granola y chía',
     [danone(), ('arandanos', 30), ('granola', 10), ('chia', 10)]),
    ('Cena', 'Lomos de merluza a la plancha con alcachofas',
     [('merluza', 150), ('alcachofa', 150), OIL],
     ['Corazones de alcachofa escurridos y partidos en dos, en sartén con la cucharadita de aceite, 5 min hasta dorar, y reserva.',
      'Merluza con sal en sartén con la cucharadita de aceite, 3 min por lado.',
      'Sirve con unas gotas de limón.']),
    )

# ---------------- Domingo: regular
day('Domingo', '20 dic', 'reg',
    ('Desayuno', 'Tostada integral con huevo revuelto + matcha latte',
     [('pan_int', 60), ('huevo', 55, '1 ud'), MATCHA_D]),
    ('Comida', 'Solomillo de cerdo con patatas en airfryer y judías verdes',
     [('solomillo', 150), ('patata', 250), ('judias', 150), OIL],
     ['Patatas en gajos con sal y pimentón a la airfryer a 200 °C, 15 min, removiendo a mitad.',
      'Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Solomillo en medallones con sal y pimienta en sartén con la cucharadita de aceite, 3 min por lado.']),
    ('Merienda', 'Danone griego natural con plátano y chía',
     [danone(), ('platano', 60, '½ plátano (60 g)'), ('chia', 10)]),
    ('Cena', 'Pechuga de pavo a la plancha con brócoli y aguacate',
     [('pavo', 130), ('brocoli', 150), ('aguacate', 40), OIL],
     ['Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Pavo en filetes finos con sal y pimienta en la misma sartén, 3–4 min por lado.',
      'Sirve con unas gotas de limón.']),
    )

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    write_week(os.path.join(root, 'data', 'wk51.json'), 'WK51', 'Menú WK51 · 14 al 20 de diciembre', DAYS)
