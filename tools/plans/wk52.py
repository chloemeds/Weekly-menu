"""Menú WK52 (21 a 27 dic 2026, Navidad). python3 tools/plans/wk52.py -> data/wk52.json
Lunes, miércoles, jueves (mediodía) y domingo keto (carbs reducidos). Martes cena fuera.
Jueves 24 cena de Navidad, viernes 25 comida de Navidad y sin cena. Sin onzas (calendario Lindt)."""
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
KOU = ('koukakis', 150, '150 g', 'Yogur griego Koukakis 10%')
SKY = ('skyr', 150, '150 g', 'Skyr')
FUERA = ('custom', [0, 0, 0, 0], 'Lo que tomes', '—')


def mantequilla(g):
    return ('custom', [0.001 * g, 0.007 * g, 0.82 * g, 0], 'Mantequilla', '%d g' % g)


def jabugo(g):
    return ('custom', [0, 0.31 * g, 0.27 * g, 0], 'Jamón ibérico de Jabugo', '%d g' % g)


def cadi(g):
    return ('custom', [0, 0.25 * g, 0.33 * g, 0], 'Queso Cadí', '%d g (un trocito)' % g)


# ---------------- Lunes: keto
day('Lunes', '21 dic', 'low',
    ('Desayuno', 'Queso light, jamón york y nueces + matcha latte (tomado)',
     [('queso_l', 25, '1 loncha'), ('york', 30), ('nueces', 16, '4 nueces (16 g)'), MATCHA_A]),
    ('Comida', 'Lentejas de casa + pechuga de pollo con brócoli + bola Lindor, onza y kiwi de postre (tomado)',
     [('lentejas', 52, '180 g de guiso', 'Lentejas de casa'), ('custom', [0.2, 2.4, 3.8, 0], 'Chorizo (de las lentejas)', '2 trocitos'),
      ('pollo', 100), ('brocoli', 130), OIL,
      ('custom', [5.4, 0.6, 5.8, 0.2], 'Lindt Lindor rojo (postre, calendario)', '1 bola'),
      ('custom', [2.6, 0.8, 3.4, 0.9], 'Onza de chocolate negro 72%', '1 onza (8 g)'), ('kiwi', 75, '1 ud')],
     ['Calienta el plato de lentejas de casa.',
      'Brócoli al vapor en el microondas, 4–5 min; pechuga a la plancha con la cucharadita de aceite, 3–4 min por lado.']),
    ('Merienda', 'Koukakis 10% con crema de avellana, arándanos y stick de avellana (tomado)',
     [KOU, ('crema_ave', 6), ('arandanos', 10), ('custom', [3.45, 0.25, 1.1, 0.15], 'Barquillo relleno de avellana Antiu Xixona', '1 stick (5,5 g)')]),
    ('Cena', 'Salmón a la plancha con limón y alcachofas',
     [('salmon', 130), ('alcachofa', 150), OIL],
     ['Corazones de alcachofa partidos en dos a la airfryer a 200 °C con sal y la cucharadita de aceite, 10 min.',
      'Salmón con sal en sartén caliente, por la piel 4 min y 2 min por el otro lado.',
      'Sirve con zumo de limón.']),
    )

# ---------------- Martes: regular, lentejas y cena fuera
day('Martes', '22 dic', 'reg',
    ('Desayuno', 'Tostada integral con jamón de Jabugo + matcha latte',
     [('pan_int', 60), jabugo(20), MATCHA_D]),
    ('Comida', 'Lentejas de casa + pechuga de pollo a la plancha',
     [('lentejas', 75, '~260 g de guiso (75 g en crudo)', 'Lentejas de casa (plato normal)'), ('pollo', 120), OIL],
     ['Calienta un plato normal de lentejas (unos 260 g), con solo 2 trocitos de chorizo.',
      'Pechuga en filetes con sal y pimienta en sartén con la cucharadita de aceite, 3–4 min por lado.',
      'Primero las lentejas y de segundo el pollo.']),
    ('Merienda', 'Skyr con kiwi, granola y crema de avellana',
     [SKY, ('kiwi', 75, '1 ud'), ('granola', 15), ('crema_ave', 10)]),
    ('Cena', 'Cena fuera (dime lo que tomes y lo apunto)', [FUERA]),
    )

# ---------------- Miércoles: keto
day('Miércoles', '23 dic', 'low',
    ('Desayuno', 'Huevo revuelto con jamón york + matcha latte',
     [('huevo', 55, '1 ud'), ('york', 30), MATCHA_A]),
    ('Comida', 'Hamburguesa de ternera Ametller sin pan con queso Cadí y brócoli',
     [('custom', [1.9, 22.3, 11.2, 0], 'Hamburguesa de ternera Ametller Origen', '1 ud (120 g)'), cadi(25), ('brocoli', 150), OIL],
     ['Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Hamburguesa con sal en sartén caliente con la cucharadita de aceite, 3–4 min por lado.',
      'Pon el queso encima el último minuto y tapa para que se funda.']),
    ('Merienda', 'Skyr con crema de avellana, nueces y arándanos',
     [SKY, ('crema_ave', 12), ('nueces', 20), ('arandanos', 30)]),
    ('Cena', 'Pollo al limón con alcachofas',
     [('pollo', 150), ('alcachofa', 150), OIL],
     ['Corazones de alcachofa partidos en dos a la airfryer a 200 °C con sal y la cucharadita de aceite, 10 min.',
      'Pechuga en dados con sal y pimienta en sartén, 5–6 min.',
      'Añade el zumo de medio limón, 1 min, y sirve con las alcachofas.']),
    )

# ---------------- Jueves 24: keto a mediodía, cena de Navidad
day('Jueves', '24 dic', 'low',
    ('Desayuno', 'Queso Cadí y jamón de Jabugo + matcha latte',
     [cadi(20), jabugo(20), MATCHA_A]),
    ('Comida', 'Lubina a la plancha con calabacín',
     [('lubina', 220), ('calabacin', 150), OIL],
     ['Calabacín en medias lunas con sal a la airfryer a 200 °C, 8 min.',
      'Lubina en lomos con sal, primero por la piel en sartén con la cucharadita de aceite, 3 min, y 1–2 min por el otro lado.',
      'Sirve con limón.']),
    ('Merienda', 'Skyr con crema de avellana, chía, nueces y arándanos',
     [SKY, ('crema_ave', 12), ('chia', 10), ('nueces', 15), ('arandanos', 30)]),
    ('Cena', 'Cena de Navidad (dime lo que tomes y lo apunto)', [FUERA]),
    )

# ---------------- Viernes 25: comida de Navidad, sin cena
day('Viernes', '25 dic', 'reg',
    ('Desayuno', 'Tostada integral con queso light + matcha latte',
     [('pan_int', 50), ('queso_l', 25, '1 loncha'), MATCHA_D]),
    ('Comida', 'Comida de Navidad (dime lo que tomes y lo apunto)', [FUERA]),
    )

# ---------------- Sábado: regular, canelones
day('Sábado', '26 dic', 'reg',
    ('Desayuno', 'Tostada integral con jamón york + matcha latte',
     [('pan_int', 60), ('york', 40), MATCHA_D]),
    ('Comida', 'Canelones',
     [('custom', [36, 24, 24, 1.5], 'Canelones de carne con bechamel', '3 ud')],
     ['Calienta los canelones en el horno a 180 °C, 12–15 min (o 3 min al microondas).',
      'Gratina 2 min al final si te gusta.']),
    ('Merienda', 'Skyr con kiwi, chía y crema de avellana',
     [SKY, ('kiwi', 75, '1 ud'), ('chia', 10), ('crema_ave', 10)]),
    ('Cena', 'Revuelto de setas y gambas',
     [('huevo', 110, '2 ud'), ('setas', 150), ('gambas', 100), OIL],
     ['Setas troceadas con sal en sartén con la cucharadita de aceite, 5 min.',
      'Añade las gambas peladas, 2 min.',
      'Echa los huevos batidos y remueve a fuego bajo hasta que cuajen, 1–2 min.']),
    )

# ---------------- Domingo: keto
day('Domingo', '27 dic', 'low',
    ('Desayuno', 'Jamón york con queso Cadí + matcha latte',
     [('york', 30), cadi(20), MATCHA_A]),
    ('Comida', 'Lomo de cerdo con champiñones salteados',
     [('lomo', 200), ('champis', 160, '8 champiñones medianos'), OIL],
     ['Lomo en filetes con sal y pimienta en sartén con la cucharadita de aceite, 2–3 min por lado. Sácalo.',
      'En la misma sartén, champiñones laminados con sal, 6–7 min.',
      'Sirve el lomo con los champiñones por encima.']),
    ('Merienda', 'Skyr con crema de avellana, chía, nueces y arándanos',
     [SKY, ('crema_ave', 12), ('chia', 10), ('nueces', 15), ('arandanos', 30)]),
    ('Cena', 'Dorada al horno con brócoli',
     [('dorada', 150), ('brocoli', 150), OIL],
     ['Horno a 200 °C. Brócoli en ramilletes con sal y la cucharadita de aceite en la bandeja, 8 min.',
      'Añade los lomos de dorada con sal y limón, 10 min más.',
      'Sirve con unas gotas de limón.']),
    )

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    write_week(os.path.join(root, 'data', 'wk52.json'), 'WK52', 'Menú WK52 · 21 al 27 de diciembre', DAYS)
