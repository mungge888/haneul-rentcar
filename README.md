# 하늘렌트카 · 랜딩페이지

사고대차 · 단기렌트 · 장기렌트를 한 페이지에서 비교하고 상담 신청까지 이어지는 렌트카 랜딩페이지입니다.
HTML + CSS + JS 인라인 단일 파일(`index.html`)이며 빌드·서버 없이 그대로 열립니다.

- **라이브: https://haneul-rentcar.vercel.app/**
- 저장소: `mungge888/haneul-rentcar` (Vercel 프로젝트 `haneul-rentcar`, `main` 자동 배포)

## 파일

```
index.html          # 페이지 전체 (HTML + CSS + JS 인라인)
assets/hero.jpg     # 히어로 배경
assets/cars/*.jpg   # 차량 9종
```

웹폰트는 jsDelivr의 Pretendard variable dynamic subset(CDN)을 씁니다. 로컬 폰트 파일은 저장소에 없습니다.

## 수정 방법

- 문구·디자인: `index.html`의 `<style>`·마크업 직접 수정
- 대표전화: `tel:` 링크와 표시 텍스트를 함께 바꾸기 (`000-0000-0000` 검색)
- 요금은 전부 예시 금액입니다. 실제 요금표로 교체하세요.
- 상담 신청 폼은 화면 검증 후 접수 완료 화면까지만 동작합니다(서버 전송 없음). 실제 접수(웹훅·시트·텔레그램)를 붙이려면 전송 로직을 추가해야 합니다.

## 배포

`main` 브랜치에 푸시하면 Vercel이 자동으로 프로덕션 배포합니다.

```bash
git add -A && git commit -m "..." && git push origin main
```
