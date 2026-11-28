# Практическая работа №10. Docker Compose

Доросев Антон, БПМИН231С

## Исходный запуск

Все три образа собрались, но app2 и nginx завершились с ошибками. В app2 запускался отсутствующий файл app1.py. В журнале nginx была ошибка поиска app2 в upstream.

![Первый запуск и ошибки app2 и nginx](screenshots/02-original-startup-errors.png)

Работающий app1 возвращал 404 для корневого адреса и 500 для /hello. В журнале нашёл TemplateNotFound: index.html. Flask искал шаблон в другом каталоге.

![Исходные ответы app1 и ошибка поиска шаблона](screenshots/03-original-app1-responses.png)

## Найденные ошибки и исправления

1. docker-compose.yml:

    Опубликован порт 445, nginx слушает 443.
    Опубликовал 127.0.0.1:443:443 для доступа по https://localhost.

2. app2/Dockerfile:

    Запускается отсутствующий app1.py.
    Указал app2.py.

3. nginx/nginx.conf и оба приложения:

    В upstream указан порт 81, приложения используют 8080 и 80.
    Оба приложения и upstream используют 8080.

4. nginx/nginx.conf:

    proxy_pass обращается к app, группа серверов называется loadbalancer.
    Указал loadbalancer.

5. app1/app1.py и app2/app2.py:

    Flask ищет шаблон в templates, общий каталог подключён в /storage.
    Указал /storage как каталог шаблонов.

6. app1/app1.py и app2/app2.py:

    Есть только /hello, корневой адрес возвращает 404.
    Добавил / и сохранил /hello.

7. app2/app2.py:

    В шаблон не передаётся имя приложения.
    Передаю app2, чтобы его было видно в приветствии.

8. storage/index.html:

    Вместо открывающего h1 стоит закрывающий тег.
    Исправил открывающий тег.

9. nginx/Dockerfile и nginx/nginx.conf:

    Сертификат и ключ не попадают в образ, пути относительные.
    Создаю пару при сборке и использую абсолютные пути в /etc/nginx/ssl.

10. nginx/www.example.com.crt:

    Старый сертификат истёк 15.08.2023 и не содержал имени localhost в SAN.
    Удалил старую пару. Новый сертификат рассчитан на localhost и 127.0.0.1, срок действия 365 дней.

## Запуск и проверка

Из корня репозитория нужно выполнить:

```bash
docker compose config --quiet
docker compose up -d --build
docker compose ps -a
docker compose exec -T nginx nginx -t
```

![Проверка двух приложений после исправлений](screenshots/04-apps-fixed.png)

После сборки nginx все три контейнера работают. Проверка nginx -t завершилась успешно. Скрипт verify.py использует публичный сертификат из контейнера и проверяет его имя и срок действия при HTTPS-запросах.

| Проверка | Результат |
| --- | --- |
| Шесть запросов к / | Все вернули 200: app1, app2, app1, app2, app1, app2. |
| Запрос к /hello | Код 200 и приветствие от app1. |
| Запрос к /favicon.ico | Код 204, тело ответа пустое. |
| Проверка сертификата | Имя localhost и срок действия прошли проверку. |

![Успешный запуск nginx, HTTPS и чередование ответов](screenshots/05-https-balancing.png)

![Страница с приветствием от app2](screenshots/06-browser-app2.png)

![Страница с приветствием от app1](screenshots/07-browser-app1.png)
