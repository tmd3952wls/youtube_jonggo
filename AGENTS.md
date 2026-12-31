# 전당포 사나이들 쇼츠 자동 제작 지침 (1분냠냠 — 무수정 원샷 완성 기준)

## 1. 소통 및 진행 원칙
- **무조건 쉬운 한국어로만** 소통한다 (영어 전문용어 남발 금지).
- 사용자에게 일일이 옵션을 묻지 말고, 에이전트가 조회수 높은 레전드 에피소드와 최적의 연출을 직접 결정해서 **처음부터 끝까지 한 번에 완성**한다.
- 완성본은 채팅방에 올리지 말고 **`tools/qa_check.py` 9대 검수 통과 + 시각 검수 확인 후 `60SEC_YOUTUBE_AUTO_SHORT/tools/youtube_upload.py --schedule auto`로 유튜브 채널 '1분냠냠'에 올리되, 하루 1개씩 오후 4~5시 사이 무작위 시각에 공개되도록 예약**한다. (영상 파일도 고정댓글도 메일로 보내지 않는다. **고정댓글은 쓰지 않는다** — 2026-12-01 사용자 요청.)

## 2. 내레이션 음성 (필수 고정)
- 내레이션 음성은 무조건 **캡컷(CapCut)의 `'활기찬 바리톤'` 1.1배속**(`config.json` → `"provider": "capcut"`, `"voice": "vibrant_baritone"`)만 사용한다. 다른 TTS로 임의 변경 금지.
- 원클릭 자동 생성 명령어:
  ```powershell
  $env:PYTHONUTF8 = "1"
  python "C:\Users\tmd39\Desktop\youtube_jonggo\60SEC_YOUTUBE_AUTO_SHORT\tools\capcut_auto.py" --job <작업명> --voice vibrant_baritone
  ```
  (`capcut_voice.py make` 등록 → PC 캡컷 실행 → 자동 재생 일시정지 → 타임라인 전체 선택 → `'활기찬 바리톤'` 생성 완료 대기 → 종료 → `harvest` 1.1배속 `.wav` 수집까지 자동 수행)

## 3. 대본·자막·음성·효과음 황금 규칙
- 작업 폴더: `60SEC_YOUTUBE_AUTO_SHORT/jobs/<작업명>/`
- **제작 완료 주제 목록 (절대 중복 금지)**:
  `rolex_gmt`, `silver_hoard`, `mario_nes`, `vhs_trio`, `double_eagle`, `jordan_sneakers`, `pawn_auto`, `charizard_cards`, `apple1_computer`, `stradivarius_violin`, `faberge_spider`, `taj_mahal_treasure`, `hendrix_strat`, `superman_suit`, `patriots_ring`, `cash_rolls`, `ruth_bat`, `colt_paterson`, `declaration_copy`, `willy_wonka_props`, `dracula_book`, `saxon_helmet`, `fossil_egg`, `halo_xbox`, `civil_war_watch`, `viking_rings`, `longfellow_relics`, `soviet_jet`, `pistol_ring`, `million_katana`, `titanic_wreck`, `kunzite_gem`, `crutch_pistols`, `texas_currency`, `peace_dollar`, `chumlee_swords`, `beatles_guitar`, `ides_denarius`, `luciano_ring`, `nuke_keys`, `newton_book`, `monet_painting`, `key_gun`, `washington_suit`, `thirty_bill`, `spacelander_bike`, `harry_potter_book`, `booth_poster`, `disney_stock`, `cardinal_ring`, `shipwreck_gold`, `moon_flag`, `trap_gun`
- **총 영상 길이**: 반드시 **45~57초** 사이로 맞춘다 (권장 타깃 **50~53초**).
- **자막·음성 빈틈 제로 규칙**:
  - 처음(`0.00초`)부터 끝까지 **자막 사이 빈틈이 단 0.01초도 생기지 않게** 이전 자막 끝과 다음 자막 시작을 빈틈없이 이어 붙인다(화면에서 자막이 잠깐이라도 사라지거나 깜빡이면 안 됨).
  - `0.35초` 미만으로 너무 짧게 스쳐 지나가는 찰나 자막이 없도록 한다.
  - 원본 대사와 해설 음성 모두 **숨쉬는 구간·침묵 공백이 느껴지지 않도록** 단어 사이 쉼과 앞뒤 여백을 촘촘하게 잘라낸다. 특히 미국 방송 욕설 **삐처리(Bleep)** 구간이나 긴 침묵 구간은 `source_vocals.wav` 음량(RMS)을 사전 확인해 `drop_end_words` / `skip_words` 또는 어절 시간 보정으로 반드시 제거한다.
- **찰진 구어체 대사 & 큰 강조 자막(`{big}`) 1줄 원칙**:
  - 대사 번역은 `"14억원 내놔요!"`, `"2,100만원 쏴요!"`, `"어림도 없죠!"`, `"아 피 말리시네요!"`처럼 **상황에 딱 맞는 찰지고 재치 있는 구어체 티키타카**로 살려 보는 재미를 높인다.
  - 큰 강조 자막(`{big}` 또는 `[big:색상:...]`, `98px`)은 절대 2줄로 줄바꿈되지 않도록 화자 표시 제외 **공백 포함 8~9자 이내 한 줄**로만 작성한다.
- **참고 쇼츠 복제 대본('역할 지도' 방식)**: 사용자가 참고 쇼츠 링크를 주면, 그 쇼츠의 자막·해설을 시간순으로 받아 적고 사건마다 '역할'(훅 → 정체 → 구한 사연 → 확인 장면 → 가격 → 거절 논리 → 결말 반전 숫자)을 표로 만든 뒤, 새 주제 전사본에서 같은 역할의 대사를 찾아 그 자리에 넣는다. 해설 횟수·위치와 결말 공식도 참고 쇼츠와 똑같이 맞추되, 방송에 없는 말과 확인 안 된 숫자는 쓰지 않는다. (Hypit 스킬의 대본 방식만 채택 — 화면 조립은 기존 `make_short.py`만 사용. 자세한 절차는 `prompts/script_prompt.md`, 예시는 `docs/reference_clone_example.md`)
  - 이 방식은 **대본 흐름만** 바꾼다. 큰 강조 자막(`{big}`) 등 기존 자막 효과는 평소처럼 4~6장 그대로 넣는다.
- **영상 칸은 항상 꽉 채운다 (흐림 채움·검정 띠로 작게 보여 주기 금지)**: 모든 장면은 영상 칸(1080x1050)을 가득 채워 자른다. 얼굴이 안 잡히는 넓은 장면은 프로그램이 인물이 있는 쪽(작은 얼굴 → 움직임이 몰린 곳)으로 화면을 옮겨 잡는다(`shorts/faces.py` `focus_x`). `config.json` → `face.fit_wide: false`. 대본에 `"fit": true`는 쓰지 않는다.
- **컷 다양성 (사람 + 제품 + 일반인 사용 영상)**: 제품 클로즈업만 연달아 나오면 안 된다. 원본을 컷 단위로 훑어(`cuts.json` 기준 컷별 대표 화면 시트) **말하는 사람이 화면에 나오는 대사**를 우선 고르고, 내레이션 밑그림(`broll_t`)도 사람 장면과 제품 장면을 번갈아 쓴다. 제품 장면이 3컷 이상 연속되지 않게 한다. 또 영상마다 **일반인이 그 물건을 실제로 쓰는 영상을 2~3컷**(각 1초 남짓) 내레이션에 `ext`로 넣는다 — 무료 영상 사이트(Mixkit 등)에서 받아 `jobs/<작업명>/ext/`에 두고 `"ext": [{"file": "ext/x.mp4", "t": 초, "dur": 1.2}]`.
- **원본 배경음악 제거 및 B-roll 선정**:
  - 반드시 `shorts.render.ensure_vocals` (`tools/separate_vocals.py`)로 `source_vocals.wav`를 먼저 뽑아 방송 배경음악 충돌을 없앤다.
  - 내레이션 `broll_t` / `broll_id`는 방송 자막 팝업이 없는 깨끗한 물건 클로즈업 샷을 고르고, 내레이션 도중 카메라 컷이 튀지 않는 충분한 길이의 샷을 지정한다.
- **정확한 원화 표기**: 흥정 접전 구간의 미세한 금액 차이가 반올림으로 뭉개지지 않도록 정확한 원화(`2,380만원`, `2,240만원`, `2,170만원`, `1억5,526만원` 등)를 직접 적는다.
  - **원화는 띄어쓰기 없이 붙여 쓴다**: `7억5천만원` (❌ `7억 5천만 원`). 자막·업로드 정보 모두 같다.
  - **금액과 `원`은 반드시 같은 자막·같은 줄**에 둔다. `원`이 다음 자막 문장이나 다음 줄로 떨어지면 안 된다 (❌ `9억8천만` | `원이요!`).
  - `tools/qa_check.py`가 띄어쓰기와 `원` 분리를 자동으로 잡아낸다 (`[원화 띄어쓰기]`, `[원화 '원' 분리]`).
- **효과음(`assets/sfx_pack/`)**:
  - 한 영상 안에서 **같은 효과음 파일 중복 사용 금지**(모두 서로 다른 파일로 배치).
  - **마지막 마무리 내레이션 구간에는 효과음을 절대 넣지 않는다 (`"sfx": null`)**.
- **마무리 뒷이야기 (필수, 2026-12-01 사용자 요청)**: `고정댓글에 뒷이야기` 안내 자막은 **쓰지 않는다**. 결과 한 줄(예: `결국 거래 불발`) 다음, 영상 **맨 끝에 뒷이야기 내용을 직접 말해 주는 해설을 3~5초**(보통 2문장, 각 `"epilogue": true`, `sfx: null`) 넣는다. 예: `진짜 미개봉이면 [green:3,500만원]` → `재포장이라 고작 [red:3만5천원]이래요`. 방송·조사로 확인된 내용만 쓴다. 고정댓글(`pinned_comment`)은 비워 두고 `_고정댓글.txt`도 만들지 않는다. `tools/qa_check.py`가 `[고정댓글 안내 금지]`·`[마무리 뒷이야기 누락]`·`[마무리 뒷이야기 길이]`로 잡는다.

## 4. 자동 품질 게이트 검수 · 유튜브 공개 예약 업로드 · 깃허브 푸시
1. `python make_short.py render "jobs/<작업명>"` 실행 시 자동으로 돌아가는 **`tools/qa_check.py`에서 `[자동 품질 검수 통과 9/9]`** 확인 + `tools/verify_sync.py` 싱크 확인.
   - **구도 검토 (필수, 2026-11-22 사용자 지적)**: 말하는 사람 얼굴은 화면 **가운데(조금 위)**에, 제품은 **통째로** 보여야 한다. 자동 얼굴 인식은 옆모습·모자·특이한 머리를 자주 놓친다. 렌더 뒤 `python tools/framing_sheet.py jobs/<작업명>`(원본 화면 + 자르는 영역 빨간 상자, `qa_framing_N.jpg`)과 `python tools/frame_sheet.py <작업명> jobs/<작업명>/qa_frames.jpg`(완성 화면 조각 전부)를 **모두 눈으로 보고**, 얼굴이 가장자리로 잘리거나 엉뚱한 곳(벽·쿠션·인형)을 잡은 조각은 `plan.json`의 `"framing": [{"from": 원본초, "to": 원본초, "cx": 0~1, "cy": 0~1, "h": 0~1}]`로 고쳐 다시 렌더한다(사람 `h` 0.7~0.78, 제품·넓은 장면 `h` 1.0). 훅과 마무리 내레이션 밑그림은 **제품 전체가 보이는 장면**(가능하면 사람이 들고 있는 장면)으로 고른다. 예시: `jobs/ruth_bat/plan.json`.
   - **말하는 사람 얼굴 (필수, 2026-11-26 사용자 지적)**: 대사가 나오는 동안에는 **그 말을 하는 사람의 얼굴**이 화면에 있어야 한다. 원본 방송이 그 대사에 듣는 사람·물건을 비추는 구간이면 그 대사(줄)는 쓰지 않거나 얼굴이 나오는 부분까지만 쓴다(`to_id`를 줄이거나 `drop_end_words`). `qa_frames.jpg`에서 대사 자막이 있는 칸마다 화자 얼굴이 맞는지 하나씩 대조한다. 화자가 화면에 있는데 구도만 빗나간 경우는 `framing`으로 고친다.
   - **입모양 싱크 (필수, 2026-11-22 사용자 지적)**: 대사 화면은 반드시 소리와 **같은 원본 시각**의 화면이어야 한다. 화면만 늘리거나 다른 구간을 끼워 넣지 않는다(`config.json` → `render.lip_sync_strict` 기본 켬, 끄지 않는다). 렌더 뒤 `python tools/lipsync_check.py jobs/<작업명>`을 돌려 `어긋남 0개`를 확인한다. 검수 출력에 `입모양 싱크 OK`가 없거나 `[입모양 싱크]` 경고가 있으면 업로드하지 않는다.
2. 자동 저장된 시각 검수 시트(`jobs/<작업명>/qa_big_cards.jpg`, `qa_transitions.jpg`)를 직접 눈으로 확인(경고가 1건이라도 있으면 발송 전 즉시 수정·재렌더).
2-1. **Vmake 화질 업그레이드 (유튜브 업로드 직전)**: `python "60SEC_YOUTUBE_AUTO_SHORT/tools/vmake_upscale.py" --video jobs/<작업명>/final.mp4 --out jobs/<작업명>/final_4k.mp4 --model fast` 실행 → **FAST 모델 4K**로 변환·다운로드 (보통 3~5분, 2160x3840 확인. `--model quality`로 바꿀 수 있음). 업그레이드된 영상을 `<한글이름>.mp4`로 저장해 유튜브에 올린다. 로그인은 전용 크롬 프로필(`.vmake_chrome`, 일반 크롬, '이전 상태로 다시 열기' 켜짐)에 유지된다. 크롬은 **화면 밖에 떠서 백그라운드로** 일하고, 로그인이 풀렸을 때만 창이 화면에 나타나니 `LOGIN_NEEDED`가 나오면 사용자에게 그 창에서 로그인만 부탁한다(`--login`으로 직접 꺼낼 수도 있음). **로그인이 풀리면(`LOGIN_NEEDED`) 다른 작업보다 먼저 사용자에게 바로 알린다.** 이 크롬은 모든 세션이 함께 쓰는 공용 창이므로(포트 9333) 끄거나 남의 탭을 닫지 않는다. 네이버 2단계 인증은 절대 끄지 않는다(끄면 SMTP 애플리케이션 비밀번호가 사라져 `send_mail.py`가 멈춤). 결제·업그레이드 화면이 뜨면 멈추고 사용자에게 알린다.
3. `C:\Users\tmd39\Downloads\chatgpt 사진\<한글이름>.mp4`, `<한글이름>_업로드정보(제목·설명·태그).txt` 저장 후 `python "60SEC_YOUTUBE_AUTO_SHORT/tools/youtube_upload.py" --video "C:/Users/tmd39/Downloads/chatgpt 사진/<한글이름>.mp4" --name <한글이름> --schedule auto`로 **유튜브에 공개 예약 업로드**한다 (`UPLOAD_DONE: [SCHEDULED ...]` 확인).
   - **1일 1영상 공개 (2026-12-01 사용자 요청)**: 매일 **새벽 6시**에 제작을 시작하고(예약 작업 `daily-pawn-short`), 업로드는 `--schedule auto`로 한다 — 이미 예약된 날(`jobs/_publish_queue.json`) 다음 빈 날의 **오후 4:00~4:59 무작위 시각**에 공개로 예약된다. **하루에 공개되는 영상은 꼭 1개**, 여러 개를 한꺼번에 공개하지 않는다. 기존 영상을 고쳐 다시 올리면 옛 영상은 `tools/youtube_delete.py`로 지운다.
   - **채널별 크롬 분리**: Vmake는 공용 크롬(`.vmake_chrome`, 포트 9333), 유튜브 업로드는 1분냠냠 전용 크롬(`.yt_chrome`)에서만 한다. `CHANNEL_MISMATCH`가 나오면 올리지 말고 멈춘다.
   - 유튜브 로그인은 전용 크롬(`.yt_chrome`, 포트 9346 — 1분랭킹 채널 크롬이 9336을 쓰므로 겹치면 안 됨)에 유지된다. `LOGIN_NEEDED`가 나오면 `login_youtube.bat` 창에서 사용자에게 로그인만 부탁한다.
   - Vmake가 무료 횟수 소진·유료 벽·시간 초과로 4K를 못 만들면 결제하지 말고 **원본 화질(`final.mp4`)로 업로드**하고 그 사실을 보고한다.
   - **고정댓글 없음 (2026-12-01 변경)**: 고정댓글은 쓰지 않고 메일도 보내지 않는다. (`send_mail.py`는 사용자가 따로 부탁할 때만.)
   - 영상 파일을 메일로 보내는 것(`send_mail.py --job --video`, `naver_bigmail.py`)은 사용자가 따로 부탁할 때만 한다.
4. 위 제작 완료 주제 목록에 새 `<작업명>`을 추가하고 `https://github.com/tmd3952wls/youtube_jonggo.git` (`jonggo/main`)에 커밋 및 푸시한다 (`.env` 및 영상·음성 파일 제외).
5. **3일 지난 영상·소재 자동 정리 (2026-11-24 사용자 요청)**: 매 작업 마지막에 `python "60SEC_YOUTUBE_AUTO_SHORT/tools/cleanup_old.py" --apply`를 돌려, 3일 넘게 손대지 않은 작업의 영상·소리·그림·중간 파일과 `Downloads\chatgpt 사진`의 해당 영상·글 파일, Vmake가 `Downloads`에 남긴 4K 사본을 지운다. 대본 등 글자 파일(`plan.json`, `transcript*.json`, `research.json`)과 `_`로 시작하는 폴더는 남긴다. **유튜브에 올린 영상은 절대 지우지 않는다.**
