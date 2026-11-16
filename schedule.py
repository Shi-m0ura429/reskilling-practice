from datetime import datetime, timedelta, timezone
import json
import sys


def 読み込む():
  """schedule.jsonから予定一覧を読み込む関数"""
  try:
    with open("schedule.json", "r", encoding="utf-8") as 文書:
      return json.load(文書)
  except FileNotFoundError:
    print(
        "指定された場所に見つからないため、予定表の読み込みに失敗しました。"
        "（schedule.json がありません）"
    )
    sys.exit(1)
  except json.JSONDecodeError:
    print("予定表のデータの形式が正しくありません。")
    sys.exit(1)


def 日付で絞る(全予定, 対象日):
  """指定された日付の予定のみを抽出し、時刻順に並べ替える関数"""
  抽出結果 = []
  for 予定 in 全予定:
    開始日時 = 予定.get("start", "")
    # 日付部分（先頭の10文字、例: 2026-10-02）が一致するものを集める
    if 開始日時.startswith(対象日):
      抽出結果.append(予定)

  # 開始時刻の早い順に並べ替える
  抽出結果.sort(key=lambda x: x.get("start", ""))
  return 抽出結果


def 一件を文字列にする(予定):
  """1件の予定データを分かりやすい文字列に変換する関数"""
  開始日時 = 予定.get("start", "")
  終了日時 = 予定.get("end", "")

  # "2026-09-28T09:15" のような文字列から時刻部分 ("09:15") を取り出す
  開始時刻 = 開始日時.split("T")[1] if "T" in 開始日時 else ""
  終了時刻 = 終了日時.split("T")[1] if "T" in 終了日時 else ""

  タイトル = 予定.get("title", "")
  # location キーが無い場合は "@（場所なし）" とする
  場所 = 予定.get("location")
  if 場所:
    場所部分 = f" @{場所}"
  else:
    場所部分 = " @（場所なし）"

  時間帯 = f"{開始時刻}-{終了時刻}"

  return f"{時間帯} {タイトル}{場所部分}"

def メイン処理():
  # 実行時の引数から日付を受け取る。無ければ日本時間の今日の日付を使う。
  if len(sys.argv) > 1:
    対象日 = sys.argv[1]
  else:
    日本時間帯 = timezone(timedelta(hours=9))
    対象日 = datetime.now(日本時間帯).strftime("%Y-%m-%d")

  全予定 = 読み込む()
  本日の予定 = 日付で絞る(全予定, 対象日)

  件数 = len(本日の予定)
  print(f"{対象日} の予定 {件数} 件")

  for 予定 in 本日の予定:
    print(一件を文字列にする(予定))

if __name__ == "__main__":
    メイン処理()