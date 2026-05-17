
contador_sucesso = 0
ligado = True


while ligado == True:
    
    print("\n--- SISTEMA DE CADASTRO DE PRODUTOS ---")
    
   
    produto = input("Escolha o produto:\n"
                    "a - Banana (R$ 3.00)\n"
                    "b - Maçã (R$ 1.50)\n"
                    "c - Manga (R$ 5.00)\n"
                    "S - Sair do sistema\n\n"
                    "Sua opção: ")

    
    if produto == 'S' or produto == 's':
        print("\nFechando o sistema...")
        print("Total de produtos cadastrados hoje: " + str(contador_sucesso))
        ligado = False
    
    else:
       
        preço = input("Digite o preço para confirmar o cadastro: ")

        # VALIDAÇÃO (Regras de Negócio Absolutas)
        # 1. Nome não pode ser vazio
        # 2. Preço não pode ser vazio
        # 3. Preço deve ser maior que zero
        

        if produto != "" and preço != "":
            
           
            valor_validacao = float(preço)
            
            if valor_validacao > 0:
                
                match produto:
                    case 'a':
                        print("\n[SUCESSO] Banana cadastrada com o valor de R$ " + preço)
                        contador_sucesso = contador_sucesso + 1
                    case 'b':
                        print("\n[SUCESSO] Maçã cadastrada com o valor de R$ " + preço)
                        contador_sucesso = contador_sucesso + 1
                    case 'c':
                        print("\n[SUCESSO] Manga cadastrada com o valor de R$ " + preço)
                        contador_sucesso = contador_sucesso + 1
                    case _:
                        print("\n[ERRO] Essa opção de produto não existe no sistema!")
            else:
                
                print("\n[ERRO] O preço deve ser maior que zero! Cadastro negado.")
        
        else:
      
            print("\n[ERRO] Você deixou campos em branco!")
            print("Por favor, preencha o nome e o preço corretamente.")

