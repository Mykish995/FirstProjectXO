def print_board(board): #Sozdaet pole
    print("\n    0   1   2")
    print("  ┌───┬───┬───┐") #Unicode nashel v inete

    for i in range(3):
        print(f"{i} | {board[i][0]} | {board[i][1]} | {board[i][2]} | ")
        if i < 2: #разделитель 1 раз нужен
            print("  ├───┼───┼───┤")

    print("  └───┴───┴───┘\n")


#Winner check
def check_winner(board):
    # Проверка строк
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return row[0]

    # Проверка столбцов
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return board[0][col]

    # Проверка диагонали 1
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return board[0][0]

    # Проверка диагонали 2
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return board[0][2]

    return None


# Проверка ничьи
def check_draw(board):
    for row in board:
        if " " in row:
            return False
    return True

# Смена игрока
def switch_player(player):
    return "O" if player == "X" else "X"

#Ходы игроков
def get_move(board, player):
    while True:
        move = input(f"Игрок {player}, введите строку и столбец (через пробел): ")
        parts = move.split() #разбивает для получения кординаты хода

        # Проверка количества введённых значений
        if len(parts) != 2:
            print("Ошибка: введите два числа.")
            continue

        # Проверка, что введены именно числа
        if not (parts[0].isdigit() and parts[1].isdigit()):
            print("Ошибка: координаты должны быть числами.")
            continue

        row, col = int(parts[0]), int(parts[1])

        # Проверка верности кординат
        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("Ошибка: координаты должны быть от 0 до 2.")
            continue

        # Проверка клетки на наличие хода
        if board[row][col] != " ":
            print("Ошибка: клетка уже занята.")
            continue

        return row, col


# Одна партия игры
def play_game():
    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    current_player = "X"

    while True:
        print_board(board)

        row, col = get_move(board, current_player) # Запрос хода
        board[row][col] = current_player # Ввод хода

        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"Игрок {winner} победил!")
            return winner # Возвращаю значение для учета счета игр

        if check_draw(board):
            print_board(board)
            print("Ничья!")
            return "draw"

        current_player = switch_player(current_player)

# Переменные для счета
score_x = 0
score_o = 0
draws = 0

# Перезапуск игры
while True:

    print("\n=== КРЕСТИКИ-НОЛИКИ ===")
    print(f"Счёт: X = {score_x}, O = {score_o}, Ничьи = {draws}")
    print("Введите координаты клетки: строка столбец (0-2)\n")

    result = play_game()

#Счетчик побед
    if result == "X":
        score_x += 1
    elif result == "O":
        score_o += 1
    else:
        draws += 1

    print(f"\nТекущий счёт: X = {score_x}, O = {score_o}, Ничьи = {draws}")

    answer = input("Сыграем еще раз? (y/n): ").lower()

    if answer != "y":
        print("Спасибо за игру!")
        break


