# Используем легковесный официальный образ Nginx на базе Alpine Linux
FROM nginx:alpine

# Копируем наш статический сайт в дефолтную директорию Nginx
COPY . /usr/share/nginx/html

# Копируем кастомный конфиг Nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Открываем порт 80
EXPOSE 80

# Запускаем Nginx в форграунде
CMD ["nginx", "-g", "daemon off;"]
