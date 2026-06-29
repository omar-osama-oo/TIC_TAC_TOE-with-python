import os
def clear_screen() :
    os.system("cls" if os.name=="nt" else "clear")
class player:
    def __init__(self):
        self.name=""
        self.symbol=""
    def choose_name(self,i):
        while True:
            
            name=input(f"player{i} choose your name (letters only): ")
            if name.isalpha():
                self.name=name
                print('-'*10)
                 
                break
            print("invalid name!!")
    def choose_symbol(self):
        while True:
            symbol=input(f"{self.name}, choose X/O : ")
            symbol=symbol.upper()
            if symbol=='X' or symbol== 'O':
                self.symbol=symbol
                 
                print('-'*10)
                break
             
            print("invelid symbol chooose X/O")
class menu:
    def start_menu(self):
        
        start_menu=   """
 welcome to X/O game 
 1-start a new game
 2-exit"""
        print(start_menu)
        choice=input("")
        print('-'*10)
        return choice
    def end_menu(self):
        end_menu="""
 game over !!
 1-start a new game
 2-exit"""
        print(end_menu)
        choice=input("")
        print('-'*10)
        return choice
class board:
    def __init__(self):
        self.board=[]
        for i in range(1,10):
            self.board.append(str(i))
    def display_board(self):
        for i in range(0,9,3):
            print('|'.join(self.board[i:i+3]))
            if i<6:
                print("-----")
    def update_board(self,choice,symbol):
        if self.check_position(choice):
            self.board[choice-1]=symbol
            return True
        return False
    def check_position(self,choice): #single responsibility principle
        if self.board[choice-1].isdigit()==True:
            return True
        return False
    def reset_game(self):
        self.board=[]
        for i in range(1,10):
            self.board.append(str(i))
class game:
    def __init__(self):
        self.player=[player(),player()]
        self.board=board()
        self.menu=menu()
        self.current_player=0
    def start_game(self):
        try:
            choice = int(self.menu.start_menu())
            if choice == 1:
                self.setup_players()
                self.play_game()
            else:
                self.quit()
        except ValueError:
            print("Please enter a valid number (1 or 2)")
            self.start_game() 
    def setup_players(self):
        self.player[0].choose_name(1)
        self.player[0].choose_symbol()
        self.player[1].choose_name(2)
        if self.player[0].symbol == 'X':
            self.player[1].symbol='O'
        else:
            self.player[1].symbol='X'
    def play_game(self):
        clear_screen()
        while True:
            self.play_turn()
            if self.check_win() or self.check_draw():
               choice=self.menu.end_menu()
               if choice=="1":
                   self.restart_game()
               else:
                   self.quit()
                   break
    def restart_game(self):
        self.board.reset_game()
        self.current_player=0
        self.play_game()
    def play_turn(self):
        clear_screen()
        player= self.player[self.current_player]
        self.board.display_board()
        print(f"{player.name}'s turn ({player.symbol})")
        while True:
              try:
                  cell_choice=int(input("choose a cell (1-9) : "))
                  if 1<=cell_choice<=9 and self.board.update_board(cell_choice, player.symbol):
                      print('-'*10)
                      break
                  else:
                      print("invalid move , try again : ")
                      print('-'*10)
              except:
                  print("please enter a number between 1 and 9 : ")
                  print('-'*10)
        self.switch_player()
    def switch_player(self):
        self.current_player= 1-self.current_player
    def check_win(self):
        win_combination=[
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]]
        for combo in win_combination:
            if(self.board.board[combo[0]] == self.board.board[combo[1]] == self.board.board[combo[2]]):
                    winner_symbol = self.board.board[combo[0]]
                    for player in self.player:
                        if player.symbol == winner_symbol:
                            clear_screen()
                            self.board.display_board()
                            print(f"{player.name} won the game!")
                            input("Press Enter to continue...")
                            break
                    return True
        return False
    def check_draw(self):
        return all(not cell.isdigit() for cell in self.board.board )
        # while True:
        #     for i in self.board.board[i]:
        #         if self.board.board[i].isinstance():
        #             return False
        #     else:
        #         return True
    
    def quit(self):
         
        print("thank you for playing")
game=game()
game.start_game()