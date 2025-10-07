def exibir_menu():
    print("\n" + "=" * 50)
    print("Assistente Virtual - Tec Info RDS")
    print ("="*50)
    print ("Digite sua dúvida ou escolha uma opção:")
    print ("🧾 'Menu'- Ver tópicos disponíveis")
    print ("❓'Ajuda' - Como usar o assistente")
    print ("📴'Sair' - Encerrar atendimento \n")
    
def listar_topicos():
    print ("📃 Tópicos Disponíveis")
    print ("✅ Variáveis e tipos de dados")
    print ("✅ Estruturas condicionais (if/else)")
    print ("✅ Laços e repetição (for/while)")
    print ("✅ Listas e manipulação")
    print ("✅ Funções")
    print ("Importar bibliotecas\n")

def buscar_respostas(perguntas):
    respostas = {
        "variável": {
            "texto": "Variáveis armazenam informações em phyton, basta atribuir um valor:",
              "exemplo": "nome= 'João' \nidade = 17 \naltura = 1.75"
        },
        "if":{
            "texto": "O if (em português SE) é uma estrutura condicional usada para tomar decisões. Ou seja, o programa verifica se uma condição é verdadeira", 
            "exemplo": "Se isso acontecer, então faça aquilo."
        },
        "for":{
            "texto": "É uma estrutura de controle que permite repetir um bloco de código um número específico de vezes ou para percorrer os itens de uma sequência, como listas ",
            "exemplo": "for (let contador = 0; contador < 5; contador++) "
        },
        "list":{
            "texto": "É uma estrutura de dados que armazena uma coleção de elementos em uma sequência ordenada",
            "exemplo": "list frutas = ['manga', 'banana', 'laranja', 'uva'];"
        },
        "def":{
            "texto": "É uma palavra-chave usada para definir ou criar uma função",
            "exemplo": "def hello(meu_nome):"
        },
        "import":{
            "texto": "É uma instrução que permite trazer módulos, bibliotecas ou recursos externos para dentro do seu código atual",
            "exemplo": "import nome_modulo"
        },
    }