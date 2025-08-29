import sqlite3 

operação = sqlite3.connect("ricardaofather.db")
cursor = operação.cursor()

cursor.execute("UPDATE funcionarios SET departamento = 'RH' WHERE snome = 'Athayde' ;")

operação.commit()



