# Встановлення через Setup / Install with Setup

[Українська](#українська) · [English](#english) · [Ручне встановлення / Manual installation](install-manual.md)

## Українська

**VPI 1.2.1 для World of Tanks EU 2.4.2.1, збірка #1011.** Оберіть один спосіб: Setup **або** ручне встановлення. Не копіюйте файли з `Manual` поверх Setup.

1. Розпакуйте архів. Закрийте WoT і дочекайтеся завершення оновлення гри у Wargaming Game Center. Сам Game Center можна залишити відкритим.
2. Перед запуском прочитайте [повідомлення про приватність](../PRIVACY.md) та [умови доступу до даних EU](eu-data-consent.md). У цій збірці після чистої установки через Setup онлайн-рейтинги ввімкнено. Якщо не хочете, щоб гра могла надіслати запит при першому запуску, оберіть [ручне встановлення](install-manual.md) на чистому профілі. Не вважайте вимкнення після запуску способом уникнути першого запиту.
3. Запустіть `VPI-Setup-1.2.1-EU.exe` та виберіть кореневу теку World of Tanks EU. Якщо з’явиться вибір між VPI та XVM, оберіть, чию статистику показувати там, де вони перетинаються. Перегляньте рішення для кожного виявленого конфлікту, перш ніж продовжити.
4. Перегляньте параметри автооновлення та запуску Helper разом із Windows. Після встановлення запустіть гру та перевірте віджет VPI в ангарі. Онлайн-рейтинги можна вимкнути через шестерню віджета → **Дані EU**. Збережене «Вимк.» не скидається під час оновлення.

**Що встановлюється.** Core VPI з рушієм Alpha-05 (Engine 2.0), сумісний пакет інтерфейсу та Bootstrap для повідомлень, коли потрібна сумісна збірка мода. Також встановлюються SupportHost, VPI Helper і Updater. Helper перевіряє сумісність, Updater перевіряє підпис і контрольні суми та ставить сумісні оновлення, коли гра закрита й не оновлюється. Автооновлення ввімкнене на чистому профілі, а запуск Helper разом із Windows є окремою опцією. Вимкнення автооновлення не вимикає саму перевірку версій. Без доступного підписаного пакета для вашої версії гри нічого не встановлюється.

**Сумісність.** Setup перевіряє відомі конфлікти в ресурсах інтерфейсу. Для підтримуваного Crosshairs API він обирає сумісний варіант VPI та за потреби створює локальну сумісну сторінку ангара, не змінюючи оригінальний пакет Crosshairs. Setup не гарантує виявлення всіх модів, які незалежно малюють власний рейтинг. Щоб прибрати VPI, закрийте гру та оберіть **Видалити** в Setup. Локальні налаштування й історія боїв лишаться.

**Зворотний зв’язок:** [g.mr.kinichuk@gmail.com](mailto:g.mr.kinichuk@gmail.com). Вкажіть версії WoT і VPI, інші моди та кроки до відтворення. Не надсилайте паролі, ключі чи журнали з чужими ідентифікаторами.

## English

**VPI 1.2.1 for World of Tanks EU 2.4.2.1, build #1011.** Choose one method: Setup **or** manual installation. Do not copy the files from `Manual` over a Setup installation.

1. Extract the archive. Close WoT and wait for any game patch in Wargaming Game Center to finish. Game Center itself can stay open.
2. Before running Setup, read the [privacy notice](../PRIVACY.md) and [EU data and API access notice](eu-data-consent.md). This build enables online ratings on a fresh Setup installation. If you don’t want any rating requests on first launch, choose [manual installation](install-manual.md) with a fresh profile instead. Turning the feature off after launch cannot prevent a request that has already started.
3. Run `VPI-Setup-1.2.1-EU.exe` and select the World of Tanks EU game folder. If offered a choice between VPI and XVM, choose which statistics to show on overlapping screens. Review each detected conflict before proceeding.
4. Review the automatic update and Windows sign-in options. Launch the game and check the VPI widget in the hangar. To turn online ratings off, open the gear on the widget → **EU data**. Updates preserve a saved Off setting.

**What Setup installs.** VPI Core with Alpha-05 (Engine 2.0), the compatible UI package, and Bootstrap, which can show a notice when a compatible mod build is needed. It also installs SupportHost, VPI Helper and Updater. Helper checks compatibility. Updater verifies signatures and hashes and installs compatible packages only while the game is closed and not patching. Auto-update is on for a new profile; starting Helper at Windows sign-in is a separate option. Turning auto-update off stops automatic installation but not version checks. If no signed package is available for your game build, nothing is installed.

**Compatibility.** Setup checks for known interface resource conflicts. For supported Crosshairs API, it selects a compatible VPI package and can generate a local hangar page without modifying the original Crosshairs package. Setup cannot detect every mod that independently draws its own ratings. To uninstall VPI, close the game and choose **Remove** in Setup. Local settings and battle history are retained.

**Feedback:** [g.mr.kinichuk@gmail.com](mailto:g.mr.kinichuk@gmail.com). Include the WoT and VPI versions, other mods, and the steps to reproduce. Don’t include passwords, keys, or logs containing other players’ identifiers.
