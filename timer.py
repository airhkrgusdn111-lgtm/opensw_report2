import time


def run_timer(subject: str, task: str, minutes: int, demo: bool = False) -> None:
    """
    지정된 시간 동안 카운트다운을 수행하고 종료 시 데스크톱 알림을 보냅니다.
    - demo=True 일 때는 발표 시연용으로 5초만 카운트다운합니다. 시연 영상 녹화시 사용.
    """
    total_seconds = 5 if demo else minutes * 60

    # =========================================================================
    # TODO [박세연 담당 - 브랜치: feat/timer]
    # 1. rich.progress.Progress 를 사용해 남은 시간과 진행률 바(BarColumn 등)를 실시간 출력하세요.
    # 2. 카운트다운이 끝나면 plyer.notification.notify() 로 OS 데스크톱 알림을 띄우세요.
    #    (예: title="StudyTerm 타이머 종료", message=f"[{subject}] {task} 완료!")
    # =========================================================================

    # 아래 임시 코드는 기능 구현 후 삭제하세요.
    print(f"[임시 타이머 시작] {subject} - {task} ({total_seconds}초 대기)")
    time.sleep(total_seconds)
    print("[임시 타이머 종료]")