# Hossam Scoop Bucket

Hossam 시리즈 앱을 윈도우의 [Scoop](https://scoop.sh/)으로 설치하는 저장소임. 맥은 [Homebrew 저장소](https://github.com/leekh4232/homebrew-tap)를 씀

## 처음 한 번 준비

Scoop이 없으면 PowerShell을 관리자 권한이 아닌 보통 창으로 열고 아래 두 줄을 실행함. 첫 줄은 내 계정에서 설치 스크립트를 실행할 수 있게 하는 설정이며, 물으면 `Y`를 입력함

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
```

이 저장소를 추가함. Scoop이 저장소를 받을 때 Git을 쓰므로, Git이 이미 있으면 첫 줄은 건너뜀

```powershell
scoop install git
scoop bucket add hossam https://github.com/leekh4232/scoop-bucket
```

## 설치

```powershell
scoop install hossam/hossam-repo-sync
```

마지막 이름만 아래 표의 이름으로 바꾸면 됨. 앱은 시작 메뉴의 「Scoop Apps」에서 엶

| 앱 | 하는 일 | 설치 이름 | 명령 |
| --- | --- | --- | --- |
| [Hossam Repo Sync](https://hossam.kr/apps/hossam-repo-sync/) | Git 저장소 여러 개를 한 창에서 동기화 | `hossam-repo-sync` | `hossam-repo-sync` |
| [Hossam Site Manager](https://hossam.kr/apps/hossam-site-manager/) | 로컬 개발 사이트 실행과 관리 | `hossam-site-manager` | `hsm` |
| [Hossam SoriAmp](https://hossam.kr/apps/hossam-soriamp/) | 클래식 스타일 음악 플레이어 | `hossam-soriamp` | |
| [Hossam Firewall](https://hossam.kr/apps/hossam-firewall/) | 막힌 포트의 원인 찾기와 방화벽 관리 | `hossam-firewall` | |
| [Hossam Firewall 명령](https://github.com/leekh4232/hossam-firewall#명령) | AI와 스크립트용 방화벽 명령 | `hossam-firewall-cli` | `hossam-firewall` |
| [Hossam Text2Epub](https://hossam.kr/apps/hossam-text2epub/) | Markdown·TXT 원고를 EPUB 전자책으로 변환 | `hossam-text2epub` | `txt2epub` |
| [Hossam Idea Board](https://hossam.kr/apps/hossam-idea-board/) | AI와 함께 생각을 정리하는 포스트잇 보드와 마인드맵 | `hossam-idea-board` | |

- 필요한 윈도우: Windows 10 이상 64비트. ARM용 Windows에서는 Repo Sync만 ARM64 파일로, 나머지는 x64 파일로 설치
- Firewall과 Idea Board: 화면을 그리는 [WebView2 런타임](https://developer.microsoft.com/microsoft-edge/webview2/) 필요. Windows 11에는 들어 있음
- Idea Board: 설치 파일을 푸는 7-Zip도 Scoop이 함께 설치

## 업데이트

앱을 완전히 끝낸 뒤 실행함. 트레이에 남아 있거나 AI 프로그램이 켜 둔 앱이 있으면 Scoop이 업데이트하거나 지우지 않고 알림

- Repo Sync, SoriAmp: 창을 닫아도 트레이에 남음. 트레이 아이콘을 오른쪽 클릭해 「종료」 선택
- Site Manager: 같은 방법으로 「모두 끄고 종료」 선택

```powershell
scoop update
scoop update hossam-repo-sync
```

Firewall을 뺀 앱은 앱 안의 자동 업데이트로 받아도 됨. 이때 `scoop list`에는 이전 버전이 보이며, 다음 `scoop update`에서 맞춰짐

## 삭제

앱 안에서 로그인할 때 자동으로 켜기와 AI(MCP) 등록을 먼저 끄고, 앱을 끝낸 뒤 실행함. 설정은 지우지 않음

```powershell
scoop uninstall hossam-repo-sync
```

## 직접 내려받아 쓰던 앱

- Repo Sync, Site Manager, SoriAmp, Firewall, Text2Epub: 앱을 끝내고 Scoop으로 설치한 뒤 이전 파일이나 폴더 삭제. 설정은 프로그램 폴더 밖에 있어 그대로 이어짐. 자동으로 켜기와 AI(MCP) 등록은 이전 자리를 가리키므로 새 앱에서 다시 등록
- Idea Board: Windows 설정의 앱 목록에서 먼저 제거한 뒤 설치. 제거할 때 앱 데이터를 함께 지우는 항목은 고르지 않음. 제거하지 않으면 Scoop 설치가 멈춤

## 넣지 않은 앱

[Hossam App Manager](https://hossam.kr/apps/hossam-app-manager/)는 휴대용 앱을 모아 둔 폴더에 exe를 넣고 쓰는 앱임. Scoop은 버전마다 프로그램 폴더를 새로 만들고 이전 폴더를 정리하므로, 그 폴더에 넣은 앱이 함께 지워질 수 있어 직접 내려받아 씀

## 새 버전 반영

GitHub Actions가 하루 한 번(한국 시각 05:47 무렵) 앱마다 최신 릴리스를 보고 `bucket/`의 `version`, `url`, `hash`를 고쳐 push함. 바로 반영하려면 Actions 화면에서 「앱 버전 갱신」을 실행함

- 릴리스 태그는 `v0.1.0` 형식이어야 하고, 릴리스 파일의 이름이 바뀌면 `bucket/<설치 이름>.json`의 `autoupdate`를 직접 고쳐야 함
- 저장소에 60일 동안 활동이 없으면 GitHub이 예약 실행을 끔. Actions 화면에서 다시 켤 수 있음

## 새 앱 추가

첫 릴리스를 공개한 뒤 진행함

1. 비슷한 앱의 `bucket/*.json`을 `bucket/<앱 저장소 이름>.json`으로 복사. exe 하나는 `hossam-text2epub`, zip은 `hossam-soriamp`, 설치 프로그램(Tauri NSIS)은 `hossam-idea-board`
2. `version`을 `0`으로 두고 설명, 주소, `shortcuts`, `bin`, `checkver`, `autoupdate` 수정
3. `python3 .github/scripts/update_manifests.py`로 최신 버전, 주소, 해시 채우기. 로그인한 `gh` 필요
4. 위의 표에 앱 추가

앱마다 먼저 확인할 것이 있음

- 데이터 자리: 실행 파일 옆에 두는 앱은 `persist` 필요. 사용자가 프로그램 폴더에 파일을 넣는 앱은 제외
- 자체 업데이트: 파일만 바꾸면 그대로 사용. 프로그램 폴더를 통째로 바꾸면 `hossam-site-manager`처럼 폴더를 한 단계 아래에 두기
- ARM용 Windows: x64 파일만 있는 앱을 `#/dl.7z`로 풀 때는 `depends`에 `main/7zip` 명시
