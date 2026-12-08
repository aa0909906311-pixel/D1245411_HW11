# HW11 第三題：折扣碼轉換報表：零、缺漏、錯誤可以混在一起嗎？
# 姓名：黃語甄
# 學號：D1245411

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

records = [
    {"id": f"{student_id}-R1", "visits": 40 + S, "raw_orders": str(4 + S % 3)},
    {"id": f"{student_id}-R2", "visits": 20 + S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30 + S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10 + S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10 + S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,      "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,      "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10 + S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10 + S, "raw_orders": str(2 + S % 2)},
]

# === 測試一 ===
print("學號：", student_id, "測試名稱：測試一", "R6設定：", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    raw = record["raw_orders"]
    visits = record["visits"]
    if raw is None:
        counts["缺漏"] = counts["缺漏"] + 1
        print(record["id"], "狀態=缺漏")
    else:
        try:
            orders = int(raw)
        except ValueError:
            counts["格式錯誤"] = counts["格式錯誤"] + 1
            print(record["id"], "狀態=格式錯誤")
        else:
            if orders < 0 or orders > visits:
                counts["範圍錯誤"] = counts["範圍錯誤"] + 1
                print(record["id"], "狀態=範圍錯誤")
            else:
                counts["有效"] = counts["有效"] + 1
                total_visits = total_visits + visits
                total_orders = total_orders + orders
                if visits == 0:
                    rate = None
                else:
                    rate = orders / visits
                print(record["id"], "狀態=有效", "兌換次數=", orders, "單筆轉換率=", rate)

if total_visits == 0:
    overall_rate = None
else:
    overall_rate = total_orders / total_visits

print("四類筆數：", counts, "合計筆數：", counts["有效"] + counts["缺漏"] + counts["格式錯誤"] + counts["範圍錯誤"])
print("有效總到站人次：", total_visits, "有效總兌換次數：", total_orders, "加總轉換率：", overall_rate)

print("-" * 50)

# === 測試二 ===
records[5]["visits"] = 3
print("學號：", student_id, "測試名稱：測試二", "R6設定：", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    raw = record["raw_orders"]
    visits = record["visits"]
    if raw is None:
        counts["缺漏"] = counts["缺漏"] + 1
        print(record["id"], "狀態=缺漏")
    else:
        try:
            orders = int(raw)
        except ValueError:
            counts["格式錯誤"] = counts["格式錯誤"] + 1
            print(record["id"], "狀態=格式錯誤")
        else:
            if orders < 0 or orders > visits:
                counts["範圍錯誤"] = counts["範圍錯誤"] + 1
                print(record["id"], "狀態=範圍錯誤")
            else:
                counts["有效"] = counts["有效"] + 1
                total_visits = total_visits + visits
                total_orders = total_orders + orders
                if visits == 0:
                    rate = None
                else:
                    rate = orders / visits
                print(record["id"], "狀態=有效", "兌換次數=", orders, "單筆轉換率=", rate)

if total_visits == 0:
    overall_rate = None
else:
    overall_rate = total_orders / total_visits

print("四類筆數：", counts, "合計筆數：", counts["有效"] + counts["缺漏"] + counts["格式錯誤"] + counts["範圍錯誤"])
print("有效總到站人次：", total_visits, "有效總兌換次數：", total_orders, "加總轉換率：", overall_rate)