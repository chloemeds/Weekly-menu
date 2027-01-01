"""Lista de la compra WK53 (1 a 3 ene) -> data/compra-wk53.json (ids estables, sin matcha ni aceite)."""
import json, os
A = ' Precio aproximado (no lo he comprobado en la web de Mercadona)'
G = [
 ('Fruta y verdura', [
  ('brocoli', 'Brócoli', '<em>300 g</em> · vie y dom', 0.7, 'Brócoli a granel, 2,30 €/kg'),
  ('judias', 'Judías verdes', '<em>150 g</em> · el sábado', 1.3, 'Judía verde redonda Hacendado ultracongelada, bolsa de 1 kg'),
  ('calabacin', 'Calabacín', '<em>1</em> (150 g) · el sábado', 0.25, 'Calabacín verde a granel, 1,40 €/kg'),
  ('alcachofa', 'Corazones de alcachofa', '<em>150 g</em> · el domingo', 3.2, 'Corazones de alcachofa Hacendado ultracongelados.' + A),
  ('patata', 'Patata', '<em>250 g</em> · 2 medianas', 0.48, 'Patata a granel, 1,90 €/kg'),
  ('aguacate', 'Aguacate', '<em>1</em> · sáb y dom', 1.0, 'Aguacate suelto.' + A),
  ('arandano', 'Arándanos', '<em>60 g</em>', 2.2, 'Arándanos, tarrina de 125 g.' + A),
  ('kiwi', 'Kiwi', '<em>1</em> · el sábado', 0.35, 'Kiwi verde suelto'),
  ('limon', 'Limón', '<em>2</em>', 0.72, '2 limones'),
 ]),
 ('Carne y pescado', [
  ('pollo', 'Pechuga de pollo', '<em>260 g</em> · sáb y dom', 3.2, 'Filetes pechuga de pollo, bandeja pequeña.' + A),
  ('lomo', 'Lomo de cerdo en filetes', '<em>120 g</em> · el domingo', 2.0, 'Filetes de lomo de cerdo, bandeja pequeña.' + A),
  ('salmon', 'Salmón', '<em>130 g</em> · 1 lomo', 5.95, 'Lomos de salmón sin piel Hacendado congelados, 250 g (2 lomos)'),
  ('dorada', 'Dorada', '<em>1 en lomos</em> · unos 150 g limpios', 4.5, 'Dorada limpia, 1 pieza (que te la abran en lomos).' + A),
 ]),
 ('Huevos, charcutería y lácteos', [
  ('huevos', 'Huevos', '<em>1</em> · el domingo', 0, 'Los que tienes'),
  ('york', 'Jamón york', '<em>30 g</em> · el sábado', 0, 'El que tienes'),
  ('leched', 'Leche desnatada', '<em>300 ml</em> · para el matcha', 0, 'La que tienes'),
 ]),
 ('Despensa', [
  ('pan', 'Pan integral', '<em>120 g</em> · unas 3 rebanadas', 0.9, 'Pan de molde 100% integral Hacendado, 460 g'),
  ('nomen', 'Arroz redondo Nomen (vasito)', '<em>1</em> · el sábado', 0, 'Ya lo tienes en casa'),
  ('granola', 'Granola sin azúcar', '<em>30 g</em>', 0, 'La que tienes'),
  ('nueces', 'Nueces', '<em>10 g</em> · el domingo', 0, 'Las que tienes'),
  ('chia', 'Chía', '<em>30 g</em>', 0, 'La que tienes'),
  ('cremaave', 'Crema de avellana y cacao Ametller', '<em>20 g</em> · la que tienes', 0, 'Ya la tienes en casa'),
 ]),
 ('Yogures', [
  ('skyr', 'Skyr o yogur griego', '<em>3</em> · 150 g cada merienda', 0, 'El que tengas en casa'),
 ]),
]
out = {'week': 'WK53', 'title': 'Lista de la compra · WK53 · 1 al 3 ene',
       'note': 'Lo que falta para la cena del viernes y el fin de semana, sin matcha ni aceite. Precios de Mercadona (tienda de Madrid); los marcados como aproximados no los he podido comprobar. Marca lo que ya tienes en casa y te queda a la vista lo que falta.',
       'groups': [{'name': n, 'items': [{'id': i[0], 'name': i[1], 'qty': i[2], 'price': i[3], 'out': len(i) > 5 and i[5], 'buy': i[4]} for i in its]} for n, its in G]}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
json.dump(out, open(os.path.join(root, 'data', 'compra-wk53.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(round(sum(i['price'] for g in out['groups'] for i in g['items']), 2))
