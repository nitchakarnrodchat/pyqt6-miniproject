from connectdb import con,cur
from models import Phone

def insert(phone: Phone):
    sql = 'insert into phone(brand,model,storage,price)values(?,?,?,?)'
    rs = con.execute(sql,  (phone.brand,phone.model,phone.storage,phone.price))
    row = rs.rowcount
    if row>0:
        con.commit()
        return row
    else:
        return 0
    
def update(phone: Phone):
    sql = 'update phone set price=? where id=?'
    rs = con.execute(sql,  (phone.price,phone.id))
    row = rs.rowcount
    if row>0:
        con.commit()
        return row
    else:
        return 0
    
def delete(id: int):
    sql = 'delete from phone where id = ? '
    rs = con.execute(sql, (id, ))
    row = rs.rowcount
    if row>0:
        con.commit()
        return row
    else:
        return 0
    
def select():
    sql = 'select * from phone'
    rs = con.execute(sql)
    phones = rs.fetchall()
    if phones:
        data = []
        for phone in phones:
            id,brand,model,storage,price = phone
            data.append(Phone(id=id, brand=brand, model=model, storage=storage, price=price))
        return data
    else:
        return []
    
def select_by_brand(brand_name : str):
    sql = 'select * from phone where brand like ? or model like ? '
    rs = con.execute(sql, ('%' + brand_name + '%', '%' + brand_name + '%',))
    phones = rs.fetchall()
    if phones:
        data = []
        for phone in phones:
            id,brand,model,storage,price = phone
            data.append(Phone(id=id, brand=brand, model=model, storage=storage, price=price))
        return data
    else:
        return []
        