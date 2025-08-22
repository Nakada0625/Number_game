import random

def main():
    print("🎲 数当てゲームへようこそ！")
    print("1から100までの数字を当ててください。")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess_raw = input("数字を入力してください（1〜100）: ")
            guess = float(guess_raw)
            attempts += 1

            # 1で割った余りが0じゃないなら少数が入力されている -> 入力のルール違反
            if guess % 1 != 0:
                print("⚠️ 1〜100の範囲で入力してください。")
                continue

            if guess < secret_number:
                print("🔼 もっと大きい数字です。")
            elif guess > secret_number:
                print("🔽 もっと小さい数字です。")
            else:
                print(f"🎉 正解です！{attempts} 回で当てました！")
                break

        except ValueError:
            print("⚠️ 有効な数字を入力してください。")

if __name__ == "__main__":
    main()
