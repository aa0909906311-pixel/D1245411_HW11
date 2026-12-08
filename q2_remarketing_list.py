# HW11 第二題：再行銷邀請名單：預算不夠時，還要繼續看嗎？
# 姓名：黃語甄
# 學號：D1245411

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                    "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                    "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                    "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                    "unsubscribed": False},
]

# === 測試一 ===
MAX_SENDS = 3
print("學號：", student_id, "測試名稱：測試一", "總預算：", BUDGET, "人數上限：", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    i = i + 1
    checked = checked + 1

    if person["id"] in sent_ids:
        status = "重複"
        print(person["id"], status, "剩餘預算=", remaining, "累計成功人數=", len(sent_ids))
        continue

    if person["unsubscribed"]:
        status = "已退訂"
        print(person["id"], status, "剩餘預算=", remaining, "累計成功人數=", len(sent_ids))
        continue

    if person["cost"] > remaining:
        status = "預算不足"
        print(person["id"], status, "剩餘預算=", remaining, "累計成功人數=", len(sent_ids))
        continue

    remaining = remaining - person["cost"]
    sent_ids.append(person["id"])
    status = "已發送"
    print(person["id"], status, "剩餘預算=", remaining, "累計成功人數=", len(sent_ids))

print("成功ID清單：", sent_ids)
print("總花費：", BUDGET - remaining, "剩餘預算：", remaining, "實際檢查筆數：", checked, "未檢查筆數：", len(candidates) - checked)

print("-" * 50)

# === 測試二 ===
MAX_SENDS = 4
print("學號：", student_id, "測試名稱：測試二", "總預算：", BUDGET, "人數上限：", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    i = i + 1
    checked = checked + 1

    if person["id"] in sent_ids:
        status = "重複"
        print(person["id"], status, "剩餘預算=", remaining, "累計成功人數=", len(sent_ids))
        continue

    if person["unsubscribed"]:
        status = "已退訂"
        print(person["id"], status, "剩餘預算=", remaining, "累計成功人數=", len(sent_ids))
        continue

    if person["cost"] > remaining:
        status = "預算不足"
        print(person["id"], status, "剩餘預算=", remaining, "累計成功人數=", len(sent_ids))
        continue

    remaining = remaining - person["cost"]
    sent_ids.append(person["id"])
    status = "已發送"
    print(person["id"], status, "剩餘預算=", remaining, "累計成功人數=", len(sent_ids))

print("成功ID清單：", sent_ids)
print("總花費：", BUDGET - remaining, "剩餘預算：", remaining, "實際檢查筆數：", checked, "未檢查筆數：", len(candidates) - checked)