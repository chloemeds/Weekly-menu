"""Lista de la compra WK52 (21 a 27 dic) -> data/compra-wk52.json (ids estables, sin matcha ni aceite)."""
import json, os
A = ' Precio aproximado (no lo he comprobado en la web de Mercadona)'
G = [
 ('Fruta y verdura', [
  ('brocoli', 'Brócoli', '<em>300 g</em> · mié y dom', 0.7, 'Brócoli a granel, 2,30 €/kg'),
  ('judias', 'Judías verdes', '<em>150 g</em> · el lunes', 1.3, 'Judía verde redonda Hacendado ultracongelada, bolsa de 1 kg; si te quedan, no hace falta'),
  ('calabacin', 'Calabacín', '<em>1</em> (150 g) · el jueves', 0.25, 'Calabacín verde a granel, 1,40 €/kg'),
  ('champi', 'Champiñones', '<em>8 champiñones</em> (160 g) · el domingo', 1.56, 'Champiñones blancos, bandeja de 300 g'),
  ('setas', 'Setas', '<em>150 g</em> · el sábado', 2.0, 'Setas variadas, bandeja.' + A),
  ('alcachofa', 'Corazones de alcachofa', '<em>300 g</em> · lun y mié', 3.2, 'Corazones de alcachofa Hacendado ultracongelados.' + A),
  ('arandano', 'Arándanos', '<em>120 g</em>', 2.2, 'Arándanos, tarrina de 125 g.' + A),
  ('kiwi', 'Kiwi', '<em>2</em> · mar y sáb', 0.7, '2 kiwis verdes sueltos'),
  ('limon', 'Limón', '<em>2</em>', 0.72, '2 limones'),
 ]),
 ('Carne y pescado', [
  ('burgerame', 'Hamburguesa de ternera Ametller Origen', '<em>1</em> · el miércoles', 0, 'De Ametller Origen'),
  ('pollo', 'Pechuga de pollo', '<em>480 g</em> · lun, mar y mié', 5.5, 'Filetes pechuga de pollo, bandeja de unos 500 g.' + A),
  ('lomo', 'Lomo de cerdo en filetes', '<em>200 g</em> · el domingo', 3.0, 'Filetes de lomo de cerdo, bandeja pequeña.' + A),
  ('salmon', 'Salmón', '<em>125 g</em> · 1 lomo', 5.95, 'Lomos de salmón sin piel Hacendado congelados, 250 g (2 lomos)'),
  ('lubina', 'Lubina', '<em>1 en lomos</em> · unos 200 g limpios', 5.5, 'Lubina limpia, 1 pieza.' + A),
  ('dorada', 'Dorada', '<em>1 en lomos</em> · unos 150 g limpios', 4.5, 'Dorada limpia, 1 pieza (que te la abran en lomos).' + A),
  ('gambas', 'Gambas peladas', '<em>100 g</em> · el sábado', 3.0, 'Gambas peladas Hacendado ultracongeladas.' + A),
 ]),
 ('Huevos, charcutería y lácteos', [
  ('huevos', 'Huevos', '<em>3</em>', 1.8, 'Huevos grandes L, media docena'),
  ('york', 'Jamón york', '<em>100 g</em> · mié, sáb y dom', 2.0, 'Jamón cocido extra Hacendado finas lonchas, 200 g'),
  ('jabugo', 'Jamón de Jabugo', '<em>40 g</em> · el que tienes', 0, 'Ya lo tienes en casa'),
  ('queso', 'Queso en lonchas cremoso light Hacendado', '<em>1 loncha</em> · el viernes', 0, 'Ya lo tienes en casa'),
  ('cadi', 'Queso Cadí', '<em>unos 65 g</em> · el que tienes', 0, 'Ya lo tienes en casa'),
  ('mantequilla', 'Mantequilla', '<em>35 g</em>', 1.9, 'Mantequilla Hacendado, 250 g; si tienes, no hace falta'),
  ('leched', 'Leche desnatada', '<em>450 ml</em> · para el matcha', 0.81, 'Leche desnatada Hacendado, brick de 1 L'),
  ('almendra', 'Leche de almendras Ametller', '<em>600 ml</em> · para el matcha', 1.1, 'Bebida de almendras 0% azúcar Ametller, brick de 1 L'),
 ]),
 ('Despensa', [
  ('pan', 'Pan integral', '<em>170 g</em> · unas 4 rebanadas', 0.9, 'Pan de molde 100% integral Hacendado, 460 g'),
  ('lentejas', 'Lentejas de casa', '<em>1 plato</em> · el martes', 0, 'Las de la receta de casa'),
  ('canelones', 'Canelones', '<em>3</em> · el sábado', 0, 'Los de Navidad'),
  ('nueces', 'Nueces', '<em>62 g</em> · lun, mié, jue y dom', 0, 'Las que tienes; si no te llegan, nueces peladas Hacendado 200 g'),
  ('granola', 'Granola sin azúcar', '<em>15 g</em> · el martes', 0, 'La que tienes'),
  ('chia', 'Chía', '<em>40 g</em>', 0, 'La que tienes; si se te acaba, chía Hacendado 250 g'),
  ('cremaave', 'Crema de avellana y cacao Ametller', '<em>70 g</em> · la que tienes', 0, 'Ya la tienes en casa'),
 ]),
 ('Yogures', [
  ('kouk10', 'Koukakis griego 10%', '<em>1</em> · solo el lunes', 0, 'El que tienes en casa'),
  ('skyr', 'Skyr', '<em>750 g</em> · 150 g de martes a domingo (sin el viernes)', 0, 'El que tienes en casa; si no te llega, compra más'),
 ]),
]
out = {'week': 'WK52', 'title': 'Lista de la compra · WK52 · 21 al 27 dic',
       'note': 'Todo lo del menú WK52 (martes cena fuera, cena del 24 y comida del 25 de Navidad), sin matcha ni aceite. Precios de Mercadona (tienda de Madrid); los marcados como aproximados no los he podido comprobar. Marca lo que ya tienes en casa y te queda a la vista lo que falta.',
       'groups': [{'name': n, 'items': [{'id': i[0], 'name': i[1], 'qty': i[2], 'price': i[3], 'out': len(i) > 5 and i[5], 'buy': i[4]} for i in its]} for n, its in G]}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
json.dump(out, open(os.path.join(root, 'data', 'compra-wk52.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(round(sum(i['price'] for g in out['groups'] for i in g['items']), 2))
