class Product:
    def __init__(self, id=0, name="new product", buyprice=0, sellprice=0, weight=None, volume=None):
        self.id = id
        self.name = name
        self.buyprice = buyprice
        self.sellprice = sellprice
        self.weight = weight
        self.volume = volume

    def get_details(self):
        return {
            "id": self.id,
            "name": self.name,
            "buyprice": self.buyprice,
            "sellprice": self.sellprice,
            "weight": self.weight,
            "volume": self.volume
        }

    def apply_discount(self, discount_percentage):
        if 0 <= discount_percentage <= 100:
            discount_amount = (self.sellprice * discount_percentage) / 100
            self.sellprice -= discount_amount
        else:
            raise ValueError("Discount percentage must be between 0 and 100")
    
    def __str__(self):
        return f"Product(id={self.id}, name='{self.name}', buyprice={self.buyprice}, sellprice={self.sellprice}, weight={self.weight}, volume={self.volume})"
    
    def __repr__(self):
        return self.__str__()
    
    def __eq__(self, other):
        if isinstance(other, Product):
            return self.id == other.id
        return False
    
    def __hash__(self):
        return hash(self.id)
    
    def update_price(self, new_buyprice=None, new_sellprice=None):
        if new_buyprice is not None:
            self.buyprice = new_buyprice
        if new_sellprice is not None:
            self.sellprice = new_sellprice
    
    @classmethod
    def fromFile(cls, file_path):
        with open(file_path, 'r') as file:
            data = file.read().splitlines()
            id = int(data[0]) if data[0] else 0
            name = data[1] if len(data) > 1 else "new product"
            buyprice = float(data[2]) if len(data) > 2 and data[2] else 0
            sellprice = float(data[3]) if len(data) > 3 and data[3] else 0
            weight = float(data[4]) if len(data) > 4 and data[4] else None
            volume = float(data[5]) if len(data) > 5 and data[5] else None
            return cls(id, name, buyprice, sellprice, weight, volume)
    
    def toFile(self, file_path):
        with open(file_path, 'w') as file:
            file.write(f"{self.id}\n")
            file.write(f"{self.name}\n")
            file.write(f"{self.buyprice}\n")
            file.write(f"{self.sellprice}\n")
            file.write(f"{self.weight if self.weight is not None else ''}\n")
            file.write(f"{self.volume if self.volume is not None else ''}\n")
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "buyprice": self.buyprice,
            "sellprice": self.sellprice,
            "weight": self.weight,
            "volume": self.volume
        } 
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data.get("id", 0),
            name=data.get("name", "new product"),
            buyprice=data.get("buyprice", 0),
            sellprice=data.get("sellprice", 0),
            weight=data.get("weight"),
            volume=data.get("volume")
        )
    
    @classmethod
    def from_json(cls, json_str):
        import json
        data = json.loads(json_str)
        return cls.from_dict(data)
    
    def to_json(self):
        import json
        return json.dumps(self.to_dict())