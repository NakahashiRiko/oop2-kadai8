from flask import Flask, request, render_template
from datetime import datetime
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # 接待モードのチェック状態を取得（チェックされていれば "settai"、されていなければ None）
    mode = request.form.get("mode")

    # 接待モードの場合は、自分が必ず勝つ手をCPUに出させる
    if mode == "settai":
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
        else:
            # 手を選ばなかった（後出し）場合は通常通りランダム
            cpu = random.choice(["rock", "scissor", "paper"])
    else:
        # 通常モードはリストの中からランダムに選ぶ
        cpu = random.choice(["rock", "scissor", "paper"])

    is_win = False

    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    birthday = request.form.get("birthday", "")
    name = request.form.get("name", "").strip()

    results_table = [5, 1, 3, 2, 4]
    messages = {
        1: "今日は慎重に行動すると吉です。",
        2: "焦らず一歩ずつ進むと良い流れに乗れます。",
        3: "ちょっとした工夫や気配りが良い結果につながります。",
        4: "周囲とのつながりがチャンスを広げてくれそうです。",
        5: "最高の一日になりそうです！自信を持って行動しましょう。",
    }

    # 入力不備チェック（生年月日未入力・日付変換不可・名前未入力）
    if not birthday or not name:
        rank = 1
        message = "入力不備で占えませんでした"
    else:
        try:
            birth_date = datetime.strptime(birthday, "%Y-%m-%d")
            today_int = int(datetime.now().strftime("%Y%m%d"))
            birth_int = int(birth_date.strftime("%Y%m%d"))

            diff = abs(today_int - birth_int)
            index = (diff * len(name)) % 5
            rank = results_table[index]
            message = messages[rank]
        except ValueError:
            rank = 1
            message = "入力不備で占えませんでした"

    return render_template(
        'uranai_play.html',
        name=name,
        birthday=birthday,
        rank=rank,
        message=message,
    )

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=2596, debug=True)
