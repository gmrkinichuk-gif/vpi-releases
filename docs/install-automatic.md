# Встановлення через Setup / Install with Setup

[Українська](#українська) · [English](#english) · [Ручне встановлення / Manual installation](install-manual.md)

## Українська

**VPI 1.3.1 для World of Tanks EU 2.4.2.2, збірка #1018.** У спільному архіві оберіть теку `Auto-Install` для Setup та автооновлень.

1. Розпакуйте архів. Закрийте WoT і дочекайтеся завершення оновлення гри у Wargaming Game Center. Сам Game Center можна залишити відкритим.
2. Перед запуском прочитайте повідомлення `PRIVACY.md` у теці `Auto-Install` (або оригінальному архіві Setup) та [умови доступу до даних EU](eu-data-consent.md). Онлайн-рейтинги за замовчуванням вимкнені. Якщо хочете користуватися ними, надайте дозвіл у Setup перед встановленням. Без цього дозволу мод встановиться, але онлайн-рейтинг і статистика WoT EU у VPI не відображатимуться.
3. Запустіть `VPI-Setup-1.3.1-EU.exe` та виберіть кореневу теку World of Tanks EU. Якщо з’явиться вибір між VPI та XVM, оберіть, чию статистику показувати там, де вони перетинаються. Перегляньте рішення для кожного виявленого конфлікту, перш ніж продовжити.
4. Перегляньте параметри автооновлення, а також опційний ярлик VPI Manager. Після встановлення запустіть гру та перевірте віджет VPI в ангарі. Онлайн-рейтинги можна вимкнути через шестерню віджета → **Дані EU**. Автооновлення зберігає вибір. Під час повторного запуску Setup можна зробити вибір заново.

**Steam.** Дочекайтеся завершення завантаження гри. Setup шукає бібліотеки Steam; якщо не знайде, у Steam виберіть WoT → Керування → Переглянути локальні файли. У Setup оберіть теку EU-клієнта з `WorldOfTanks.exe` та `version.xml`. Не обирайте теку `mods`.

**XVM.** Підтримано перевірений офіційний пакет 14.0.0.0024 та штатний профіль. Якщо профіль нестандартний або пакет змінено, Setup залишить вибір XVM або дозволить скасувати встановлення. Якщо встановлення зупинилося на перевірці старого кешу, підключіться до Інтернету та повторіть Setup; не видаляйте дані для обходу перевірки.

**Що встановлюється.** Core VPI з рушієм Alpha-05 (Engine 2.0), сумісний пакет інтерфейсу та Bootstrap для повідомлень, коли потрібна сумісна збірка мода. Новий VPI Manager перевіряє сумісність, підписи й контрольні суми та встановлює сумісні оновлення, коли гра закрита й не оновлюється. Налаштування автооновлення з наявного профілю зберігається. Старий Helper/Updater продовжує оновлювати ігрові пакети; для переходу на Manager потрібен новий Setup. Вимкнення автооновлення не вимикає саму перевірку версій. Без доступного підписаного пакета для вашої версії гри нічого не встановлюється.

**Сумісність.** Setup перевіряє відомі конфлікти в ресурсах інтерфейсу. Для підтримуваного Crosshairs API він обирає сумісний варіант VPI та за потреби створює локальну сумісну сторінку ангара, не змінюючи оригінальний пакет Crosshairs. Setup не гарантує виявлення всіх модів, які незалежно малюють власний рейтинг. Щоб прибрати VPI, закрийте гру та оберіть **Видалити** в Setup. Локальні налаштування й історія боїв лишаться.

**Зворотний зв’язок:** [g.mr.kinichuk@gmail.com](mailto:g.mr.kinichuk@gmail.com). Вкажіть версії WoT і VPI, інші моди та кроки до відтворення. Не надсилайте паролі, ключі чи журнали з чужими ідентифікаторами.

## English

**VPI 1.3.1 for World of Tanks EU 2.4.2.2, build #1018.** In the complete archive, choose `Auto-Install` for Setup and automatic updates.

1. Extract the archive. Close WoT and wait for any game patch in Wargaming Game Center to finish. Game Center itself can stay open.
2. Before running Setup, read the `PRIVACY.md` notice in `Auto-Install` (or in the original Setup archive) and [EU data and API access notice](eu-data-consent.md). Online ratings are off by default. To use them, explicitly allow access in Setup before installing. Without consent, the mod still installs, but online VPI ratings and WoT EU statistics are not displayed.
3. Run `VPI-Setup-1.3.1-EU.exe` and select the World of Tanks EU game folder. If offered a choice between VPI and XVM, choose which statistics to show on overlapping screens. Review each detected conflict before proceeding.
4. Review automatic update settings and the optional VPI Manager desktop shortcut. Launch the game and check the VPI widget in the hangar. To turn online ratings off, open the gear on the widget → **EU data**. Automatic updates preserve your choice. Running Setup again lets you choose anew.

**Steam.** Wait for the game download or patch to finish. Setup searches Steam libraries; if discovery fails, open WoT in Steam → Manage → Browse local files. Select the EU client folder containing `WorldOfTanks.exe` and `version.xml`, not the `mods` folder.

**XVM.** The reviewed official 14.0.0.0024 package and stock profile are supported. Unknown packages or unsupported profiles retain the option to keep XVM or cancel. If installation is blocked by an older signed update cache, connect to the Internet and retry Setup; do not delete data to bypass verification.

**What Setup installs.** VPI Core with Alpha-05 (Engine 2.0), the compatible UI package, and Bootstrap, which can show a notice when a compatible mod build is needed. The new VPI Manager checks compatibility, signatures and hashes and installs compatible packages only while the game is closed and not patching. Existing automatic update preferences are preserved. Legacy Helper/Updater still updates game packages; the new Setup is required to switch to Manager. Turning auto-update off stops automatic installation but not version checks. If no signed package is available for your game build, nothing is installed.

**Compatibility.** Setup checks for known interface resource conflicts. For supported Crosshairs API, it selects a compatible VPI package and can generate a local hangar page without modifying the original Crosshairs package. Setup cannot detect every mod that independently draws its own ratings. To uninstall VPI, close the game and choose **Remove** in Setup. Local settings and battle history are retained.

**Feedback:** [g.mr.kinichuk@gmail.com](mailto:g.mr.kinichuk@gmail.com). Include the WoT and VPI versions, other mods, and the steps to reproduce. Don’t include passwords, keys, or logs containing other players’ identifiers.
