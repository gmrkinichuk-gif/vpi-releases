# Політика приватності VPI / VPI Privacy Policy

[Українська](#українська) · [English](#english)

## Українська

### 1. Сфера дії та оператор
Ця політика описує, як Vehicle Performance Index (VPI), неофіційна модифікація World of Tanks EU, обробляє дані під час роботи моду та пов’язаних із ним сервісів. Оператор VPI — Владислав Кінічук (metronom_). Щоб звернутися приватно, попросіть про приватний канал через [VPI Issues](https://github.com/gmrkinichuk-gif/vpi-releases/issues). Не публікуйте там персональні дані. VPI не є сервісом Wargaming.

### 2. Онлайн-рейтинги: джерела, мета і вибір
За окремою добровільною згодою VPI передає своєму сервісу видимі ігрові ніки та доступні ID акаунтів. Сервіс використовує їх, щоб отримати публічну статистику через Wargaming API та розрахувати онлайн-рейтинги. Ідентичності, приховані грою, не запитуються до їх розкриття грою. VPI не запитує пароль чи пошту акаунта; вхід у Wargaming не потрібен.

Для цієї функції підставою є ваша згода на її ввімкнення. Ви можете відкликати її у **Налаштування VPI → Дані EU**. Це зупиняє нові запити рейтингів і очищає їх кеш у моді; розпочатий запит може завершитися. Згода не є умовою встановлення моду, а ознайомлення з правилами саме по собі не вмикає рейтинги. Див. [окремий опис доступу до даних EU](vpi-terms.md#2-онлайн-рейтинги-eu).

### 3. Одержувачі й строки зберігання
Запити онлайн-рейтингів обробляє сервіс VPI, який звертається до Wargaming API за статистикою. Мережеві сервіси, які обробляють з’єднання, можуть бачити звичайні дані з’єднання, зокрема IP-адресу. Рейтинги тимчасово обробляються в пам’яті сервісу; клієнт тимчасово кешує їх і зберігає недавні результати в пам’яті.

Якщо ви просите про відзнаку підтримки, оператор може зберігати псевдонімний запис для перевіреного акаунта до відкликання відзнаки. Окремі відзнаки тестера й розробника також можуть бути прив’язані до перевіреного акаунта. Публічна видимість означає, що інші користувачі можуть бачити відзнаку. Щоб прибрати її, зверніться приватно. Докладніше — у [повідомленні для пакунка VPI](../PRIVACY.md).

### 4. Локальні дані й оновлення
Історія ваших боїв для вкладки **Тренд**, налаштування й технічні журнали зберігаються локально; VPI не завантажує ці файли на сервер. Видалення файлів моду не стирає локальну історію автоматично. Setup може встановити компоненти оновлення; перевірки версій і встановлення оновлень мають окремі налаштування. Запит оновлення не містить ID гравця чи історії боїв. Якщо клієнт перевіряє випуск через GitHub, GitHub бачить звичайні метадані з’єднання. Деталі: [повідомлення для пакунка VPI](../PRIVACY.md).

### 5. Тестовий підрахунок інсталяцій
Тижневий підрахунок не активний у публічному випуску чи на робочому сервері. Передбачено окрему, вимкнену за замовчуванням згоду, незалежну від онлайн-рейтингів. У тестовій реалізації код випадковий і діє лише поточний тиждень UTC, без ніку, WG ID, відбитка пристрою чи даних бою. Для уникнення повторів сервер зберігає хеш коду в межах тижня, а сумарні показники — до восьми календарних тижнів. Це підрахунок інсталяцій, а не людей.

### 6. Ваші права та зміни політики
Залежно від застосовного права ви можете просити доступ до своїх даних, їх виправлення, видалення або обмеження обробки, а також подати скаргу до органу захисту даних. Ви можете відкликати згоду на майбутню обробку; це не скасовує попередню правомірну обробку. Для звернення використовуйте приватний канал за процедурою з §1. Актуальна версія політики доступна на цій сторінці, а історія змін — у GitHub. Зміна тексту не вмикає необов’язкові функції.

## English

### 1. Scope and operator
This policy explains how Vehicle Performance Index (VPI), an unofficial World of Tanks EU mod, handles data when you use the mod and its related services. The VPI operator is Vladyslav Kinichuk (metronom_). To contact the operator privately, request a private channel via [VPI Issues](https://github.com/gmrkinichuk-gif/vpi-releases/issues). Do not post personal data there. VPI is not a Wargaming service.

### 2. Online ratings: sources, purpose and choice
With your separate, optional consent, VPI sends visible in-game nicknames and available account IDs to its service. The service uses them to retrieve public Wargaming API statistics and calculate online ratings. VPI does not request hidden identities until the game reveals them. No Wargaming login is required, and VPI does not request your account password or email address.

VPI relies on your consent to enable this feature. Withdraw it in **VPI settings → EU data** to stop new rating requests and clear the client rating cache. Requests already in flight may finish. Consent is not needed to install VPI, and reading the terms does not enable ratings. See the [separate EU data disclosure](vpi-terms.md#2-eu-online-ratings).

### 3. Recipients and retention
The VPI service processes online rating requests and queries the Wargaming API for statistics. Network services handling the connection may see normal connection data such as an IP address. Ratings are processed temporarily in service memory; the client caches them and keeps recent results temporarily in memory.

If you request a supporter badge, the operator may retain a pseudonymous grant for a verified account until the badge is revoked. Tester and developer grants may also be linked to a verified account. A publicly shared badge can be seen by other users. To request removal, contact the operator privately. See the [VPI package privacy notice](../PRIVACY.md) for details.

### 4. Local data and updates
Your **Trend** battle history, settings and technical logs are kept locally; VPI does not upload those files. Removing mod packages does not automatically erase local history. Setup may install update components. Update checks and automatic installation have separate controls. An update request does not include player IDs or battle history. If the client checks GitHub for a release, GitHub sees normal connection metadata. See the [VPI package privacy notice](../PRIVACY.md).

### 5. Experimental install counting
Weekly install counting is not enabled in the public build or on the production server. The testing design uses a separate opt-in, off by default and independent of online ratings. The code is random and scoped to the current UTC week, without a nickname, WG ID, device fingerprint or battle details. The server uses a digest for deduplication within the week; aggregate counts are retained for up to eight calendar weeks. The figure counts installations, not people.

### 6. Rights and policy updates
Depending on applicable law, you may request access to your data, correction, erasure or restriction of processing, and lodge a complaint with a data protection authority. You may withdraw consent for future processing; this does not affect the lawfulness of processing before withdrawal. For requests, use the private contact route in §1. The current policy is available here, and changes can be reviewed in its GitHub history. Updating the policy does not enable optional features.
