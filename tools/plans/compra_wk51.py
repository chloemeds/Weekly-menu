"""Lista de la compra WK51 (7 a 13 dic) -> data/compra-wk51.json (ids estables, sin matcha ni aceite)."""
import json, os
A = ' Precio aproximado (no lo he comprobado en la web de Mercadona)'
G = [
 ('Fruta y verdura', [
  ('brocoli', 'Brócoli', '<em>450 g</em> · 2 pequeños', 1.05, 'Brócoli a granel, 2,30 €/kg'),
  ('judias', 'Judías verdes', '<em>600 g</em>', 1.3, 'Judía verde redonda Hacendado ultracongelada, bolsa de 1 kg'),
  ('calabacin', 'Calabacín', '<em>300 g</em> · unos 2 (martes y miércoles)', 0.42, 'Calabacín verde a granel, 1,40 €/kg'),
  ('champi', 'Champiñones', '<em>22 champiñones</em> (440 g) · mié, jue y sáb', 3.12, 'Champiñones blancos, 2 bandejas de 300 g'),
  ('alcachofa', 'Corazones de alcachofa', '<em>150 g</em> · el sábado', 3.2, 'Corazones de alcachofa Hacendado ultracongelados o en tarro.' + A),
  ('patata', 'Patata', '<em>250 g</em> · 2 medianas', 0.48, 'Patata a granel, 1,90 €/kg'),
  ('boniato', 'Boniato', '<em>1 mediano</em> (180 g)', 0.55, 'Boniato a granel.' + A),
  ('aguacate', 'Aguacate', '<em>2</em> · mar, mié, jue y dom', 2.0, 'Aguacate suelto.' + A),
  ('arandano', 'Arándanos', '<em>130 g</em>', 2.2, 'Arándanos, tarrina de 125 g.' + A),
  ('platano', 'Plátano', '<em>1 pequeño</em> · el domingo', 0.3, 'Plátano de Canarias suelto.' + A),
  ('kiwi', 'Kiwi', '<em>2</em>', 0.7, '2 kiwis verdes sueltos'),
  ('limon', 'Limón', '<em>2</em>', 0.72, '2 limones'),
 ]),
 ('Carne y pescado', [
  ('burgerame', 'Hamburguesa de ternera Ametller Origen', '<em>1</em>', 0, 'De Ametller Origen', True),
  ('pollo', 'Pechuga de pollo', '<em>380 g</em>', 4.5, 'Filetes pechuga de pollo, bandeja de unos 400 g.' + A),
  ('pavo', 'Filetes de pechuga de pavo', '<em>130 g</em>', 2.5, 'Filetes de pechuga de pavo, bandeja pequeña.' + A),
  ('lomo', 'Lomo de cerdo en filetes', '<em>230 g</em> · mié y vie', 6.5, 'Filetes de lomo de cerdo, bandeja pequeña.' + A),
  ('solomillo', 'Solomillo de cerdo', '<em>150 g</em>', 3.0, 'Solomillo de cerdo, 1 pieza pequeña.' + A),
  ('salmon', 'Salmón', '<em>160 g</em> · 1 lomo grande', 5.95, 'Lomos de salmón sin piel Hacendado congelados, 250 g (2 lomos)'),
  ('dorada', 'Dorada', '<em>1 en lomos</em> · unos 140 g limpios', 4.5, 'Dorada limpia, 1 pieza (que te la abran en lomos).' + A),
  ('lubina', 'Lubina', '<em>1 en lomos</em> · unos 160 g limpios', 5.5, 'Lubina limpia, 1 pieza.' + A),
  ('merluza', 'Merluza', '<em>120 g</em>', 4.5, 'Filetes de merluza Hacendado ultracongelados.' + A),
  ('gambas', 'Gambas peladas', '<em>0</em>', 0, 'Ya no hacen falta: el miércoles comes lomo con ñoquis', True),
 ]),
 ('Huevos, charcutería y lácteos', [
  ('huevos', 'Huevos', '<em>4</em>', 1.8, 'Huevos grandes L, media docena'),
  ('york', 'Jamón york', '<em>90 g</em>', 2.0, 'Jamón cocido extra Hacendado finas lonchas, 200 g'),
  ('pavol', 'Pechuga de pavo en lonchas', '<em>120 g</em>', 1.9, 'Pechuga de pavo en finas lonchas Hacendado.' + A),
  ('jabugo', 'Jamón de Jabugo', '<em>40 g</em> · el que tienes', 0, 'Ya lo tienes en casa'),
  ('queso', 'Queso en lonchas cremoso light Hacendado', '<em>2 lonchas</em>', 2.9, 'Queso lonchas cremoso light Hacendado, 300 g (12 lonchas)'),
  ('cadi', 'Queso Cadí', '<em>unos 45 g</em> · el que tienes', 0, 'Ya lo tienes en casa'),
  ('leched', 'Leche desnatada', '<em>750 ml</em> · para el matcha', 0.81, 'Leche desnatada Hacendado, brick de 1 L'),
  ('almendra', 'Leche de almendras Ametller', '<em>400 ml</em> · matcha y merienda del miércoles', 1.1, 'Bebida de almendras 0% azúcar Hacendado, brick de 1 L'),
 ]),
 ('Despensa', [
  ('pan', 'Pan integral', '<em>325 g</em> · unas 7 rebanadas', 0.9, 'Pan de molde 100% integral Hacendado, 460 g'),
  ('nomen', 'Arroz redondo Nomen (vasito)', '<em>1</em> · el lunes', 0, 'Ya lo tienes en casa'),
  ('pasta', 'Pasta', '<em>0</em>', 0, 'Ya no hace falta', True),
  ('gnocchi', 'Ñoquis de patata', '<em>26 ñoquis</em> (170 g) · el miércoles', 1.6, 'Ñoquis de patata Hacendado, 500 g. Precio aproximado'),
  ('tortillas', 'Tortillas de trigo integrales', '<em>3</em> · para las quesadillas', 1.6, 'Tortillas de trigo integrales Hacendado, paquete de 8.' + A),
  ('avena', 'Copos de avena', '<em>30 g</em> · para la merienda del miércoles', 1.1, 'Copos de avena Hacendado, 500 g'),
  ('granola', 'Granola sin azúcar', '<em>25 g</em>', 1.9, 'Muesli Crunchy Hacendado sin azúcares añadidos, 500 g'),
  ('nueces', 'Nueces', '<em>2 ud</em> (8 g) · el jueves', 0, 'Las que tienes'),
  ('chia', 'Chía', '<em>80 g</em>', 1.5, 'Semillas de chía Hacendado, 250 g; si te queda, no hace falta'),
  ('cremaave', 'Crema de avellana y cacao Ametller', '<em>40 g</em> · la que tienes', 0, 'Ya la tienes en casa'),
 ]),
 ('Yogures', [
  ('fage5', 'Fage 5%', '<em>0</em>', 0, 'Ya no hace falta: usas Danone griego', True),
  ('danonegr', 'Danone griego natural', '<em>750 g</em> · 150 g mar, jue, vie, sáb y dom', 0, 'El que tienes en casa; si no te llega, compra más', True),
 ]),
]
out = {'week': 'WK51', 'title': 'Lista de la compra · WK51 · 14 al 20 dic',
       'note': 'Todo lo del menú WK51 (el viernes cenas fuera), sin matcha ni aceite. Precios de Mercadona (tienda de Madrid); los marcados como aproximados no los he podido comprobar. Marca lo que ya tienes en casa y te queda a la vista lo que falta.',
       'groups': [{'name': n, 'items': [{'id': i[0], 'name': i[1], 'qty': i[2], 'price': i[3], 'out': len(i) > 5 and i[5], 'buy': i[4]} for i in its]} for n, its in G]}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
json.dump(out, open(os.path.join(root, 'data', 'compra-wk51.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(round(sum(i['price'] for g in out['groups'] for i in g['items']), 2))
