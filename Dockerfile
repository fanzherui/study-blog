FROM node:24-bookworm AS builder

WORKDIR /app

RUN git clone --depth 1 --branch v5.5.0 \
    https://github.com/jackyzha0/quartz.git .

RUN npm ci --no-audit --no-fund

COPY content/ /site/content/
COPY quartz.config.yaml /site/quartz.config.yaml

RUN npx quartz plugin install --config /site/quartz.config.yaml

RUN npx quartz build \
    --config /site/quartz.config.yaml \
    --directory /site/content \
    --output /app/public

FROM nginx:stable-alpine

RUN apk upgrade --no-cache

COPY --from=builder /app/public/ /usr/share/nginx/html/

COPY nginx/default.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
