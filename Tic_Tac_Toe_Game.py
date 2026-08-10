
def create_board():
    return [['-' for _ in range(3)] for _ in range(3)]


def output_board(board):
    print("\n  0 1 2")
    for index, row in enumerate(board):
        print(f"{index} {" ".join(row)}")
    print()


def check_win(board, player):  # Проверка выиграл ли человек
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def check_is_board_full(board):  # Проверка того что поле заполнено
    return all('-' not in row for row in board)

def play():
    board = create_board() # Создание поля
    player = "X"
    print("""---Добро пожаловать в игру крестики нолики---
    #      #   -------
     #    #    |     |
       #       |     |   
    #     #    |_____|""")

    while True:
        output_board(board)
        print(f"Ходит игрок: {player}")

        row_input = input("Введите номер строки [0, 1, 2]: ")  # Запрос ввода строки
        col_input = input("Введите номер столбца [0, 1, 2]: ") # Запрос ввода столбца

        if row_input not in ['0', '1', '2'] or col_input not in ['0', '1', '2']:  # Проверка на ввод
            print("Ошибка выполнения!, введите число 0, 1 или 2")
            continue

        # Превращение в числа после проверки
        row = int(row_input)
        col = int(col_input)

        if board[row][col] != '-':
            print("Клетка уже занята") # Проверка занятости клетки
            continue

        board[row][col] = player # Фиксируем ход игрока

        if check_win(board, player):
            output_board(board)
            print(f"Поздравляю вас с победой! {player}")
            break

        if check_is_board_full(board):  # Проверка заполненности игрового поля, в случае ничьи
            output_board(board)
            print("Ничья...")
            break

        player = "O" if player == "X" else "X"


play()




