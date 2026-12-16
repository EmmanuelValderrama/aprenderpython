
#open(nombre, modo)

#letura R
#escritura Q
#crea un archivo nuevo x

     # f = open("archivo.txt","r")
        # print(f.readline)
        # f.close()
        #una forma mejor es
try:
   
     with open("archivo.txt","r",encoding="utf-8") as f:
         print(f.readline())
         print(f.readline())
except FileNotFoundError:
     open("archivo.txt","x")
     print("no se ha encontrado el archivo")



try:
     with open("archivo.txt","a") as f:
         f.write("\n")
         f.write("hoola mundo desde writ")
     with open("archivo.txt","r",encoding="utf-8") as f:
         print(f.read())
except FileNotFoundError:
     print("no se ha encontrado el archivo")