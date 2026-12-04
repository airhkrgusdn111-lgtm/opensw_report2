import csv
from datetime import date
from pathlib import Path
import questionary
import typer

from analytics import show_report
from timer import run_timer

app = typer.Typer(help="StudyTerm: 터미널 기반 인터랙티브 스터디 타이머")
CSV_PATH = Path("study_log.csv")


def load_rows() -> list[dict]:
    if not CSV_PATH.exists():
        return []
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save_rows(rows: list[dict]) -> None:
    fieldnames = ["date", "subject", "task", "minutes", "status"]
    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


@app.command()
def add():
    """새로운 공부 할 일(To-Do)을 등록합니다."""
    subject = questionary.text("과목명을 입력하세요 (예: 오픈소스SW):").ask()
    task = questionary.text("할 일 내용을 입력하세요:").ask()
    minutes = questionary.text("목표 시간(분)을 입력하세요:", default="25").ask()

    if not (subject and task and minutes and minutes.isdigit()):
        typer.echo("입력이 취소되었거나 올바르지 않습니다.")
        raise typer.Exit(code=1)

    rows = load_rows()
    rows.append({
        "date": date.today().isoformat(),
        "subject": subject.strip(),
        "task": task.strip(),
        "minutes": str(int(minutes)),
        "status": "todo",
    })
    save_rows(rows)
    typer.echo(f"[등록 완료] {subject} - {task} ({minutes}분)")


@app.command()
def start(demo: bool = typer.Option(False, "--demo", help="시연용 5초 단축 타이머 실행")):
    """등록된 할 일 중 하나를 화살표로 선택해 타이머를 시작합니다."""
    rows = load_rows()
    todos = [(idx, r) for idx, r in enumerate(rows) if r["status"] == "todo"]

    if not todos:
        typer.echo("진행할 할 일이 없습니다. 먼저 'python main.py add'로 등록해 주세요.")
        raise typer.Exit()

    choices = [
        questionary.Choice(
            title=f"[{r['subject']}] {r['task']} ({r['minutes']}분)",
            value=idx,
        )
        for idx, r in todos
    ]

    selected_idx = questionary.select("공부할 항목을 선택하세요:", choices=choices).ask()
    if selected_idx is None:
        raise typer.Exit()

    target = rows[selected_idx]
    run_timer(
        subject=target["subject"],
        task=target["task"],
        minutes=int(target["minutes"]),
        demo=demo,
    )

    rows[selected_idx]["status"] = "done"
    rows[selected_idx]["date"] = date.today().isoformat()
    save_rows(rows)
    typer.echo(f"[완료 기록] '{target['task']}' 학습이 저장되었습니다.")


@app.command()
def report():
    """누적 학습 통계 표와 일별 공부 시간 그래프를 출력합니다."""
    show_report(str(CSV_PATH))


if __name__ == "__main__":
    app()