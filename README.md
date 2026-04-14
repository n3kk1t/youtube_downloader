# 🎬 YouTube Downloader

Простая и удобная программа для скачивания видео и аудио с YouTube на Python.

## ✨ Возможности

- 📥 Скачивание видео в формате MP4
- 🎵 Скачивание аудио в формате MP3 (с конвертацией)
- 📁 Автоматическое создание папки для загрузок
- 🎯 Выбор качества видео
- 📊 Отображение прогресса загрузки
- 🚫 Пропуск плейлистов (скачивает только одно видео)

## 📋 Требования

- Python 3.7 или выше
- FFmpeg (только для конвертации в MP3)
- Стабильное интернет-соединение

## 🚀 Установка

### 1. Клонирование репозитория

```bash
git clone https://github.com/yourusername/youtube_downloader.git
cd youtube_downloader
2. Создание виртуального окружения
Windows:

bash
python -m venv .venv
.venv\Scripts\activate
MacOS/Linux:

bash
python3 -m venv .venv
source .venv/bin/activate
3. Установка зависимостей
bash
pip install -r requirements.txt
4. Установка FFmpeg (опционально, но рекомендуется)
FFmpeg нужен только для конвертации видео в MP3. Для скачивания видео в MP4 он не требуется.

Windows:
Скачайте FFmpeg: https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip

Распакуйте архив в C:\ffmpeg

Добавьте C:\ffmpeg\bin в переменную окружения PATH

Перезапустите терминал/PyCharm

MacOS:
bash
brew install ffmpeg
Linux (Ubuntu/Debian):
bash
sudo apt update
sudo apt install ffmpeg
💻 Использование
Запуск программы
bash
python main.py
Пошаговая инструкция
Выберите формат:

text
Select the format:
1. mp4 (видео)
2. mp3 (аудио)
Вставьте ссылку на YouTube видео:

text
Input your link!
https://www.youtube.com/watch?v=VIDEO_ID
Дождитесь завершения загрузки

Пример работы
text
============================================================
🎬 Welcome to YouTube Downloader!
============================================================
📁 Path to download: C:\Users\...\Downloads
------------------------------------------------------------

Select the format:
1. 🎥 MP4 (video)
2. 🎵 MP3 (audio)

Your choice (1/2): 1

🔗 Input your YouTube link!
https://www.youtube.com/watch?v=dQw4w9WgXcQ

🎥 Скачиваю видео в MP4...
[download] Destination: Downloads/Video Title.mp4
[download] 100% of 5.23MiB
✅ Download successful!
📁 Структура проекта
text
youtube_downloader/
│
├── main.py                 # Главный скрипт программы
├── requirements.txt        # Зависимости Python
├── README.md              # Документация
└── Downloads/             # Папка для загруженных файлов (создается автоматически)
🛠️ Технические детали
Используемые библиотеки
yt-dlp - мощная библиотека для скачивания видео с YouTube и других платформ

colorama - для цветного вывода в консоль (опционально)

Форматы по умолчанию
MP4: Видео 1080p (или лучшее доступное) + аудио M4A с последующим объединением

MP3: Аудио 192 kbps с конвертацией через FFmpeg

❗ Возможные проблемы и решения
1. Ошибка "ffmpeg is not installed"
Проблема: При скачивании MP3 возникает ошибка.

Решение: Установите FFmpeg (см. раздел "Установка FFmpeg" выше).

2. Ошибка "No supported JavaScript runtime"
Проблема: Предупреждение при скачивании некоторых видео.

Решение: Установите Node.js или Deno:

Node.js: https://nodejs.org/

Deno: https://deno.com/

3. Ошибка при объединении видео и аудио
Проблема: Ошибка при скачивании видео в высоком качестве.

Решение: Программа автоматически попытается скачать видео в другом формате. Если ошибка повторяется, проверьте соединение или обновите yt-dlp:

bash
pip install --upgrade yt-dlp
4. Медленная загрузка
Решение: YouTube может ограничивать скорость. Попробуйте:

Использовать VPN

Скачивать в другое время суток

Обновить yt-dlp до последней версии

📝 Лицензия
MIT License - свободно используйте, модифицируйте и распространяйте.

🤝 Вклад в проект
Приветствуются pull requests и issues!

📧 Контакты
По вопросам и предложениям: [your-email@example.com]

⚠️ Предупреждение
Используйте программу только для скачивания контента, который не нарушает авторские права. Соблюдайте законы о защите интеллектуальной собственности вашей страны.

🌟 Благодарности
yt-dlp за отличную библиотеку

Команде FFmpeg за инструмент для обработки медиа

text

## Дополнительные разделы, которые можно добавить:

### 🎨 Бейджи (в начало README)

```markdown
[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![yt-dlp](https://img.shields.io/badge/yt--dlp-latest-red.svg)](https://github.com/yt-dlp/yt-dlp)
🔧 Расширенная конфигурация
markdown
## 🔧 Расширенная конфигурация

Вы можете изменить настройки в файле `main.py`:

- **Качество MP3**: измените `'preferredquality': '192'` на `128`, `256` или `320`
- **Путь загрузки**: измените `output_path = 'Downloads'` на нужный путь
- **Формат видео**: измените `'format': 'bestvideo+bestaudio,best'` на другой формат
📊 Сравнение форматов
markdown
## 📊 Сравнение форматов

| Формат | Качество | Размер файла (3 мин) | FFmpeg |
|--------|----------|---------------------|---------|
| MP4 1080p | Отличное | ~50 MB | ❌ |
| MP4 720p | Хорошее | ~25 MB | ❌ |
| MP3 320kbps | Отличное | ~7 MB | ✅ |
| MP3 192kbps | Хорошее | ~4 MB | ✅ |
| MP3 128kbps | Среднее | ~3 MB | ✅ |
🐛 Отладка
markdown
## 🐛 Отладка

Для получения подробной информации о загрузке:

1. Измените в коде `'quiet': False` на `'quiet': True` для тихого режима
2. Добавьте `'verbose': True` для максимальной детализации
3. Запустите с выводом ошибок: `python main.py 2>&1 | tee log.txt`
Сохраните этот текст как README.md в корне вашего проекта. При желании можете добавить скриншоты работы программы в папку screenshots/ и ссылки на них в README.

Теперь ваш проект выглядит профессионально и готов к публикации на GitHub! 🚀

Этот ответ сгенерирован AI, только для справки.
Теперь это все одним копируемым текстом
Вот полный README.md одним блоком для копирования:

markdown
# 🎬 YouTube Downloader

Простая и удобная программа для скачивания видео и аудио с YouTube на Python.

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![yt-dlp](https://img.shields.io/badge/yt--dlp-latest-red.svg)](https://github.com/yt-dlp/yt-dlp)

## ✨ Возможности

- 📥 Скачивание видео в формате MP4
- 🎵 Скачивание аудио в формате MP3 (с конвертацией)
- 📁 Автоматическое создание папки для загрузок
- 🎯 Выбор качества видео
- 📊 Отображение прогресса загрузки
- 🚫 Пропуск плейлистов (скачивает только одно видео)

## 📋 Требования

- Python 3.7 или выше
- FFmpeg (только для конвертации в MP3)
- Стабильное интернет-соединение

## 🚀 Установка

### 1. Клонирование репозитория

```bash
git clone https://github.com/yourusername/youtube_downloader.git
cd youtube_downloader
2. Создание виртуального окружения
Windows:

bash
python -m venv .venv
.venv\Scripts\activate
MacOS/Linux:

bash
python3 -m venv .venv
source .venv/bin/activate
3. Установка зависимостей
bash
pip install -r requirements.txt
4. Установка FFmpeg (опционально, но рекомендуется)
FFmpeg нужен только для конвертации видео в MP3. Для скачивания видео в MP4 он не требуется.

Windows:
Скачайте FFmpeg: https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip

Распакуйте архив в C:\ffmpeg

Добавьте C:\ffmpeg\bin в переменную окружения PATH

Перезапустите терминал/PyCharm

MacOS:
bash
brew install ffmpeg
Linux (Ubuntu/Debian):
bash
sudo apt update
sudo apt install ffmpeg
💻 Использование
Запуск программы
bash
python main.py
Пошаговая инструкция
Выберите формат:

text
Select the format:
1. mp4 (видео)
2. mp3 (аудио)
Вставьте ссылку на YouTube видео:

text
Input your link!
https://www.youtube.com/watch?v=VIDEO_ID
Дождитесь завершения загрузки

Пример работы
text
============================================================
🎬 Welcome to YouTube Downloader!
============================================================
📁 Path to download: C:\Users\...\Downloads
------------------------------------------------------------

Select the format:
1. 🎥 MP4 (video)
2. 🎵 MP3 (audio)

Your choice (1/2): 1

🔗 Input your YouTube link!
https://www.youtube.com/watch?v=dQw4w9WgXcQ

🎥 Скачиваю видео в MP4...
[download] Destination: Downloads/Video Title.mp4
[download] 100% of 5.23MiB
✅ Download successful!
📁 Структура проекта
text
youtube_downloader/
│
├── main.py                 # Главный скрипт программы
├── requirements.txt        # Зависимости Python
├── README.md              # Документация
└── Downloads/             # Папка для загруженных файлов (создается автоматически)
🛠️ Технические детали
Используемые библиотеки
yt-dlp - мощная библиотека для скачивания видео с YouTube и других платформ

colorama - для цветного вывода в консоль (опционально)

Форматы по умолчанию
MP4: Видео 1080p (или лучшее доступное) + аудио M4A с последующим объединением

MP3: Аудио 192 kbps с конвертацией через FFmpeg

🔧 Расширенная конфигурация
Вы можете изменить настройки в файле main.py:

Качество MP3: измените 'preferredquality': '192' на 128, 256 или 320

Путь загрузки: измените output_path = 'Downloads' на нужный путь

Формат видео: измените 'format': 'bestvideo+bestaudio,best' на другой формат

📊 Сравнение форматов
Формат	Качество	Размер файла (3 мин)	FFmpeg
MP4 1080p	Отличное	~50 MB	❌
MP4 720p	Хорошее	~25 MB	❌
MP3 320kbps	Отличное	~7 MB	✅
MP3 192kbps	Хорошее	~4 MB	✅
MP3 128kbps	Среднее	~3 MB	✅
❗ Возможные проблемы и решения
1. Ошибка "ffmpeg is not installed"
Проблема: При скачивании MP3 возникает ошибка.

Решение: Установите FFmpeg (см. раздел "Установка FFmpeg" выше).

2. Ошибка "No supported JavaScript runtime"
Проблема: Предупреждение при скачивании некоторых видео.

Решение: Установите Node.js или Deno:

Node.js: https://nodejs.org/

Deno: https://deno.com/

3. Ошибка при объединении видео и аудио
Проблема: Ошибка при скачивании видео в высоком качестве.

Решение: Программа автоматически попытается скачать видео в другом формате. Если ошибка повторяется, проверьте соединение или обновите yt-dlp:

bash
pip install --upgrade yt-dlp
4. Медленная загрузка
Решение: YouTube может ограничивать скорость. Попробуйте:

Использовать VPN

Скачивать в другое время суток

Обновить yt-dlp до последней версии

🐛 Отладка
Для получения подробной информации о загрузке:

Измените в коде 'quiet': False на 'quiet': True для тихого режима

Добавьте 'verbose': True для максимальной детализации

Запустите с выводом ошибок: python main.py 2>&1 | tee log.txt

📝 Лицензия
MIT License - свободно используйте, модифицируйте и распространяйте.

🤝 Вклад в проект
Приветствуются pull requests и issues!

⚠️ Предупреждение
Используйте программу только для скачивания контента, который не нарушает авторские права. Соблюдайте законы о защите интеллектуальной собственности вашей страны.

🌟 Благодарности
yt-dlp за отличную библиотеку

Команде FFmpeg за инструмент для обработки медиа
