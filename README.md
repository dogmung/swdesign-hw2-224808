# LumaDesk 좌석 예약 서비스: 릴리스 자동화와 무중단 배포

- `GET /health`: 상태와 판 번호
- `GET /seats`: 빈 좌석 목록 (`FEATURE_SEAT_FLOOR=on`이면 층 정보 포함)

## 1. 릴리스

`app.py`의 `VERSION`을 바꿔 커밋한 뒤 태그를 push한다.
테스트가 통과해야만 이미지가 ghcr.io에 올라간다.

```bash
git tag v0.2.0
git push origin v0.2.0
```

## 2. 컨테이너 실행

저장소 폴더에서 실행한다.

```bash
export IMG=ghcr.io/dogmung/swdesign-hw2-224808
docker network create cdnet
docker run -d --name blue  --network cdnet -p 8092:5000 $IMG:v0.1.0
docker run -d --name green --network cdnet -p 8091:5000 $IMG:v0.2.0
docker run -d --name proxy --network cdnet -p 8080:80 -v "$PWD/deploy:/etc/nginx/conf.d:ro" nginx:alpine
```

기능 깃발을 켜려면 green을 지우고 `-e FEATURE_SEAT_FLOOR=on`을 넣어 다시 실행한다.

## 3. 전환

green의 `/health`가 정상일 때만 전환한다.

```bash
bash switch.sh green
curl -s localhost:8080/health
```

전환 중 실패 응답 수는 다른 터미널에서 `bash measure.sh localhost:8080/health`로 잰다.

## 4. 되돌리기

```bash
bash switch.sh blue
curl -s localhost:8080/health
```
