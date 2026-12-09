"""
class Position:
  def __init__(self, count, price):
    self.count = count
    self.price = price
  
  def total(self):
    return self.count * self.price
  # статический метод - не зависит от объекта
  
  def print_name():
    print("Это класс позиции в чеке")
    # т.к. статические методы не зависят от объектов, они вызываются напрямую через класс
Position.print_name()
# создание объекта - вызов имени класса как функции
# под капотом python вызывает init
capuccino = Position(3, 180)
# self python автоматически берет как ссылку на переменную capuccino
cap_total = capuccino.total()
print(f"Капуччино: {capuccino.count} шт. по {capuccino.price} Р = {cap_total} Р")"""

a = input("введите название наушников: ")
b = input("введите цвет: ")

sku = 40512
price = 2990

print(f"Товар: {a} (артикул {sku})")
print(f"Цвет: {b}, цена: {price} руб.")