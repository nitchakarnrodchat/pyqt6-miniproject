class Phone:
    def __init__(
        self,
        id : int,
        brand : str,
        model : str,
        storage : int,
        price : int):
     self.id = id
     self.brand = brand
     self.model = model
     self.storage = storage
     self.price = price 

def __repr__(self):
   return f'<Phone: {self.model}>'