print("""          ____
        _.-'78o `"`--._
    ,o888o.  .o888o,   ''-.
  ,88888P  `78888P..______.]
 /_..__..----""        __.'
 `-._       /""| _..-''
     "`-----\  `\
             |   ;.-""--..
             | ,8o.  o88. `.
             `;888P  `788P  :
       .o""-.|`-._         ./
      J88 _.-/    ";"-P----'
      `--'\`|     /  /
          | /     |  |
          \|     /   |akn
           `-----`---'""")
print("Bem-vindo a ilha dos cogumelos e apenas suas escolhas lhe farao sair da aqui!")
fase1 = input("Voce esta em uma floresta, a sua frente tem um caminho e a sua direita tem um rio, qual caminho voce escolhe? (caminho/ rio)\n")
if fase1 == "caminho":
    print("Voce seguiu o caminho e encontrou um cogumelo, voce comeu ele e se transformou em um sapo")
    fase2 = input("Voce esta perdido e agora é um sapo, voce se desespera ou mantem a calma e vai atras da saida? (desesperar/manter a calma)\n")
    if fase2 == "manter a calma":
        print("Voce manteve a calma e encontrou um caminho para varias portas")
        fase3 = input("Voce tem 3 portas, uma vermelha, uma azul e uma verde, qual porta voce escolhe? (vermelha/azul/verde)\n")
        if fase3 == "verde":
            print("Voce entrou na porta verde e encontrou a saida, voce venceu!")
        elif fase3 == "vermelha":
            print("Voce entrou na porta vermelha e caiu em um buraco sem fim, voce morreu!")
        elif fase3 == "azul":
            print("Voce entrou na porta azul e foi atacado por cobras gigantes, voce morreu!")
    else:
        print("Voce se desesperou e acabou se perdendo mais ainda!")
else:
    print("voce morreu!")

