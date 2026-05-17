# 0 = White (you), 1 = Black (AI), 2 = Empty
from math import inf

board = [2] * 9


def print_board(b):
    symbols = {0: "X", 1: "O", 2: "."}
    for i in range(0, 9, 3):
        print(
            " ".join((str(j) if b[j] == 2 else symbols[b[j]]) for j in range(i, i + 3))
        )
    print()


def check_winner(b):
    combos = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6],
    ]
    for a, c, d in combos:
        if b[a] == b[c] == b[d] and b[a] != 2:
            return b[a]
    if 2 not in b:
        return "draw"
    return None


def minimax(isMaximizing, depth, alpha, beta):
    winner = check_winner(board)
    if winner is not None:
        if winner == 0:
            return depth - 10
        elif winner == 1:
            return 10 - depth
        else:
            return 0
    if isMaximizing:
        bestScore = -1000
        for i in range(0, 9):
            if board[i] == 2:
                board[i] = 1
                score = minimax(False, depth + 1, alpha, beta)
                board[i] = 2
                if score > bestScore:
                    bestScore = score
                    alpha = score
                if alpha >= beta:
                    break
        return bestScore
    else:
        bestScore = 1000
        for i in range(0, 9):
            if board[i] == 2:
                board[i] = 0
                score = minimax(True, depth + 1, alpha, beta)
                board[i] = 2
                if score < bestScore:
                    bestScore = score
                    beta = score
                if beta <= alpha:
                    break
        return bestScore


def bestMove():
    bestScore = -1000
    move = -1
    for i in range(0, 9):
        if board[i] == 2:
            board[i] = 1
            score = minimax(False, 0, -inf, inf)
            board[i] = 2
            if score > bestScore:
                bestScore = score
                move = i
    return move


def get_ai_move():
    return bestMove()


def player_move():
    while True:
        try:
            move = int(input("Enter position (0-8): "))
            if 0 <= move < 9 and board[move] == 2:
                return move
        except:
            pass
        print("Invalid move, try again.")


def main():
    print("You are X (White = 0). Positions are 0-8.\n")

    while True:
        print_board(board)

        # Player move
        move = player_move()
        board[move] = 0

        winner = check_winner(board)
        if winner is not None:
            break

        # AI move
        ai_move = get_ai_move()
        if ai_move == -1:
            print("AI couldn't find a move.")
            break

        board[ai_move] = 1
        print(f"AI plays at {ai_move}")

        winner = check_winner(board)
        if winner is not None:
            break

    print_board(board)

    if winner == 0:
        print("You win!")
    elif winner == 1:
        print("AI wins!")
    else:
        print("Draw!")


if __name__ == "__main__":
    main()
