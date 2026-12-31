# 세계 AI 영상 기법 총정리

조사일 2026-12-31 · 까치AI스튜디오용

**근거 표시**
- **[공식]** 만든 회사의 공식 글을 직접 읽음
- **[원문]** 도구를 파는 회사나 제작자의 안내서를 직접 읽음 (만든 회사가 아닐 수 있음)
- **[검색]** 검색 결과 요약으로 확인. 업체 블로그가 많아 숫자는 바뀌거나 틀릴 수 있음
- **[기본]** 오래 써 온 일반 영화 기법

AI 도구는 빨리 바뀝니다. 이 문서는 널리 쓰이는 기법을 모은 것이며, 세상의 모든 기법을 담은 것은 아닙니다.

## 1. 인물과 장소를 똑같이 유지하기

| 기법 | 쉬운 설명 | 우리 드라마에 쓰기 | 근거 |
|---|---|---|---|
| 인물 시트 | 앞, 옆, 뒤 모습을 한 장에 모은 기준 그림 | 도윤, 시우를 한 장씩 고정 | 검색 |
| 참조 이미지로 만들기 (Ingredients, Elements) | 인물, 장소, 물건 사진을 재료처럼 넣기 | 도윤 + 시우 + 공방 사진 | 공식 |
| 참조마다 역할 하나 | "이미지 1은 얼굴, 영상 1은 움직임"처럼 적기. 가져오지 말 것(배경, 자세)도 적기 | 얼굴과 역할이 바뀌는 것을 줄임 | 공식(Kling), 원문 |
| 첫 화면 자리 고정 | 누가 어디에 앉아 어디를 보는지 시작 위치부터 적기 | 도윤 왼쪽, 시우 오른쪽 | 원문 |
| 의상을 시트에 넣기 | 옷을 글이 아니라 그림으로 고정 | 장면별 의상 시트 | 검색 |
| 장소 시트 | 같은 장소 사진을 계속 사용 | 공방, 집무실, 식당 | 검색 |
| 원본으로 돌아가기 | 앞 영상만 계속 이어 쓰지 말고 매번 기준 그림도 넣기 | 얼굴이 조금씩 변하는 것을 줄임 | 검색 |
| 목소리 고정 | 인물마다 목소리 하나를 묶기 | 도윤, 시우 목소리 | 공식(Kling) |

## 2. 장면을 만들고 잇기

| 기법 | 쉬운 설명 | 우리 드라마에 쓰기 | 근거 |
|---|---|---|---|
| 이미지 먼저, 영상 나중 (I2V) | 첫 장면 그림을 확인한 뒤 움직이기 | 비용을 아끼는 기본 순서 | 공식, 검색 |
| 첫 화면·끝 화면 지정 | 시작 그림과 끝 그림을 주고 사이를 채우기 | 고개 돌리기, 손 잡기 | 공식 |
| 마지막 화면 잇기 | 앞 컷의 끝 화면을 다음 컷의 시작으로 쓰기 | 이어지는 산책 | 검색 |
| 멀티샷 | 한 번에 여러 컷 만들기 | 짧은 대화 장면 | 공식(Kling), 원문 |
| 초 단위 지시 | "0~2초, 2~4초"로 행동 나누기 | 대사 → 침묵 → 반응 | 공식 |
| 영상 길이 늘리기 | 만든 영상을 뒤로 이어 가기 | 여운이 필요한 끝 장면 | 검색 |
| 원인 먼저, 반응 나중 | "놀란다"가 아니라 "소리를 듣는다 → 본다 → 놀란다"로 적기 | 비밀을 듣는 도윤 | 원문 |
| 콘티 이미지 | 컷마다 그림을 먼저 그려 순서 확인 | 영상 전에 흐름 점검 | 검색 |
| 어려운 동작 쪼개기 | 키스, 몸싸움, 접촉은 여러 컷으로 나누기 | 손 → 얼굴 → 반응 | 검색 |

## 3. 움직임과 카메라를 정확히 조종하기

| 기법 | 쉬운 설명 | 우리 드라마에 쓰기 | 근거 |
|---|---|---|---|
| 카메라가 움직일 때를 정하기 | "손이 닿으면 그때 다가간다"처럼 사건과 묶기 | 손끝이 닿은 뒤 돌리 인 | 원문 |
| 한 컷에 카메라 움직임 하나 | 움직임을 섞지 않기 | 돌리 인만, 또는 트래킹만 | 검색 |
| 모션 컨트롤 | 참고 영상의 동작을 인물에게 옮기기 | 앞머리를 쓸어 올리는 습관 | 검색 |
| 연기 옮기기 (Act-Two 등) | 내가 연기한 영상의 표정과 몸짓을 인물에게 옮기기 | 말로 설명하기 어려운 감정 | 검색 |
| 참고 영상으로 카메라 따라 하기 | 원하는 카메라 길을 영상으로 보여 주기 | 두 사람을 도는 카메라 | 원문 |
| 3D 회색 상자 미리보기 | 블렌더에서 단순한 모형으로 카메라 길을 만든 뒤 AI에 넣기 | 복잡한 이동 장면 | 검색 |
| 깊이·자세 지도 | 거리와 뼈대 정보로 정밀하게 조종 | 전문가용, 난이도 높음 | 검색 |

## 4. 화면에 쓰는 영화 기법

| 묶음 | 기법 |
|---|---|
| 화면 크기 | 와이드, 미디엄, 클로즈업, 익스트림 클로즈업, 인서트, 매크로 |
| 카메라 위치 | 눈높이, 로우 앵글, 하이 앵글, 어깨너머(OTS), 인물 시점(POV) |
| 카메라 이동 | 돌리 인·아웃, 트래킹, 팬, 틸트, 크레인, 아크(빙 돌기), 핸드헬드 |
| 렌즈 | 35mm, 50mm, 85mm, 얕은 심도, 랙 포커스 |
| 빛 | 창가 자연광, 역광, 골든 아워, 네온, 어두운 조명 |
| 편집 | 숏 리버스 숏, 매치 컷, J컷(소리 먼저), L컷(소리 남기기), 점프 컷, 몽타주, 교차 편집, 휩 팬 |

근거: [기본]. 카메라, 구도, 렌즈 용어를 프롬프트에 쓰는 방법은 [공식] 구글 Veo 안내서에도 있습니다.

## 5. 대사와 소리

| 기법 | 쉬운 설명 | 근거 |
|---|---|---|
| 소리까지 한 번에 만들기 | 대사, 효과음, 주변 소리를 영상과 함께 생성 | 공식, 검색 |
| 따옴표 대사 | 말할 문장을 따옴표 안에 적기 | 공식 |
| 효과음과 주변 소리 따로 적기 | `SFX:` 와 `Ambient noise:` 로 나누기 | 공식 |
| 말하는 사람 지정 | 누가, 어느 나라 말로, 어떤 말투로 말하는지 적기 | 공식(Kling) |
| 목소리 먼저, 입 모양 나중 | 녹음을 먼저 만들고 입을 맞추기 | 검색 |
| AI 더빙 | 다른 나라 말로 바꾸기 | 검색 |

내레이션은 영상 프롬프트에 넣지 않고 편집에서 넣으세요. (사장님 제작 지시서 규칙)

## 6. 만든 영상을 고치기

| 기법 | 쉬운 설명 | 근거 |
|---|---|---|
| **틀린 부분만 고치기 (Region edit)** | Seedance 2.5에서 전체를 다시 만들지 않고 한 부분만 수정 | 원문 |
| **영상을 영상으로 고치기 (Runway Aleph 2)** | 움직임과 화면은 두고 옷, 색, 배경 하나만 바꾸기. 2~30초, 1080p까지 | 원문 |
| 조명 바꾸기 (Relight) | 낮과 밤, 빛의 방향 바꾸기 | 검색 |
| 물건 넣기·빼기 | 필요 없는 물건 지우기 | 공식, 검색 |
| 화면 넓히기 (Outpaint) | 가로를 세로로, 세로를 가로로 | 기본 |
| 화질 올리기 | 작은 영상을 크게, 선명하게 | 검색 |
| 플라스틱 느낌 줄이기 | 화질 올리기 → 색 맞추기 → 약한 흐림과 필름 입자 순서 | 검색 |

**6화에 바로 쓸 곳:** 연기는 좋은데 옷만 틀린 컷은 다시 만들지 말고 고치기를 먼저 시험하세요. 고치기도 비용이 들고, 얼굴이 바뀐 컷까지 잘 고쳐지는지는 확인하지 못했습니다. 한 컷만 먼저 시험하세요.

```
Change only [SI-WOO]'s [wrong outfit] to [correct outfit].
Keep both faces, hair, acting, lip movement, camera, framing, lighting and background exactly as in the source.
```

## 7. 세계의 제작 방식

- **중국 AI 숏드라마:** 대본 → 인물·기준 그림 → 콘티 → 영상 → 목소리·음악 → 편집 → 자막 순서입니다. 한 작품에서 콘티 그림 약 1,700장을 만들어 95장만 골랐다는 보도가 있습니다. [검색]
- **한국:** 감정 연기와 대사는 실제로 찍고, 공연 무대와 배경은 AI로 만드는 혼합 제작 사례가 있습니다(김성수 감독 〈웜 트레인〉). 제작비 50만 원, 약 3주로 만든 단편 사례도 보도되었습니다(안태진 감독 〈재난문자2: 지하철〉). [검색]
- **세로 숏드라마:** 첫 3초에 강한 표정이나 대사, 얼굴과 상반신 위주 화면, 마지막 5~15초에 궁금증. 한 편은 보통 60~90초입니다. [검색]
- **미국·유럽 AI 영화제:** 수상작은 확인했지만 제작 방법은 대부분 공개되지 않았습니다. [검색]

## 8. 우리 드라마에 추천하는 7가지

1. 인물 시트와 의상 시트
2. 이미지 먼저, 영상 나중
3. 참조마다 역할 하나
4. 한 컷에 카메라 움직임 하나
5. 초 단위로 대사 → 침묵 → 반응
6. 접촉 장면은 손 → 얼굴 → 반응으로 쪼개기
7. 화질 → 색 → 필름 입자 순서로 마무리

### 바로 쓰는 예시 (멀티샷)

```
IMAGE 1 is DO-YUN only (dark coat, screen left). IMAGE 2 is SI-WOO only (cream knit, screen right). Exactly two adult men.
[00:00-00:03] Insert close-up: their fingertips touch on a perfume blotter, then pause.
[00:03-00:06] Eye-level 85mm close-up of DO-YUN, lips closed, his breath catches. Static camera.
[00:06-00:10] Reverse close-up of SI-WOO. Only SI-WOO speaks, in natural Korean: "[대사]"
[00:10-00:12] Back to DO-YUN, silent reaction, very slow dolly-in.
SFX: soft paper rustle. Ambient noise: quiet perfume workshop. No music, no on-screen text.
Keep faces, outfits and screen positions unchanged.
```

옷은 예시입니다. 6화 의상표에 맞게 바꾸고, 길이는 쓰는 도구의 한도에 맞추세요.

## 9. 올릴 때 AI 표시

- **인스타그램:** 진짜처럼 보이는 AI 영상은 표시해야 하고, 표시하지 않으면 추천에서 빠질 수 있다고 여러 글이 전합니다. [검색]
- **유튜브:** 실제와 분간이 어려운 AI 영상은 반드시 공개해야 합니다. 유튜브 스튜디오의 "속성 → AI 사용"에서 "예"를 고릅니다. 공개해도 시청자층이나 수익 창출 자격에는 영향이 없다고 합니다. 계속 숨기면 영상 삭제나 파트너 프로그램 정지를 받을 수 있습니다. [공식]
- **한국 AI 기본법:** 2026년 1월 22일 시행. 표시 의무는 주로 AI 서비스를 제공하는 회사에 있고, AI를 도구로 쓰는 제작자는 직접 대상이 아니라는 해설이 있습니다. 법률 조언은 아닙니다. [검색]

우리 드라마는 진짜 사람처럼 보이므로 **AI 표시를 켜고 올리는 것을 권합니다.**

## 10. 출처

- [구글 Veo 3.1 공식 프롬프트 안내](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1) (직접 읽음)
- [Kling 3.0 안내 (fal)](https://blog.fal.ai/kling-3-0-prompting-guide) · [Kling 3.0 Omni 공식 안내](https://kling.ai/blog/kling-video-3-omni-reference-workflows-multi-element) (직접 읽음)
- [Seedance 2.5 안내 (Higgsfield)](https://higgsfield.ai/blog/seedance-2-5-prompting-guide) (일부 직접 읽음) · [Seedance 2.5 안내 (fal)](https://fal.ai/learn/devs/seedance-2-5-prompting-guide) (일부 직접 읽음) · [Seedance 2.5 안내 (Luma)](https://lumalabs.ai/learning-center/articles/seedance-2-5-complete-guide) · [Seedance 예시 (Jutsu Studio)](https://jutsustudio.com/blog/seedance-prompts/) · [참조 안내 (Seedance.tv)](https://www.seedance.tv/blog/seedance-2-5-reference-guide)
- [인물 일관성, 첫·끝 화면 (Kittl)](https://www.kittl.com/blogs/ai-video-character-consistency-workflow/) · [멀티샷 (AI Magicx)](https://www.aimagicx.com/blog/ai-multi-shot-video-character-consistency-2026)
- [Runway Act-Two 도움말](https://help.runwayml.com/hc/en-us/articles/42311337895827) · [Runway Aleph 2 편집](https://runware.ai/docs/models/runway-aleph-2-0/guides/editing-video.md) (일부 직접 읽음)
- [블렌더 미리보기 (Flick)](https://flick.art/blog/blender-ai-filmmaking) · [깊이 지도 (DEV)](https://dev.to/neeraj_sharma_757fbb49aa7/make-ai-video-follow-your-camera-a-tested-blender-script-for-depth-guided-video-models-5890)
- [후반 작업 순서 (invideo)](https://invideo.io/faq/what-is-the-correct-post-production-order-for-ai/)
- [AI 숏드라마 한국어 안내 (Krea)](https://www.krea.ai/blog/ko/kling-4-microdrama-guide) · [시즌 제작법 (ScreenWeaver)](https://www.screenweaver.ai/ko/blog/ai-short-drama)
- [중국 AI 드라마 분석](https://copyplaybook.substack.com/p/chinas-ai-dramas-cost-almost-nothing) · [Sixth Tone](https://www.sixthtone.com/news/1018935/inside-the-chinese-ai-studio-shrinking-short-drama-crews-to-one)
- [김성수 감독 사례](https://www.businesskorea.co.kr/news/articleView.html?idxno=278636) · [안태진·박동화 감독 등 국내 사례](https://m.dailian.co.kr/news/view/1668184/%E2%80%9CAI-%EB%8F%84%EA%B5%AC%EC%82%BC%EC%95%84%E2%80%9D-%EB%A8%B8%EB%A6%BF%EC%86%8D-%EC%83%81%EC%83%81%EB%A0%A5-%EC%8A%A4%ED%81%AC-2026)
- [세로 드라마 후킹 (invideo)](https://invideo.io/blog/ai-micro-drama-hooks-cliffhangers/)
- [유튜브 고객센터: 생성형 AI 콘텐츠 공개](https://support.google.com/youtube/answer/14328491?hl=ko) (직접 읽음)
- [인스타 AI 표시 (PetaPixel)](https://petapixel.com/2026/12/03/ai-generated-photos-that-look-real-now-require-a-label-on-instagram/) · [한국·유튜브 표시 규칙 (ELBA)](https://www.elbacorp.com/en/blog/ai-video-labeling-rules-guide) · [AI 기본법과 콘텐츠 (신앤김)](https://www.shinkim.com/eng/media/newsletter/3190)
