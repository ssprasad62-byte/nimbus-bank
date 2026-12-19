import sqlite3, os
p = os.path.join(os.path.dirname(__file__), "bank.db")
if os.path.exists(p): os.remove(p)
c = sqlite3.connect(p)
c.executescript("""
CREATE TABLE users(id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT);
CREATE TABLE accounts(id INTEGER PRIMARY KEY, user_id INT, type TEXT, balance REAL);
CREATE TABLE news(id INTEGER PRIMARY KEY, title TEXT, body TEXT);
CREATE TABLE feedback(id INTEGER PRIMARY KEY, name TEXT, message TEXT);
INSERT INTO users VALUES(1,'admin','admin123','admin'),(2,'alice','password1','user'),(3,'bob','letmein','user');
INSERT INTO accounts VALUES(1001,2,'Checking',5200.50),(1002,2,'Savings',12000),(1003,3,'Checking',830.25),(1004,1,'Treasury',999999);
INSERT INTO news VALUES(1,'New savings rates','Earn more on every deposit.'),(2,'Mobile app launch','Bank on the go with Nimbus.'),(3,'Scheduled maintenance','Online banking will be offline Sunday.');
""")
c.commit()
open(os.path.join(os.path.dirname(__file__), "static/docs/statement.txt"), "w").write("Sample account statement\n")
