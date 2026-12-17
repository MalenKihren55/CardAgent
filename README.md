# CardAgent Stories

Карточки ЖК «ПЛЮС Пулковский» по данным [ПСК](https://psk-info.ru/projects/plus-pulkovskij) на 17.12.2026. Перед публикацией проверьте цены, наличие, условия финансирования и права на изображения.

- [Итоговые карточки](site/final-cards) — три Family и четыре PLUS, 1080 × 1920.
- [Архивы](site/archives) и [превью](previews).
- В assets находятся фон, планировки и ссылки на оригиналы.

Откройте site/index.html или запустите `python3 -m http.server 3000 --directory site --bind 127.0.0.1`.

Для повторной генерации нужны Python 3, Pillow и системные шрифты fonts-open-sans в Linux. Запустите `python3 scripts/cards.py` и `python3 scripts/newcards.py`. Данные и расчёты заданы в скриптах, автоматического обновления цен нет.
