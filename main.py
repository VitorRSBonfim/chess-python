# importando pynput para monitorar teclado (fechar jogo) (uso de classe, não utilizar)
from pynput import keyboard


board_map = {"8a": ["T"], "8b": ["C"], "8c": ["B"], "8d": ["D"], "8e": ["R"], "8f": ["B"], "8g": ["C"], "8h": ["T"],"7a": ["P"], "7b": ["P"], "7c": ["P"], "7d": ["P"], "7e": ["P"], "7f": ["P"], "7g": ["P"], "7h": ["P"],"6a": [" "], "6b": [" "], "6c": [" "], "6d": [" "], "6e": [" "], "6f": [" "], "6g": [" "], "6h": [" "],"5a": [" "], "5b": [" "], "5c": [" "], "5d": [" "], "5e": [" "], "5f": [" "], "5g": [" "], "5h": [" "],"4a": [" "], "4b": [" "], "4c": [" "], "4d": [" "], "4e": [" "], "4f": [" "], "4g": [" "], "4h": [" "],"3a": [" "], "3b": [" "], "3c": [" "], "3d": [" "], "3e": [" "], "3f": [" "], "3g": [" "], "3h": [" "],"2a": ["P"], "2b": ["P"], "2c": ["P"], "2d": ["P"], "2e": ["P"], "2f": ["P"], "2g": ["P"], "2h": ["P"],"1a": ["T"], "1b": ["C"], "1c": ["B"], "1d": ["D"], "1e": ["R"], "1f": ["B"], "1g": ["C"], "1h": ["T"]
}

board_positions = {" "}

fechar = "n"
c = 0
tick = 0

# iniciando loop do jogo
while True:
    print("\n")
    for pieces in board_map:
        if board_map[pieces] == ["C"]:
            #print("TST", pieces,board_map[pieces], "TST")
           #print("Cavalo?")
            pass      
        print(pieces, board_map[pieces], end=" ")
        if tick == 7:
            print("\n")
            tick = 0
        else: 
            tick += 1

        
    print("\n")

    #capturando "ação" do jogador e verificando laço if exit then stop it
    player_action = "exit"#input("Qual sua jogada (digite exit para sair): ")
    
    
    # finalizando o laço, exiting the game YEAHHHHHHHHHHHHHH
    if player_action == "exit":
        break
    




