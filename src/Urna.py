
votoCand = 0
votoCand2 = 0
votoCand3 = 0
votoBranco = 0
votoNulo = 0
nome = []

def Porcentagem():
    global nome
    totalVotos = votoBranco + votoCand + votoCand2 + votoCand3 + votoNulo
    
    if votoCand >= 1:
        candidato1 = (votoCand/totalVotos)*100
    else:
        candidato1 = 0
        
    if votoCand2 >= 1:
        candidato2 = (votoCand2/totalVotos)*100
    else:
        candidato2 = 0
        
    if votoCand3 >= 1:
        candidato3 = (votoCand3/totalVotos)*100
    else:
        candidato3 = 0
        
    if  votoBranco >= 1:
        brancoPorcent = (votoBranco/totalVotos)*100
    else:
        brancoPorcent =0
        
    if votoNulo >= 1:
        nuloProcent = (votoNulo/totalVotos)*100
    else:
        nuloProcent = 0
        
    if totalVotos >= 1:
        votosValidos = ((votoCand+votoCand2+votoCand3)/totalVotos)*100
    else:
        votosValidos = 0
        
    print(f"Está foi a porcentagem dos votos:\n{nome[0]}  {candidato1:.2f}% \n {nome[1]}  {candidato2:.2f}% \n {nome[2]} {candidato3:.2f}% \n Votos em Branco: {brancoPorcent:.2f}% \n Votos Nulos: {nuloProcent:.2f}")
    print(f"Cerca de {votosValidos:.2f}% dos votos forão válidos!")
    
    if candidato1 > candidato2 and candidato1 > candidato3:
        print(f"O candidato eleito foi: {nome[0]}")

    elif candidato2 > candidato1 and candidato2 > candidato3:
        print(f"O candidato eleito foi: {nome[1]}")
        
    elif candidato3 > candidato1 and candidato3 > candidato2:
        print(f"Ocandidato eleito foi: {nome[2]}")
    
    else:
        print("Haverá um segundo turno!")

def Urna():
    global voto
    pegarSenha = input("Digite a senha para liberar para novo voto ou 'encerrar' para encerramento do processo de eleição: ")

    if pegarSenha.lower() == senha.lower():
        nomeEleitor = input("Digite o seu nome: ")
        
        with open('Eleitores.txt', 'a') as eleitores: 
            eleitores.write(nomeEleitor + '\n')
        with open('Candidatos.txt', 'r') as candidatos:
            conteudo = candidatos.read()
            print('Esses são todos os Candidatos:'+'\n'+'\n' + conteudo + '\n')
            
        voto = input(f"Se você querer votar em branco apenas digite 'B'\nDigite o codigo do seu candidato: ")
        contagemDeVotos() 
        
    elif pegarSenha.lower() == 'encerrar':
        sair = input("Digite a senha: ")
        if sair == senha:
            print('Obrigado pela Preferencia')
            computarVotos()
            Porcentagem()
            
        else:
            print("Senha incorreta!")
            Urna()

    else:
        print("Senha incorreta. Tente novamente")
        Urna()
        
def contagemDeVotos():
    global voto
    global votoCand
    global votoCand2
    global votoCand3
    global votoBranco
    global votoNulo
    codigos = []
    with open('Candidatos.txt','r') as candidatos:
        for nomesCandidatos in candidatos:
                nomesCandidatos = nomesCandidatos.strip()
                codigo = nomesCandidatos.split("Codigo:")[1]
                codigos.append(codigo)
    
    if voto.strip() == codigos[0].strip():
        votoCand += 1
            
    elif voto.split() == codigos[1].split():
        votoCand2 += 1
                            
    elif voto.split() == codigos[2].split():
        votoCand3 += 1
           
    elif voto.strip() == 'b':
        votoBranco += 1
            
    else:
        votoNulo += 1
           
    Urna()

def computarVotos():
    global nome
    with open('Candidatos.txt', 'r')as candidatos:
        for nomesCandidatos in candidatos:
                nomesCandidatos = nomesCandidatos.strip()
                nomeCandidato = nomesCandidatos.split("Codigo:")[0]
                nome.append(nomeCandidato)
    
    with open('Votos.txt', 'w') as votos:
        votos.write(nome[0]+' Votos: '+str(votoCand) + '\n' + nome[1]+' Votos: '+str(votoCand2) + '\n' + nome[2]+
                    ' Votos: '+str(votoCand3) +'\n' + 'Votos em branco: '+str(votoBranco) + '\n' + 'Votos nulos: ' + str(votoNulo))

contagemCandidatos = 0
def AdicionarCandidatos():
    global contagemCandidatos
    global codigos
    with open('Eleitores.txt', 'w') as limpar:
        limpar.write(" ")
    
    with open('Candidatos.txt', 'w') as arquivo:
        
        while True:
            if contagemCandidatos == 3:
                if codigos[0] == codigos[1] or codigos[0] == codigos[2] or codigos[1] == codigos[2]:
                    print("Os códigos dos candidatos não podem ser os mesmos!")
                    contagemCandidatos = 0
                    AdicionarCandidatos()
                print("São apenas admitidos 3 Candidatos por eleição")
                Urna()
                
            nomeCandidato = input("Digite o nome do Candidato: ")
            with open('Candidatos.txt', 'a') as arquivo:
                codigo = input("Digite o código do candidato: ")
                arquivo.write(nomeCandidato +' Codigo: '+ codigo + '\n')
                contagemCandidatos += 1
                
            with open('Candidatos.txt', 'r')as conteudo:
                codigos = []
                for codigo in conteudo:
                    codigo = codigo.strip()
                    codigo = codigo.split("Codigo:")[1]
                    codigos.append(codigo)  

def PegandoSenha():
   global senha 
   senha = input("Crie uma senha: ")
   senh2 = input("Digite a senha: ")
   
   if senha == senh2:
       AdicionarCandidatos()
   else:
       print("Senha incorreta! Tente novamente")
       PegandoSenha()
