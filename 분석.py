import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1. 데이터 불러오기
# -----------------------------
df = pd.read_csv("해빙_지진_병합.csv", encoding="utf-8-sig")

# 날짜 컬럼이 문자열이면 datetime으로 변환
df["위성관측일"] = pd.to_datetime(df["위성관측일"])

# -----------------------------
# 2. 상관관계 분석
# -----------------------------
# 해빙 관련 컬럼과 지진 관련 컬럼만 선택
cols = ["북극 정보", "바렌츠 카라해 정보", "랍티브해 정보", "동시베리아해 정보", "척치해 정보",
        "지진_횟수", "최대_규모", "평균_규모"]

corr = df[cols].corr(method="pearson")   # 피어슨 상관계수

print("📊 상관관계 분석 결과")
print(corr)

# -----------------------------
# 3. 시각화
# -----------------------------
plt.figure(figsize=(10, 8))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("해빙량 - 지진 상관관계 Heatmap")
plt.tight_layout()
plt.show()

# -----------------------------
# 4. 산점도 예시 (북극 정보 vs 지진 횟수)
# -----------------------------
plt.figure(figsize=(8, 6))
sns.scatterplot(x="북극 정보", y="지진_횟수", data=df, alpha=0.6)
plt.title("북극 해빙량 vs 지진 횟수")
plt.xlabel("북극 해빙량")
plt.ylabel("지진 횟수")
plt.show()
