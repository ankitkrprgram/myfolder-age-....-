
import mysql.connector

# engine

conn = mysql.connector.connect(
    host = "localhost",
    port = 3306,
    username = "root",
    password = "Ankit@1222",
    database = "morning7"
)

cuer = conn.cursor()

cuer.execute("insert into stu_data values(100, '777772635')")
cuer.execute("insert into stu_data values(101, '9097397214')")
cuer.execute("insert into stu_data values(102, '28888888')")
cuer.execute("insert into stu_data values(103, '777772635')")

conn.commit()
