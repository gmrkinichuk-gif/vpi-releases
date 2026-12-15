# Правила використання VPI / VPI Terms of Use

[Українська](#українська) · [English](#english)

## Українська

### 1. Ліцензія та незалежність
Vehicle Performance Index (VPI) є неофіційною модифікацією для World of Tanks EU, не пов’язаною з Wargaming. [Ліцензія VPI](LICENSE) дозволяє безкоштовне особисте некомерційне використання. Можна ділитися офіційними посиланнями й показувати мод у відео та стрімах. Перезавантаження файлів на інші сайти або включення до модпака потребує попереднього письмового дозволу автора.

### 2. Онлайн-рейтинги EU
Ознайомлення з правилами чи завантаження моду не вмикає онлайн-рейтинги. Для них потрібен окремий добровільний дозвіл у поточному Setup або в **Налаштування VPI → Дані EU**. VPI передає своєму сервісу видимі ніки й доступні ID акаунтів, щоб отримати публічну статистику через Wargaming API та розрахувати рейтинги. Вхід у Wargaming не потрібен. Дозвіл можна відкликати в меню **Дані EU**; уже розпочатий запит може завершитися. Згоду кінцевого користувача на доступ через API передбачає [§6 правил Wargaming API](https://developers.wargaming.net/documentation/rules/agreement/?language=en#6-how-you-may-use-the-api).

### 3. Підрахунок активних інсталяцій
Ця функція тестова: її не ввімкнено в опублікованій версії або на робочому сервері. Передбачено окремий добровільний перемикач, вимкнений за замовчуванням і незалежний від онлайн-рейтингів. Після входу в живий бій мод надсилатиме випадковий код поточного тижня UTC без ніку, WG ID, відбитка пристрою чи даних бою. На сервері хеш коду потрібний лише для підрахунку без повторів у межах тижня; підсумки зберігатимуться до восьми календарних тижнів. Це підрахунок інсталяцій, які погодилися надсилати дані, а не всіх гравців чи унікальних людей.

### 4. Встановлення й оновлення
[Setup](docs/install-automatic.md) може встановити компоненти автоматичного оновлення; їхні налаштування окремі від згоди на онлайн-рейтинги. [Ручне встановлення](docs/install-manual.md) не додає програму автоматичного оновлення. Параметр сповіщень про нові версії можна змінити в налаштуваннях VPI.

### 5. Історія, приватність і підтримка
Історія власних боїв у вкладці **Тренд** зберігається локально. Докладніше: [повідомлення про приватність](PRIVACY.md) і [опис доступу до даних EU](docs/eu-data-consent.md). Для приватного запиту попросіть автора про приватний канал через [VPI Issues](https://github.com/gmrkinichuk-gif/vpi-releases/issues). Не публікуйте там ID акаунтів або необроблені журнали.

## English

### 1. License and independence
Vehicle Performance Index (VPI) is an unofficial World of Tanks EU mod and is not affiliated with Wargaming. The [VPI license](LICENSE) permits free personal, non-commercial use. You can share official links and show the mod in videos and streams. Re-uploading the files or including VPI in a modpack requires the author's prior written permission.

### 2. EU online ratings
Reading these terms or downloading the mod does not enable online ratings. The current Setup or **VPI settings → EU data** offers a separate, optional choice. When enabled, VPI sends visible nicknames and available account IDs to its service to retrieve public Wargaming API statistics and calculate ratings. No Wargaming login is required. Turn off **EU data** to stop new requests; requests already in progress may finish. [Section 6 of the Wargaming API Terms](https://developers.wargaming.net/documentation/rules/agreement/?language=en#6-how-you-may-use-the-api) requires end-user consent for API access.

### 3. Active installation counting
This is a test feature and is not enabled in the published build or on the production server. The planned switch is separate from online ratings, optional and off by default. After you enter a live battle, the mod would send a random code specific to the current UTC week, without your nickname, Wargaming account ID, device fingerprint or battle details. The server would use a digest of the code to avoid double counting within the week and keep weekly totals for up to eight calendar weeks. The count covers installations that opt in, not all players or unique people.

### 4. Installation and updates
[Setup](docs/install-automatic.md) can install automatic update components; update settings are independent of online rating consent. [Manual installation](docs/install-manual.md) does not install an automatic updater. Release notifications can be changed in VPI settings.

### 5. Local history, privacy and support
Your own battle history in **Trend** is stored locally. See the [privacy notice](PRIVACY.md) and [EU data and API access notice](docs/eu-data-consent.md). For privacy requests, ask the author for a private channel via [VPI Issues](https://github.com/gmrkinichuk-gif/vpi-releases/issues). Do not post account IDs or raw logs there.
