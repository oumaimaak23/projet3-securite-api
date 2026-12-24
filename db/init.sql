CREATE TABLE users (
  username TEXT PRIMARY KEY,
  role TEXT NOT NULL CHECK (role IN ('client','employe','admin')));
CREATE TABLE orders (
  id SERIAL PRIMARY KEY,
  owner TEXT NOT NULL REFERENCES users(username),
  item TEXT NOT NULL,
  amount NUMERIC(10,2) NOT NULL CHECK (amount > 0));
CREATE TABLE payments (
  id SERIAL PRIMARY KEY,
  order_id INT NOT NULL REFERENCES orders(id),
  owner TEXT NOT NULL,
  amount NUMERIC(10,2) NOT NULL,
  status TEXT NOT NULL DEFAULT 'paid');
INSERT INTO users VALUES ('alice','client'),('bob','client'),('emma','employe'),('admin','admin');

INSERT INTO orders (owner,item,amount) VALUES ('alice','Clavier',250),('bob','Ecran',1800);
