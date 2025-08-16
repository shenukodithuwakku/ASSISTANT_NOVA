import csv
import sqlite3

con = sqlite3.connect("Nova.db")
cursor = con.cursor()

#query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
#cursor.execute(query)

#query = "INSERT INTO sys_command VALUES (null,'chrome','C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe')"
#cursor.execute(query)

#conn.commit()

#query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(100), url VARCHAR(1000))"
#cursor.execute(query)

#query = "INSERT INTO web_command VALUES (null,'photoshop','https://www.adobe.com/')"
#cursor.execute(query)
#con.commit()

#cursor.execute('''CREATE TABLE IF NOT EXISTS contacts (id integer primary key, name VARCHAR(200), mobile_no VARCHAR(255), email VARCHAR(255) NULL)''')


#desired_columns_indices = [0, 18]

#with open('contacts.csv', 'r', encoding='utf-8') as csvfile:
    #csvreader = csv.reader(csvfile)
    #for row in csvreader:
        #if len(row) > max(desired_columns_indices):
            #selected_data = [row[i] for i in desired_columns_indices]
            #cursor.execute(
               # '''INSERT INTO contacts (id, name, mobile_no) VALUES (null, ?, ?);''',
               # tuple(selected_data)
           # )

#con.commit()
#con.close()

#query = "INSERT INTO contacts (name, mobile_no) VALUES (?, ?)"
#cursor.execute(query, ('dad', '071066030'))
#con.commit()

cursor.execute(
    "DELETE FROM web_command WHERE name = ?",
    ('whatsapp',)
)
con.commit()


