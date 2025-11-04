soma = 0
cnt = 0
continuar = 0

while(continuar != 1):
    nota = float(input("Nota: "))
    if 0<=nota<=10:
        soma+=nota
        cnt += 1
        if cnt == 2:
            media = (soma)/2
            print(media)
            continuar = int(input("Continuar? [1 - Nao, 2 - Sim]: "))
            cnt = 0
            soma = 0

    else:
        print("invalido")
    
    