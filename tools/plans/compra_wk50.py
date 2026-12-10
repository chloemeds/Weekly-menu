"""Lista de la compra WK50 (7 a 13 dic) -> data/compra-wk50.json (ids estables, sin matcha ni aceite)."""
import json, os
A = ' Precio aproximado (no lo he comprobado en la web de Mercadona)'
G = [
 ('Fruta y verdura', [
  ('brocoli', 'Brócoli', '<em>600 g</em> · 2–3 pequeños', 1.4, 'Brócoli a granel, 2,30 €/kg'),
  ('judias', 'Judías verdes', '<em>450 g</em>', 1.3, 'Judía verde redonda Hacendado ultracongelada, bolsa de 1 kg'),
  ('calabacin', 'Calabacín', '<em>250 g</em> · unos 2', 0.35, 'Calabacín verde a granel, 1,40 €/kg'),
  ('champi', 'Champiñones', '<em>8 champiñones</em> (160 g)', 1.56, 'Champiñones blancos, bandeja de 300 g'),
  ('setas', 'Setas', '<em>150 g</em>', 2.2, 'Setas de cardo u ostra, bandeja.' + A),
  ('alcachofa', 'Corazones de alcachofa', '<em>150 g</em>', 2.4, 'Corazones de alcachofa Hacendado ultracongelados o en tarro.' + A),
  ('boniato', 'Boniato', '<em>1 mediano</em> (220 g)', 0.55, 'Boniato a granel.' + A, True),
  ('aguacate', 'Aguacate', '<em>1</em> · medio el martes y medio el jueves', 1.0, 'Aguacate suelto.' + A),
  ('arandano', 'Arándanos', '<em>90 g</em>', 2.2, 'Arándanos, tarrina de 125 g.' + A),
  ('platano', 'Plátano', '<em>1 pequeño</em>', 0.3, 'Plátano de Canarias suelto.' + A),
  ('kiwi', 'Kiwi', '<em>4</em>', 1.4, '4 kiwis verdes sueltos'),
  ('limon', 'Limón', '<em>2</em>', 0.72, '2 limones'),
 ]),
 ('Carne y pescado', [
  ('burger', 'Burger Angus Miguel Vergara', '<em>1</em>', 0, 'Ya no te queda: el jueves comes pollo', True),
  ('pollo', 'Pechuga de pollo', '<em>300 g</em>', 4.5, 'Filetes pechuga de pollo, bandeja de unos 400 g.' + A),
  ('pavo', 'Filetes de pechuga de pavo', '<em>120 g</em>', 2.5, 'Filetes de pechuga de pavo, bandeja pequeña.' + A),
  ('lomo', 'Lomo de cerdo en filetes', '<em>140 g</em>', 3.5, 'Filetes de lomo de cerdo, bandeja pequeña.' + A, True),
  ('salmon', 'Salmón', '<em>2 lomos</em> · jueves y sábado', 5.95, 'Lomos de salmón sin piel Hacendado congelados, 250 g (2 lomos)'),
  ('dorada', 'Dorada', '<em>1 en lomos</em> · unos 120 g limpios', 4.5, 'Dorada limpia, 1 pieza (que te la abran en lomos).' + A),
  ('lubina', 'Lubina', '<em>1 en lomos</em> · unos 130 g limpios', 5.5, 'Lubina limpia, 1 pieza.' + A),
  ('gambas', 'Gambas peladas', '<em>210 g</em>', 4.5, 'Gamba pelada Hacendado ultracongelada.' + A),
  ('calamar', 'Calamar', '<em>160 g</em>', 3.5, 'Calamar limpio en anillas o tiras, fresco o ultracongelado.' + A),
 ]),
 ('Huevos, charcutería y lácteos', [
  ('huevos', 'Huevos', '<em>3</em>', 1.8, 'Huevos grandes L, media docena'),
  ('york', 'Jamón york', '<em>60 g</em>', 2.0, 'Jamón cocido extra Hacendado finas lonchas, 200 g'),
  ('pavol', 'Pechuga de pavo en lonchas', '<em>100 g</em>', 1.9, 'Pechuga de pavo en finas lonchas Hacendado.' + A),
  ('serrano', 'Jamón serrano', '<em>50 g</em>', 2.5, 'Jamón serrano en lonchas, sobre pequeño.' + A),
  ('queso', 'Queso en lonchas cremoso light Hacendado', '<em>3 lonchas</em>', 2.9, 'Queso lonchas cremoso light Hacendado, 300 g (12 lonchas)'),
  ('cadi', 'Queso Cadí', '<em>unos 50 g</em> · el que tienes', 0, 'Ya lo tienes en casa'),
  ('leched', 'Leche desnatada', '<em>750 ml</em> · para el matcha', 0.81, 'Leche desnatada Hacendado, brick de 1 L'),
  ('almendra', 'Bebida de almendra sin azúcar', '<em>300 ml</em> · para el matcha', 1.1, 'Bebida de almendras 0% azúcar Hacendado, brick de 1 L'),
 ]),
 ('Despensa', [
  ('pan', 'Pan integral', '<em>255 g</em> · 6 rebanadas', 0.9, 'Pan de molde 100% integral Hacendado, 460 g'),
  ('arroz', 'Arroz blanco', '<em>70 g en crudo</em> · 210 g cocido (el lunes, tu vasito Nomen)', 1.2, 'Arroz largo Hacendado, 1 kg'),
  ('pasta', 'Pasta', '<em>80 g</em>', 0.9, 'Macarrones o espaguetis Hacendado, 500 g.' + A),
  ('lentejas', 'Lentejas de casa', '<em>2 platos</em> · miércoles y domingo', 0, 'Las de la receta de casa'),
  ('granola', 'Granola sin azúcar', '<em>14 g</em> · ya la tienes', 0, 'Muesli Crunchy Hacendado sin azúcares añadidos, 500 g'),
  ('chia', 'Chía', '<em>50 g</em> · la que tienes', 0, 'Semillas de chía; si no te queda, Hacendado 250 g.' + A),
  ('cremaave', 'Crema de avellana y cacao Ametller', '<em>20 g</em> · la que tienes', 0, 'Ya la tienes en casa'),
  ('soja', 'Salsa de soja', '<em>1 cucharadita</em> · la que tienes', 0, 'Ya la tienes en casa'),
 ]),
 ('Yogures', [
  ('fage5', 'Fage 5%', '<em>1 de 150 g</em> · el martes', 0, 'Ya no te queda', True),
  ('kouk0', 'Koukakis 0%', '<em>4 de 150 g</em> · mié, vie, sáb y dom', 0, 'Koukakis griego 0%, tarrina de 150 g.' + A),
  ('danonegr', 'Danone griego natural', '<em>150 g</em> · el jueves', 0, 'Ya lo tienes en casa'),
 ]),
]
out = {'week': 'WK50', 'title': 'Lista de la compra · WK50 · 7 al 13 dic',
       'note': 'Todo lo del menú WK50, sin matcha ni aceite. Precios de Mercadona (tienda de Madrid); los marcados como aproximados no los he podido comprobar. Marca lo que ya tienes en casa y te queda a la vista lo que falta.',
       'groups': [{'name': n, 'items': [{'id': i[0], 'name': i[1], 'qty': i[2], 'price': i[3], 'out': len(i) > 5 and i[5], 'buy': i[4]} for i in its]} for n, its in G]}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
json.dump(out, open(os.path.join(root, 'data', 'compra-wk50.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(round(sum(i['price'] for g in out['groups'] for i in g['items']), 2))
