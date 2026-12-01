class Articulo:
    def __init__(self, idArt, nombre, precioCompra, precioVenta, stocks, descripcion):
        self.articulo_id = idArt
        self.nombre = nombre
        self.__precioCompra = precioCompra
        self.precioVenta = precioVenta
        self.stocks = stocks
        self.descripcion = descripcion
