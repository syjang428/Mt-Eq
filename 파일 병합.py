import pandas as pd

# 1. CSV 불러오기
df1 = pd.read_csv("해빙자료.csv", encoding="cp949")
df2 = pd.read_csv("캐나다지진.csv", encoding="cp949")

# 2. 날짜 변환
df1["위성관측일"] = pd.to_datetime(df1["위성관측일"])
df2["날짜"] = pd.to_datetime(df2["날짜"]).dt.date
df2["날짜"] = pd.to_datetime(df2["날짜"])

# 3. 지진 데이터를 날짜별로 집계
df2_daily = df2.groupby("날짜").agg(
    지진_횟수=("규모", "count"),
    최대_규모=("규모", "max"),
    평균_규모=("규모", "mean")
).reset_index()

# 4. 날짜 기준 병합
merged = pd.merge(df1, df2_daily, left_on="위성관측일", right_on="날짜", how="inner")

# 5. CSV로 저장
merged.to_csv("해빙_지진_병합.csv", index=False, encoding="utf-8-sig")

print("✅ 병합 완료: 해빙_지진_병합.csv 파일 생성됨")