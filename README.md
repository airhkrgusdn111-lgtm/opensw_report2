# StudyTerm

StudyTerm은 터미널에서 학습 계획을 등록하고, 집중 타이머로 학습한 뒤, 과목별·날짜별 학습 시간을 확인할 수 있는 CLI 프로그램입니다.

## 팀 구성원 및 역할

- **곽현우 (2401410)**: 팀장, 전체 아키텍처 설계, `main.py` 개발 및 GitHub 저장소 관리
- **박세연 (2500071)**: 집중 타이머 모듈(`timer.py`) 개발, 시연 영상 제작 및 발표
- **이민재 (2500126)**: 학습 통계 분석 모듈(`analytics.py`) 개발 및 발표 자료 제작

## 설치 및 실행

### 1. 패키지 설치

프로젝트 폴더(`main.py`가 있는 위치)에서 다음 명령을 실행합니다.

```bash
python -m pip install -r requirements.txt
```

### 2. 학습 계획 등록

과목명, 학습 내용, 목표 시간을 입력합니다.

```bash
python main.py add
```

### 3. 집중 타이머 실행

등록된 학습 항목을 선택해 타이머를 시작합니다.

```bash
python main.py start
```

시연할 때는 `--demo` 옵션으로 5초 타이머를 실행할 수 있습니다.

```bash
python main.py start --demo
```

### 4. 학습 통계 확인

`study_log.csv`에 저장된 완료 기록을 바탕으로 과목별 학습 시간 통계표와 날짜별 학습 시간 막대그래프를 터미널에 표시합니다.

```bash
python main.py report
```

## 사용한 오픈소스 라이브러리

- **Typer**: CLI 명령(`add`, `start`, `report`)과 옵션 처리
- **Questionary**: 대화형 텍스트 입력 및 방향키를 이용한 학습 항목 선택
- **Rich**: 타이머 진행률 표시 및 과목별 통계표 출력
- **Plyer**: 타이머 종료 시 데스크톱 알림 전송
- **pandas**: `study_log.csv`의 기록 필터링 및 과목별·날짜별 학습 시간 집계
- **Plotext**: 별도 GUI 창 없이 터미널에 날짜별 학습 시간 막대그래프 출력
