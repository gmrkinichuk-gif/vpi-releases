# Ручне встановлення / Manual installation

[Українська](#українська) · [English](#english) · [Встановлення через Setup / Install with Setup](install-automatic.md)

## Українська

**VPI 1.3.1 для World of Tanks EU 2.4.2.2, збірка #1018.** У спільному ZIP оберіть `Manual-Install/Standard` для звичайного інтерфейсу або `Manual-Install/Crosshairs` для сумісної конфігурації Crosshairs API. Не об’єднуйте варіанти. За інших конфліктів рекомендуємо Setup.

1. Закрийте WoT і розпакуйте архів. Не запускайте Setup, якщо обрали ручне встановлення.
2. Перевірте, чи немає в `mods\2.4.2.2\` і його вкладених теках старих копій VPI. Якщо переходите зі Setup, спочатку вимкніть його автооновлення або видаліть попередній оновлювач. Для попередніх ручних установок зробіть резервну копію і приберіть лише старі файли VPI. Не видаляйте чужі моди або всю теку `res_mods`.
3. Скопіюйте теку `mods` лише з обраного варіанта у корінь гри. Перевірте, що обидва файли лежать безпосередньо в `<тека гри>\mods\2.4.2.2\`: `vpi.index_1.3.1.wotmod` і `vpi-native-ui_1.3.1.wotmod`. Не розпаковуйте самі `.wotmod`.
4. Запустіть гру та перевірте віджет VPI. На чистому профілі онлайн-рейтинги вимкнені. Щоб їх увімкнути, прочитайте [умови доступу до даних EU](eu-data-consent.md) і виберіть **Налаштування VPI → Дані EU → Увімк.** Вибір, зроблений у новій версії з явною згодою, може зберегтися. Старе «Увімк.» зі збірки без запиту згоди не вмикає онлайн-рейтинги.

**Що встановлюється.** Лише ядро VPI (Alpha-05) і обраний пакет інтерфейсу. Manager, Bootstrap, SupportHost, Helper, Updater і завдання Windows не додаються. Мод може сповістити про нову версію, але не встановить її сам. Після патча WoT дочекайтеся сумісної збірки, а не переносьте ці файли до нової теки версії.

**Можливі конфлікти.** Ручна копія не перевіряє і не узгоджує ресурси інших модів. Crosshairs API та інші моди ангара можуть замінити ту саму сторінку, і віджет VPI або частина інтерфейсу зникне. XVM та інші моди статистики можуть дублювати або перекривати рейтинг у списках команд, на Tab чи в маркерах. Моди контактів і результатів теж можуть замінити відповідний екран. Стара або друга копія VPI може зірвати завантаження мода. Якщо є конфлікт, закрийте гру, приберіть саме ці два файли і скористайтеся Setup. Видалення файлів не стирає локальну історію.

**Зворотний зв’язок:** [g.mr.kinichuk@gmail.com](mailto:g.mr.kinichuk@gmail.com). Вкажіть версії WoT і VPI, інші моди та кроки до відтворення. [Повідомлення про приватність Setup](../PRIVACY.md) описує обробку рейтингів і місцевих даних; відмінності ручної установки наведено вище та в [умовах доступу до даних EU](eu-data-consent.md).

## English

**VPI 1.3.1 for World of Tanks EU 2.4.2.2, build #1018.** In the complete ZIP, choose `Manual-Install/Standard` for the standard interface or `Manual-Install/Crosshairs` for a compatible Crosshairs API configuration. Do not combine the variants. Use Setup for other conflicts.

1. Close WoT and extract the archive. Do not run Setup if you choose manual installation.
2. Check `mods\2.4.2.2\` and its subfolders for older copies of VPI. If switching from Setup, first disable its automatic updates or uninstall the previous updater. For a previous manual installation, back up and remove only the old VPI packages. Leave unrelated mods and the `res_mods` folder alone.
3. Copy the `mods` folder from only the chosen variant into the game root. Check that both files are directly in `<game folder>\mods\2.4.2.2\`: `vpi.index_1.3.1.wotmod` and `vpi-native-ui_1.3.1.wotmod`. Don’t extract the `.wotmod` files themselves.
4. Start the game and check the VPI widget. Online ratings are off on a fresh profile. To enable them, read the [EU data and API access notice](eu-data-consent.md) and select **VPI settings → EU data → On**. An existing profile can retain an explicit choice made in a consent-aware version. A legacy On setting from a build without a consent step does not enable ratings.

**What gets installed.** Only VPI Core (Alpha-05) and the chosen UI package. No Manager, Bootstrap, SupportHost, Helper, Updater, or Windows scheduled task is added. The mod can show an update notice but cannot install the update itself. After a WoT patch, wait for a compatible build instead of copying these files into a new version folder.

**Possible conflicts.** Manual copying does not scan for or resolve shared UI resources. Crosshairs API or another hangar mod can replace the same page, hiding the VPI widget or part of the interface. XVM and other ratings mods can duplicate or cover numbers in team panels, Tab or battle markers. Contacts and results mods can replace their respective screens. An old or duplicate VPI package may prevent VPI from loading. If something conflicts, close the game, remove those two VPI files and use Setup. Removing them does not delete local history.

**Feedback:** [g.mr.kinichuk@gmail.com](mailto:g.mr.kinichuk@gmail.com). Include the WoT and VPI versions, other mods, and the steps to reproduce. The [Setup privacy notice](../PRIVACY.md) describes rating requests and local storage. The differences for manual installation are described above and in the [EU data and API access notice](eu-data-consent.md).
