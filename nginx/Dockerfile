FROM nginx:alpine

# Учебный сертификат для localhost создаётся в образе вместе с ключом.
RUN apk add --no-cache openssl \
    && mkdir -p /etc/nginx/ssl \
    && openssl req -x509 -newkey rsa:2048 -noenc -sha256 -days 365 \
        -subj "/CN=localhost" \
        -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" \
        -addext "basicConstraints=critical,CA:FALSE" \
        -addext "keyUsage=critical,digitalSignature,keyEncipherment" \
        -addext "extendedKeyUsage=serverAuth" \
        -keyout /etc/nginx/ssl/localhost.key \
        -out /etc/nginx/ssl/localhost.crt \
    && chmod 600 /etc/nginx/ssl/localhost.key

# COPY заменяет штатную конфигурацию nginx.
COPY nginx.conf /etc/nginx/conf.d/default.conf
