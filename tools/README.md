# 이미지 생성 스크립트

프로필 이미지와 README를 만드는 스크립트입니다. 일별 기여 수, 수상 내역, 머지된 PR 수는 `data.json`에서 읽습니다. 값을 수정하고 다시 실행하면 이미지와 README가 함께 갱신됩니다.

```
python tools/facade.py assets                    # 히어로 이미지
python tools/cards.py assets <스크린샷 폴더>        # 프로젝트 카드, 프로필 사진
python tools/readme.py                           # README.md, README.en.md
```

- 의존성: Python, fontTools, Shapely, Pillow
- 폰트: Noto Sans KR, DM Sans (SIL Open Font License 1.1). 텍스트는 아웃라인으로 변환되어 있어 뷰어에 폰트가 없어도 동일하게 표시됩니다.
- 스크린샷은 1280×764 뷰포트에서 2배율로 촬영합니다. 파일명은 `cards.py`의 `CARDS`를 참고하세요.
- 히어로 이미지에는 최근 34주만 표시됩니다.
