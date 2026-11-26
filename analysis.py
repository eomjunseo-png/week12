import pandas as pd


def 정제(df):
    결과 = df.copy()

    # 점수를 숫자로 바꾸고 빈 점수 행을 삭제한다.
    결과["점수"] = pd.to_numeric(결과["점수"], errors="coerce")
    결과 = 결과.dropna(subset=["점수"])
    print(f"점수 결측 행 삭제 후: {len(결과)}행")

    # 모든 열의 값이 같은 중복 행을 제거한다.
    결과 = 결과.drop_duplicates()
    print(f"중복 행 제거 후: {len(결과)}행")

    # 반과 과목의 앞뒤 공백을 제거한다.
    결과["반"] = 결과["반"].str.strip()
    결과["과목"] = 결과["과목"].str.strip()
    print(f"공백 제거 후: {len(결과)}행")

    # 0~100 사이의 정수 점수만 남긴다.
    점수 = 결과["점수"]
    유효한_점수 = 점수.between(0, 100) & 점수.mod(1).eq(0)
    결과 = 결과.loc[유효한_점수].copy()
    결과["점수"] = 결과["점수"].astype(int)
    print(f"유효 범위 밖 점수 삭제 후: {len(결과)}행")

    return 결과


def 필터링(df):
    수학_df = df[df["과목"] == "수학"]
    print(f"수학 행 수: {len(수학_df)}")

    일반_90점이상_df = df[(df["반"] == "1반") & (df["점수"] >= 90)]
    return 수학_df, 일반_90점이상_df


def 그룹화(df):
    반별_평균 = df.groupby("반")["점수"].mean()
    과목별_반별_평균 = df.groupby(["과목", "반"])["점수"].mean()

    print(반별_평균)
    print(과목별_반별_평균)
    return 반별_평균, 과목별_반별_평균


def 반별평균(df):
    통계표 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    print(통계표)
    return 통계표["mean"]