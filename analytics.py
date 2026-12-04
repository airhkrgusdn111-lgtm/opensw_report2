from pathlib import Path
import pandas as pd
import plotext as plt
from rich.console import Console
from rich.table import Table

console = Console()


def show_report(csv_path: str) -> None:
    """
    study_log.csv 파일에서 완료(done)된 학습 기록을 읽어 통계 표와 그래프를 출력합니다.
    """
    path = Path(csv_path)
    if not path.exists():
        console.print("[bold red]학습 기록 파일(study_log.csv)이 존재하지 않습니다.[/bold red]")
        return

    df = pd.read_csv(path)
    done_df = df[df["status"] == "done"].copy()

    if done_df.empty:
        console.print("[bold yellow]아직 완료된 학습 기록이 없습니다. 먼저 타이머를 실행해 주세요.[/bold yellow]")
        return

    done_df["minutes"] = pd.to_numeric(done_df["minutes"], errors="coerce").fillna(0).astype(int)

    # 1. Pandas로 과목별 총 공부 시간 및 세션 수 집계
    subject_summary = (
        done_df.groupby("subject", as_index=False)
        .agg(sessions=("task", "count"), total_minutes=("minutes", "sum"))
        .sort_values(by="total_minutes", ascending=False)
    )

    # 2. Rich Table로 과목별 통계 출력
    table = Table(title="\n📊 과목별 누적 학습 통계", header_style="bold magenta")
    table.add_column("과목명", style="cyan", justify="left")
    table.add_column("완료 세션 수", justify="right")
    table.add_column("총 학습 시간 (분)", style="bold green", justify="right")

    for _, row in subject_summary.iterrows():
        table.add_row(
            str(row["subject"]),
            f"{row['sessions']}회",
            f"{row['total_minutes']}분",
        )

    console.print(table)
    console.print(f"전체 누적 학습 시간: [bold yellow]{done_df['minutes'].sum()}분[/bold yellow]\n")

    # 3. Pandas로 날짜별 공부 시간 집계 후 Plotext 막대그래프 출력
    daily_summary = (
        done_df.groupby("date", as_index=False)["minutes"]
        .sum()
        .sort_values(by="date")
    )

    dates = daily_summary["date"].astype(str).tolist()
    minutes_list = daily_summary["minutes"].tolist()

    plt.clf()
    plt.bar(dates, minutes_list, color="cyan", width=0.4)
    plt.title("일자별 공부 시간 추이 (단위: 분)")
    plt.xlabel("날짜")
    plt.ylabel("학습 시간 (분)")
    plt.plotsize(65, 16)
    plt.show()
