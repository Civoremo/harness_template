FROM mcr.microsoft.com/playwright:v1.49.1-jammy

WORKDIR /gate
COPY docker/a11y/package.json /gate/package.json
RUN npm install --omit=dev
COPY docker/a11y/scan.mjs /gate/scan.mjs

ENTRYPOINT ["node", "/gate/scan.mjs"]
