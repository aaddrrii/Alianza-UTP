# Etapa 1: Build
FROM node:22-alpine as build

WORKDIR /app

# Instalar pnpm
RUN npm install -g pnpm@10.12.1

# Copiar todo el proyecto (necesitamos pnpm-lock.yaml en raíz)
COPY . .

# Instalar dependencias usando pnpm-lock.yaml (en raíz)
RUN pnpm install --frozen-lockfile

# También instalar dependencias específicas de frontend si es necesario
RUN cd frontend && pnpm install 2>/dev/null || true

# Definir argumentos de build
ARG VITE_API_BASE_URL
ENV VITE_API_BASE_URL=$VITE_API_BASE_URL

# Build de la aplicación (ejecutar script del package.json pero sin vue-tsc)
RUN cd frontend && ../node_modules/.bin/vite build

# Etapa 2: Servidor de producción
FROM node:22-alpine

WORKDIR /app

# Instalar pnpm y un servidor HTTP simple
RUN npm install -g pnpm@10.12.1 && \
    npm install -g serve

# Copiar los archivos de build desde la etapa anterior
COPY --from=build /app/frontend/dist ./dist

# Exponer puerto del frontend (ahora 5000)
EXPOSE 5000

# Comando para servir los archivos estáticos en 5000
CMD ["serve", "-s", "dist", "-l", "5000"]
