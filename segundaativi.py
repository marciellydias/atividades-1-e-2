nome= input('digite seu nome')
senha=input('digite a sua senha')

with open ("frutas.txt","a") as arquivo:
    arquivo.write(nome+"\n"+senha)