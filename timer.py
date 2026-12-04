import time
from plyer import notification
from rich.console import Console
from rich.progress import BarColumn, Progress, TextColumn

console = Console()


def run_timer(subject: str, task: str, minutes: int, demo: bool = False) -> None:
    """
    지정된 시간 동안 카운트다운을 수행하고 종료 시 데스크톱 알림을 보냅니다.
    - demo=True 일 때는 발표 시연용으로 5초만 카운트다운합니다.
    """
    total_seconds = 5 if demo else minutes * 60
    ticks = total_seconds * 10  # 0.1초 단위 갱신으로 부드러운 진행률 바 표현

    console.print(f"\n[bold cyan]▶ 학습 시작:[/bold cyan] [{subject}] {task}")

    with Progress(
        TextColumn("[bold blue]{task.description}"),
        BarColumn(bar_width=35),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TextColumn("• 남은 시간: [bold yellow]{task.fields[remaining]}[/bold yellow]"),
        console=console,
    ) as progress:
        timer_task = progress.add_task(
            description=f"{subject}",
            total=ticks,
            remaining=f"{total_seconds}초",
        )

        for step in range(ticks):
            time.sleep(0.1)
            rem_sec = max(0, total_seconds - (step + 1) // 10)
            mins, secs = divmod(rem_sec, 60)
            rem_text = f"{mins}분 {secs:02d}초" if mins > 0 else f"{secs}초"
            progress.update(timer_task, advance=1, remaining=rem_text)

    console.print("[bold green]✔ 집중 시간이 종료되었습니다![/bold green]")

    # OS 데스크톱 알림 발송 (알림 차단 환경 대비 예외 처리)
    try:
        notification.notify(
            title="StudyTerm 타이머 종료",
            message=f"[{subject}] {task} 학습을 완료했습니다!",
            app_name="StudyTerm",
            timeout=5,
        )
    except Exception as e:
        console.print(f"[dim](데스크톱 알림을 표시할 수 없는 환경입니다: {e})[/dim]")
