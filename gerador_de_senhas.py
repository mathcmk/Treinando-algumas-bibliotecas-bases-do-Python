import random 
import string 
import time

senhas = []

print("GERADOR DE SENHAS...")
time.sleep(2)

while True:
    print(
        '\t\t  Gerador de senhas\t\t\n'
        '\t\t[1] Criar senha\t\t\n'
        '\t\t[2] Visualizar senhas\t\t\n'
        '\t\t[3] Sair\t\t\n'
    )
    
    try:
        opcao = int(input("Escolha uma opção: "))
        
        if(opcao < 1 or opcao > 3):
            print('Escolha uma opção válida entre 1 e 3')
            time.sleep(2)
            continue 

        match opcao:
            case 1:
                ultimas_senhas = []
                quantidade_senhas = int(input('Quantas senhas deseja criar: '))

                tamanho_da_senha =  int(input('Quantos caracteres terá a senha: '))
                time.sleep(2)

                for i in range(quantidade_senhas):                   
                    
                    def gerar_senha():

                        caracteres = string.ascii_letters + string.punctuation + string.digits
                        senha = []

                        for i in range(tamanho_da_senha):
                            novo_caractere = random.choice(caracteres)
                            senha.append(novo_caractere)

                        return ''.join(senha)
                    
                    salvo = gerar_senha()
                    senhas.append(salvo)
                    ultimas_senhas.append(salvo)

                for s in ultimas_senhas:
                    print('Senha gerada: '+s)
                    
                ultimas_senhas  = []

            case 2:
                print("Senhas geradas:")
                for s in senhas:
                    print(s)

            case 3:
                print("Saindo...")
                break

    except:
        print('Digite uma opção válida')
        time.sleep(1)
