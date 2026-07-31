# 랜덤 비밀번호 생성기

Python `tkinter`로 만든 GUI 기반 랜덤 비밀번호 생성기입니다.
영문 대소문자, 숫자, 특수문자를 조합해 원하는 길이(1~100자리)의 비밀번호를 무작위로 생성합니다.

## 스크린샷

<img width="394" height="225" alt="image" src="https://github.com/user-attachments/assets/1d9c44ea-1af2-452d-9e06-ec6509a20e98" />
<img width="394" height="226" alt="image" src="https://github.com/user-attachments/assets/8ca5a257-ae39-424a-96e4-178e4d7c103f" />
<img width="394" height="223" alt="image" src="https://github.com/user-attachments/assets/6b9b8c1d-ce39-4a92-b9f5-4043a58181e9" />
<img width="394" height="221" alt="image" src="https://github.com/user-attachments/assets/415c9c40-e35c-432e-8539-5953cdc6b5fc" />
<img width="394" height="221" alt="image" src="https://github.com/user-attachments/assets/2cb7ef4d-70cb-4e15-b1ba-474cbdc822b3" />






## 주요 기능

- 1~100자리 사이에서 원하는 길이의 비밀번호 생성
- 영문 대소문자 + 숫자 + 특수문자를 조합한 완전 랜덤 생성 (`random.choice`)
- 생성된 비밀번호는 Entry 창에 표시되어 마우스로 바로 드래그/복사 가능
- 잘못된 입력(문자, 음수, 100자리 초과 등)에 대한 예외 처리 및 안내 메시지 표시
- Enter 키로도 비밀번호 생성 가능 (버튼 클릭 없이)
- Reset 버튼으로 입력값 및 결과 초기화

## 실행 방법

```bash
python GUI_random_pw_github.py
```

### 요구 사항

- Python 3.x
- `tkinter` (Python 표준 라이브러리에 기본 포함되어 있어 별도 설치가 필요 없습니다)

> 일부 Linux 배포판에서는 `tkinter`가 기본 설치되어 있지 않을 수 있습니다.
> 이 경우 `sudo apt-get install python3-tk` 등으로 설치해주세요.

### 폰트 관련 참고사항

UI 폰트로 `나눔고딕`을 사용합니다. 시스템에 해당 폰트가 설치되어 있지 않으면
tkinter가 자동으로 기본 폰트로 대체하여 표시합니다 (정상 실행에는 문제 없습니다).

## 사용 방법

1. "암호 길이(숫자):" 입력창에 원하는 비밀번호 길이(1~100 사이 숫자)를 입력합니다.
2. `Enter` 버튼을 클릭하거나 키보드 Enter 키를 누릅니다.
3. "암호 생성:" 옆 입력창에 생성된 비밀번호가 표시됩니다. 클릭 후 드래그하여 복사할 수 있습니다.
4. `Reset` 버튼을 누르면 입력값과 결과가 모두 초기화됩니다.
5. `exit` 버튼을 누르면 프로그램이 종료됩니다.

## 예외 처리

| 입력 상황 | 동작 |
|---|---|
| 숫자가 아닌 값 입력 (예: `abc`) | "잘못입력하셨습니다!" 메시지 표시 |
| 0 이하 값 입력 (예: `0`, `-5`) | "정수만 입력가능합니다." 메시지 표시 |
| 100 초과 값 입력 | "100이하만 가능합니다." 메시지 표시 |

## 코드 구조

- `make_label_grid`, `make_entry_grid`, `make_button_grid`: `grid` 레이아웃 기반 위젯 생성 함수 (재사용을 위해 함수화)
- `make_password`: 입력값 검증 및 실제 비밀번호 생성 로직
- `reset_button`, `exit_button`: 초기화 및 종료 처리

## 피드백
사용해보시고 불편한 점이나 버그 발견하시면 댓글 부탁드립니다!
