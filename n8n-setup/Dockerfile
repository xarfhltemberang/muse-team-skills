# n8n + Kaggle CLI (dibutuhkan workflow render: node Execute Command memanggil `kaggle`)
FROM n8nio/n8n:latest
USER root
RUN apk add --no-cache python3 py3-pip && pip3 install --break-system-packages kaggle
USER node
