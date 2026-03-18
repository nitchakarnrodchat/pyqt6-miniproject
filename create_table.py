from connectdb import con

sql = ''' 
  create table phone(
  id integer primary key autoincrement,
  brand text not null,
  model text not null,
  storage integer not null,
  price integer not null);
'''

con.execute(sql)