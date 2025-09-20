# Tic-Tac-Toe Game

# 3x3のゲームボードを初期化
board = [[" " for _ in range(3)] for _ in range(3)]

def print_board(board):
    """現在のゲームボードの状態を表示する"""
    print("\n  0 1 2")
    for i, row in enumerate(board):
        print(f"{i} {'|'.join(row)}")
        if i < 2:
            print("  -----")

def check_win(board, player):
    """指定されたプレイヤーが勝利したかを確認する"""
    # 横の行をチェック
    for row in board:
        if all([cell == player for cell in row]):
            return True
    # 縦の列をチェック
    for col in range(3):
        if all([board[row][col] == player for row in range(3)]):
            return True
    # 斜め（右下がり）をチェック
    if all([board[i][i] == player for i in range(3)]):
        return True
    # 斜め（左下がり）をチェック
    if all([board[i][2 - i] == player for i in range(3)]):
        return True
    return False

def check_draw(board):
    """引き分けかどうか（ボードがすべて埋まっているか）を確認する"""
    for row in board:
        if " " in row:
            return False
    return True

def main():
    """ゲームのメインループ"""
    current_player = "X"
    while True:
        print_board(board)
        try:
            print(f"\nプレイヤー '{current_player}' の番です。")
            row = int(input("行 (0, 1, 2) を入力してください: "))
            col = int(input("列 (0, 1, 2) を入力してください: "))

            if not (0 <= row <= 2 and 0 <= col <= 2):
                print("無効な入力です。0から2の数字を入力してください。")
                continue

            if board[row][col] == " ":
                board[row][col] = current_player
            else:
                print("そのマスはすでに埋まっています。別のマスを選んでください。")
                continue

            if check_win(board, current_player):
                print_board(board)
                print(f"\nおめでとうございます！プレイヤー '{current_player}' の勝利です！")
                break

            if check_draw(board):
                print_board(board)
                print("\n引き分けです！")
                break

            # プレイヤーを交代
            current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("無効な入力です。数字を入力してください。")
        except Exception as e:
            print(f"エラーが発生しました: {e}")
            break

if __name__ == "__main__":
    main()
