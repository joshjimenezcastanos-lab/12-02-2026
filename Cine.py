print("Hola brochacho, para entrar al cine debes primero ingresar tu edad debido a que tenemos restricciones")
edad=int(input("Escriba su edad"))
if edad>12:
    print("Serian $5 brou")
elif edad>=12 and edad<=55:
    print("Serian $10")
else:
    print("tiene que pagar $7")