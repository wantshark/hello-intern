import csv

# 读 csv
with open("data.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f))

# 统计并打印
print("总行数(含表头):", len(rows))
print("表头:", rows[0])
print("数据行数:", len(rows) - 1)
