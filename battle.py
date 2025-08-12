from random import *
 
hit_board = []
enemy_ship_board = []
 
for i in range(10):
    hit_board.append([0] * 10)
    enemy_ship_board.append([0] * 10)
    
def print_board(board):
    for row in board:
        row_string=""
        
        for item in row:
            row_string += str(item) + ", "
        
        print(row_string)
 
 
 
def random_position(board, xBound, yBound):
    xCoordinate = randint(0, len(board) - 1 - xBound)
    yCoordinate = randint(0, len(board[0]) - 1 - yBound)
    return (xCoordinate, yCoordinate)
 
 
class Ship:
    def __init__(self, name, size):
        self.size = size
        self.name = name
        
        #vertical = 1; horizontal = 2
        self.direction = randint(1, 2)
        self.positions = []
        
        self.damage=0
        
        xCoordinate = 0
        yCoordinate = 0
        
        empty_space = False
        
        while not empty_space:
            empty_space = True
            
            if self.direction == 1:
                #vertical
                (xCoordinate, yCoordinate) = random_position(hit_board, 0, self.size)
                
                for i in range(self.size):
                    if enemy_ship_board[yCoordinate + i][xCoordinate] == 1:
                        #come up with a new location for ship
                        empty_space = False
                        break
            
            elif self.direction == 2:
                #horizontal
                (xCoordinate, yCoordinate) = random_position(hit_board, self.size, 0)
        
                for i in range(self.size):
                    if enemy_ship_board[yCoordinate][xCoordinate + i] == 1:
                        #come up with a new location for ship
                        empty_space = False
                        break
        
        if self.direction == 1:
            #vertical
            for i in range(self.size):
                self.positions.append([yCoordinate + i, xCoordinate])
                enemy_ship_board[yCoordinate + i][xCoordinate] = 1
        elif self.direction == 2:
            #horizontal
            for i in range(self.size):
                self.positions.append([yCoordinate, xCoordinate + i])
                enemy_ship_board[yCoordinate][xCoordinate + i] = 1
ships = []
ships.append(Ship("Carrier", 5))
ships.append(Ship("Battleship", 4))
ships.append(Ship("Destroyer", 3))
ships.append(Ship("Submarine", 3))
ships.append(Ship("Patrol Boat", 2))
 

def main():
    while len(ships) !=0:
        print_board(hit_board)
        
        guess_x = int(input("Enter X Position: "))
        guess_y = int(input("Enter Y Position: "))
        
        if guess_x < 0 or guess_y < 0 or guess_x >= 10 or guess_y >= 10:
            print("Har har har, that ain't even on yonder board")
        elif hit_board[guess_y][guess_x] != 0:
            print("Yer not tryin' to shoot at the same spot, are ye?")
        else:
            hit=False
            
            for ship in ships:
                for position in ship.positions:
                    if guess_y ==position[0] and guess_x == position[1]:
                        hit=True
                        ship.damage +=1
                        
                        print("ARG! Ye've hit me ship")
                        
                        if ship.damage ==ship.size:
                            print(f"Ye've sunk me {ship.name} laddy, HOW COULDE YE!!!!")
                            ships.remove(ships)
                        break
                        
                if hit == True:
                    break
                        
            if hit == False:
                print("Ye've missed! Har har har!!!")
                hit_board[guess_y][guess_x] = "M"
        
    
main()



