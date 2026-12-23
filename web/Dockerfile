# Dev image: runs the Vite dev server, because the /api proxy is a dev-server feature.
# (A production image would serve `npm run build` output behind a reverse proxy instead.)
FROM node:24-slim

WORKDIR /app

# Manifest before source: editing src/ doesn't reinstall packages. `npm ci` installs exactly
# what package-lock.json says and fails if it is out of date.
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci

COPY . .

EXPOSE 5173

# --host: Vite listens on localhost by default, which is unreachable from outside the container.
CMD ["npx", "vite", "--host", "0.0.0.0"]
