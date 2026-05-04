# Descricion 
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///productos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Definición del modelo Product
class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f'<Product (name={self.name}, price={self.price}, stock={self.stock})>'


# Función para iniciar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print('Base de datos creada exitosamente')

#----------------------------------------------------------------

# OPETACIONES CRUD
# 1. Crear (Create) → insertar PRODUCTOS
def insert_products():
    with app.app_context():
    # creamos un objeto a partir del modelo
    # instanciamos objeto tipo producto
        product1 = Product(name='Smartphone', price=1800, stock=100)
        product2 = Product(name='Laptop', price=4500, stock=50)
        product3 = Product(name='Tablet', price=2500, stock=25)
    # Adicion de  objetos (registros en la tabla)
        db.session.add(product1)
        db.session.add(product2)
        db.session.add(product3)
    # Consolida los cambios en la base de datos
        db.session.commit()
        print('======PRODUCTOS INSERTADOS EXITOSAMENTE=======') 


# 2. Leer (Read) → consultar productos
def read_products():
    with app.app_context():
        products = Product.query.all()
        print("==========LISTA DE PRODUCTOS==========")
        for item in products:
            print(item)
        # consultas que cumplen cierta condicion
        filtrados = Product.query.filter(Product.price > 2000).all()
        print("=======PRODUCTOS FILTRADOS:=======")
        for item in filtrados:
            print(item)
        # consulta  de un solo producto
        print("======OBTENER UN SOLO PRODUCTO:=======")
        product = Product.query.filter_by(id=1).first()
        if product:
            print("======PRODUCTO ENCONTRADO:=======")
            print(product)
        else:
            print("======PRODUCTO NO ENCONTRADO:=======")

# 3. Buscar uno (Read) -> por id o nombre
def search_product():
    with app.app_context():
        opcion = input("BUSCAR POR (1) ID O (2) NOMBRE:")
        if opcion == "1":
            id_buscar = int(input("INGRESE EL ID: "))
            product = Product.query.filter_by(id=id_buscar).first()
        elif opcion == "2":
            nombre_buscar = input("INGRESE EL NOMBRE: ")
            product = Product.query.filter_by(name=nombre_buscar).first()
        else:
            print("=====OPCION INVALIDA=======")
            return
        if product:
            print("====== PRODUCTO ENCONTRADO ======")
            print(product)
        else:
            print("====== PRODUCTO NO ENCONTRADO ======")

# 4. Actualizar (Update) → modificar PRODUCTO
def update_product():
    with app.app_context():
        print("\nACTUALIZACION DE PRODUCTO:")
        product = Product.query.filter_by(id=2).first()
        if product:
            product.name = "Laptop HP VICTUS"
            product.price = 6500
            product.stock = 100
            # consolidar los cambios en la base de datos
            db.session.commit()
            print("PRODUCTO ACTUALIZADO:", product)
        else:
            print("PRODUCTO NO ENCONTRADO")
      
# 5. Eliminar (Delete) → borrar PRODUCTO
def  delete_product():
    with app.app_context():
        print("\nELIMINACION DE REGISTROS:")
        product = Product.query.filter_by(id=3).first()
        if product:
            db.session.delete(product)
            # consolida los cambios en la base de datos
            db.session.commit()
            print('PRODUCTO ELIMINADO EXITOSAMENTE')
        else:
            print('PRODUCTO NO ENCONTRADO')      


if __name__ == "__main__":
    init_db()
    #insert_products()
    #read_products()
    #search_product()
    #update_product()
    delete_product()

