# 1. Hangi hazir temelle basliyoruz?
FROM python:3.12-slim

# 2. Paketin icinde hangi klasorde calisacagiz?
WORKDIR /duyuru

# 3. Hangi klasor pakete girecek? (kaynak hedef)
COPY app/ app/

# 4. Uygulama paketin disindan gelenleri de dinlesin
ENV APP_HOST=0.0.0.0

# 5. Uygulama hangi kapiyi (port) kullaniyor?
EXPOSE 8080

# 6. Uygulama hangi komutla basliyor?
CMD ["python", "-m", "app"]
