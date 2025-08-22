import random

def main():
    print("数当てゲームへようこそ！")
    print("1から100までの数字を当ててください。")

    secret_number = random.randint(1, 100)

    while True:
        try:
            guess = int(input("1から100までの数字を入力してください: "))

            if guess < 1 or guess > 100:
                print("⚠️ 1〜100の範囲で入力してください。")
                continue

            if guess < secret_number:
                print("🔼 もっと大きい数字です。")
            elif guess > secret_number:
                print("🔽 もっと小さい数字です。")
            else:
                print(f"🎉 正解です！")
                break

        except ValueError:
            print("⚠️ 有効な数字を入力してください。")

if __name__ == "__main__":
    main()
