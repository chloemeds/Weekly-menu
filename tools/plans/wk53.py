"""Menú WK53 (1 a 3 ene 2027, de viernes a domingo). python3 tools/plans/wk53.py -> data/wk53.json
Días regulares. Viernes 1 festivo: desayuno y comida tomados (galets con pilota Ametller). Sin mantequilla."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from menu import build_day, write_week  # noqa: E402

OIL = ('aceite', 5)
DAYS = []


def day(name, date, tipo, *meals):
    DAYS.append(build_day(name, date, tipo, [dict(zip(('meal', 'dish', 'items', 'recipe'), m)) for m in meals]))


MATCHA_D = ('leche_d', 150, '', 'Matcha con leche desnatada')
SKY = ('skyr', 150, '150 g', 'Skyr (o el yogur griego que tengas)')
NOMEN = ('custom', [58.6, 4.6, 4.25, 0.6], 'Arroz redondo Nomen (vasito microondas)', '1 vasito (125 g)')

# ---------------- Viernes 1: festivo, regular
day('Viernes', '1 ene', 'reg',
    ('Desayuno', 'Jamón york y queso light + matcha latte con miel (tomado)',
     [('york', 15), ('queso_l', 12.5, '½ loncha'), MATCHA_D, ('custom', [4, 0, 0, 0], 'Miel', '1 cucharadita pequeña')]),
    ('Comida', 'Galets con pilota y caldo + kiwi de postre (tomado)',
     [('custom', [33, 27, 14, 1.5], 'Galets con pilota Ametller', '½ bandeja (150 g)'),
      ('custom', [1, 2, 1, 0], 'Caldo', '1 plato (300 ml)'), ('kiwi', 75, '1 ud')],
     ['Calienta el caldo y cuece los galets con la pilota unos 10 min.']),
    ('Merienda', 'Skyr con arándanos, granola y crema de avellana',
     [SKY, ('arandanos', 30), ('granola', 15), ('crema_ave', 10), ('chia', 10)]),
    ('Cena', 'Salmón a la plancha con limón y brócoli',
     [('salmon', 130), ('brocoli', 150), OIL],
     ['Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Salmón con sal en sartén caliente con la cucharadita de aceite, por la piel 4 min y 2 min por el otro lado.',
      'Sirve con zumo de limón.']),
    )

# ---------------- Sábado 2: regular
day('Sábado', '2 ene', 'reg',
    ('Desayuno', 'Matcha latte con miel y nueces (tomado)',
     [('leche_a', 75, '', 'Matcha con bebida de almendra (mitad)'), ('leche_d', 75, '', 'Leche desnatada (mitad, en el matcha)'),
      ('custom', [4, 0, 0, 0], 'Miel', '1 cucharadita'), ('nueces', 8, '2 nueces (8 g)')]),
    ('Comida', 'Pechuga de pollo a la plancha con ñoquis y judías verdes',
     [('pollo', 170), ('gnocchi', 65, '10 ñoquis'), ('judias', 150), OIL],
     ['Judías verdes al vapor en el microondas, bol tapado con 2 cdas de agua, 6 min.',
      'Ñoquis en agua hirviendo con sal hasta que floten, 2–3 min; escúrrelos.',
      'Pechuga en filetes con sal y pimienta en sartén caliente con la cucharadita de aceite, 3–4 min por lado, y saltea los ñoquis 1 min en la misma sartén.']),
    ('Merienda', 'Koukakis 10% con kiwi y crema de avellana',
     [('koukakis', 150, '150 g', 'Yogur griego Koukakis 10%'), ('kiwi', 75, '1 ud'), ('crema_ave', 10)]),
    ('Cena', 'Dorada al horno con calabacín y aguacate',
     [('dorada', 150), ('calabacin', 150), ('aguacate', 40), OIL],
     ['Horno a 200 °C. Calabacín en medias lunas con sal y la cucharadita de aceite en la bandeja, 8 min.',
      'Añade los lomos de dorada con sal y limón, 10 min más.',
      'Sirve con unas gotas de limón.']),
    )

# ---------------- Domingo 3: regular
day('Domingo', '3 ene', 'reg',
    ('Desayuno', 'Tostada integral con huevo revuelto + matcha latte',
     [('pan_int', 60), ('huevo', 55, '1 ud'), MATCHA_D]),
    ('Comida', 'Lomo a la plancha con patatas en airfryer y brócoli',
     [('lomo', 120), ('patata', 250), ('brocoli', 150), OIL],
     ['Patatas en gajos con sal y pimentón a la airfryer a 200 °C, 15 min, removiendo a mitad.',
      'Brócoli en ramilletes al vapor en el microondas, bol tapado con 2 cdas de agua, 4–5 min.',
      'Lomo en filetes con sal y pimienta en sartén con la cucharadita de aceite, 2–3 min por lado.']),
    ('Merienda', 'Skyr con arándanos, granola, chía y nueces',
     [SKY, ('arandanos', 30), ('granola', 15), ('chia', 10), ('nueces', 10)]),
    ('Cena', 'Pollo al limón con alcachofas y aguacate',
     [('pollo', 110), ('alcachofa', 150), ('aguacate', 50), OIL],
     ['Corazones de alcachofa partidos en dos a la airfryer a 200 °C con sal, 10 min.',
      'Pechuga en dados con sal y pimienta en sartén con la cucharadita de aceite, 5–6 min.',
      'Añade el zumo de medio limón, 1 min, y sirve con las alcachofas.']),
    )

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    write_week(os.path.join(root, 'data', 'wk53.json'), 'WK53', 'Menú WK53 · 1 al 3 de enero', DAYS)
