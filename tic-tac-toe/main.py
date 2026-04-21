def print_board(board):
    for i in range(3):
        print("|".join(board[i]))
        if i<2:
            print("------")

def get_move(board, player):
    while True:
        try:
            row = int(input(f'Player {player} enter row (0-2): '))
            col = int(input(f'Player {player} enter column (0-2): '))
        except ValueError:
            print('Please enter valid numbers only.')
            continue

        if row < 0 or row > 2 or col < 0 or col > 2:
            print('Invalid Position!')
        elif board[row][col] != ' ':
            print('Cell already taken!')
        else:
            return row, col
def switch_player(player):
    return 'O' if player == 'X' else 'X'

def is_draw(board):
    return all(cell != ' ' for row in board for cell in row)

def check_winner(board, player):
    for row in board:
        if all(cell == player for cell in row):
            return True
        
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
        
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    
    return False

def main():
    board = [[' ']*3 for _ in range(3)]
    current_player = 'X'

    while True:
        print_board(board)

        row,col = get_move(board, current_player)
        board[row][col] =  current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f'Player {current_player} wins!')
        
        if is_draw(board):
            print_board(board)
            print('Its a draw!')
            break
        
        current_player = switch_player(current_player)

if __name__ == "__main__":
    main()    