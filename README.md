# Vehicle Performance Index (VPI)

<img src="https://vpi.vpi-metronom.workers.dev/assets/vpi-favicon.svg" width="72" height="72" alt="VPI logo">

**A free World of Tanks EU mod for seeing how you perform in each tank.** VPI compares your results with an EU Random Battle benchmark for the same vehicle, taking its role into account. On the displayed scale, **1.000** is the vehicle benchmark. Account and vehicle ratings have separate six-rank scales.

[Website and player lookup](https://vpi.vpi-metronom.workers.dev/) · [Українською](docs/guide.uk.md) · [VPI Terms / Правила VPI](docs/vpi-terms.md) · [Support the project](https://buymeacoffee.com/metronom) · [Report a bug](https://github.com/gmrkinichuk-gif/vpi-releases/issues)

> **Current GitHub release: VPI 1.3.1 for World of Tanks EU 2.4.2.2 (build #1018).** [Download VPI (manual or automatic)](https://github.com/gmrkinichuk-gif/vpi-releases/releases/download/v1.3.1/VPI-1.3.1-EU-Complete.zip) · [Release notes](https://github.com/gmrkinichuk-gif/vpi-releases/releases/tag/v1.3.1) · [WGMods listing](https://wgmods.net/8356/).

## Where you’ll see VPI

| Where | What it shows |
| --- | --- |
| **Hangar** | The **Account** and **Vehicle** tabs show your ratings, ranks and progress to the next rank. **Trend** shows your own recorded battles. The hangar notification centre displays VPI status and a link to the project website. |
| **Battle loading** | Ratings alongside the teams. A dash means there is no value to show yet. |
| **In battle** | Ratings in the team panels, the roster you open with `Tab`, and the markers above vehicles. Hold `Alt` to see vehicle-specific VPI and counted battles where supported. In the team panels, the numbers take the place of the vehicle name while Alt is held. Release Alt to restore the normal view. |
| **After battle** | VPI on team results. You can also see VPI in a player’s **Achievements** profile or in **Contacts**, where data and that display are available. |
| **Settings** | Use the gear on the hangar widget to choose display surfaces, rank colours and transparency, and select **Digit slide** or **Count-up** for Alt transitions. New settings use Count-up by default; saved choices are kept. You can turn battle animations off, check your automatic-update status, or use standard WoT windows while keeping VPI ratings. The project website link is at the bottom of each VPI settings tab. |
| **Search in WoT settings** | VPI gives the standard game settings a new look and a **Find a setting** field. Open **Esc → Settings**, type part of a setting’s name, and choose a result to open the corresponding tab. The VPI widget’s own settings are still under its gear icon. |

## In-game screenshots

Click any screenshot to open it at full size.

### Hangar

| Account rating | Vehicle rating |
| --- | --- |
| [![Account rating](https://vpi.vpi-metronom.workers.dev/assets/rank6-account.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-account.jpg) | [![Vehicle rating](https://vpi.vpi-metronom.workers.dev/assets/rank6-vehicle.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-vehicle.jpg) |

### In battle

| Team panels | Team roster (Tab) |
| --- | --- |
| [![Team panels](https://vpi.vpi-metronom.workers.dev/assets/rank6-battle-panels.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-battle-panels.jpg) | [![Team roster (Tab)](https://vpi.vpi-metronom.workers.dev/assets/rank6-battle-tab.png)](https://vpi.vpi-metronom.workers.dev/assets/rank6-battle-tab.png) |

### Profiles, contacts and results

| Achievements profile | Contacts list |
| --- | --- |
| [![Achievements profile](https://vpi.vpi-metronom.workers.dev/assets/rank6-achievements.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-achievements.jpg) | [![Contacts list](https://vpi.vpi-metronom.workers.dev/assets/rank6-contacts.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-contacts.jpg) |

| Post-battle team results | VPI settings |
| --- | --- |
| [![Post-battle team results](https://vpi.vpi-metronom.workers.dev/assets/results-allies.webp)](https://vpi.vpi-metronom.workers.dev/assets/results-allies.webp) | [![VPI settings](https://vpi.vpi-metronom.workers.dev/assets/rank6-settings.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-settings.jpg) |

### Standard WoT settings with search

| Game | Graphics | Markers |
| --- | --- | --- |
| [![WoT settings: Game](docs/images/settings-wot-game.jpg)](docs/images/settings-wot-game.jpg) | [![WoT settings: Graphics](docs/images/settings-wot-graphics.jpg)](docs/images/settings-wot-graphics.jpg) | [![WoT settings: Markers](docs/images/settings-wot-markers.jpg)](docs/images/settings-wot-markers.jpg) |

[View the full website gallery](https://vpi.vpi-metronom.workers.dev/#examples) · [Explore Blyakha in 3D](https://vpi.vpi-metronom.workers.dev/blyakha).

## Installation

The complete VPI 1.3.1 archive offers two installation methods. Close WoT, extract the ZIP, and choose one:

- **Auto-Install:** read `PRIVACY.md` and run [Windows Setup](docs/install-automatic.md) with the new VPI Manager. Automatic updates work if enabled.
- **Manual-Install:** choose Standard or Crosshairs and follow the [manual installation guide](docs/install-manual.md). Copy the provided `mods` folder into the game directory; no EXE or automatic updater is required. Do not mix the two UI variants or installation methods.

The original Setup ZIP remains available for existing direct links. Existing auto-updaters can still update compatible game packages; install the new Setup to get Manager. Setup 1.3.1 improves Steam library discovery, supports the reviewed official XVM 14.0.0.0024 profile and refreshes an older signed update cache before installation. The cosmetic token wallet and platoon competitions remain disabled for public users at launch.

Online EU ratings are off until you explicitly allow access in Setup or under VPI settings → EU data. Before installing, read the [VPI Privacy Policy](docs/privacy-policy.md) and [EU data and API access notice](docs/eu-data-consent.md). Downloading the archive does not give consent to data access.

Open **Account**, choose a tank to see **Vehicle**, and play a supported battle to add a point to **Trend**. Trend uses local history of your own battles; replays are not added to it. In battle, use **Tab** for the team table and hold **Alt** to see vehicle-specific numbers.

### Bloody Tab patch and the compatibility notice

If VPI Helper says it is waiting for a compatible build even though your WoT version matches this release, check for `tv.bloody.tabviewpatch_0.0.1.wotmod`. This Bloody component and VPI replace the same Tab files. Close WoT, run the same VPI Setup again, select **Use VPI** for this one conflict, and confirm the component can be disabled. Setup keeps a backup; you do not need to uninstall Bloody or delete your VPI data. If Bloody reinstalls this patch during an update, leave that component out of Bloody’s setup if it offers the option, or repeat the VPI Setup step.

## What the rating covers

VPI focuses on EU Random Battles and ratings for supported tier VIII and higher vehicles. It uses performance measures suited to the tank’s role, such as damage or assistance. It does not award points for wins, destroyed vehicles or base defence. The account and vehicle scales share the same rating concept but use different rank thresholds. A dash or missing rating does not mean zero; some vehicles or player records do not have enough data. See the [rating guide and rank thresholds](https://vpi.vpi-metronom.workers.dev/#ranks).

## Data sources and privacy

Wargaming is the source of the official World of Tanks EU player statistics supplied through the [Wargaming Public API](https://developers.wargaming.net/). VPI calculates its own ratings. The [VPI Privacy Notice](PRIVACY.md) explains VPI’s processing and your options. For how Wargaming processes data in its own services, see the [Wargaming Privacy Policy](https://legal.wargaming.net/en/user-documents/privacy/privacy-policy/view). See also [World of Tanks EU](https://worldoftanks.eu/) and [Wargaming Player Support](https://www.wargaming.net/support/en/products/wot/).

## Downloads, support and licence

- Use the exact files and game version listed for a release. To check a downloaded installer on Windows, run `certutil -hashfile "<file>" SHA256` and compare it with the release’s `SHA256SUMS.txt`. The complete ZIP is pinned separately in [v1.3.1-complete.sha256](releases/v1.3.1-complete.sha256). Published manifests are recorded in [`releases/`](releases/README.md).
- For a [bug report](https://github.com/gmrkinichuk-gif/vpi-releases/issues/new), include the VPI build, WoT EU version, what you expected, steps to reproduce, and any relevant mods. Remove player names, account IDs, tokens and other personal data from logs and screenshots before attaching them.
- Supporting development and hosting is optional: [Buy Me a Coffee](https://buymeacoffee.com/metronom). VPI is free for personal, non-commercial use under its licence.
- Thanks to [WoTInspector](https://wotinspector.com/) for aggregate vehicle data and [WotStat](https://wotstat.info/) for battle-level research and validation data. No raw research datasets are distributed here.

This repository contains public documentation and release records, not the mod’s source code, private builds or server code. See [Licence](LICENSE), [Copyright](COPYRIGHT.md), [Third-party notices](THIRD_PARTY_NOTICES.md) and [Privacy](PRIVACY.md). Licence translations: [Українська](LICENSE.uk.md) · [Русский](LICENSE.ru.md). For redistribution or modpack permission, use the [Licensing & Permissions form](https://github.com/gmrkinichuk-gif/vpi-releases/issues/new?template=licensing-permissions.yml).

VPI is an unofficial player-made modification. It is not affiliated with, endorsed, sponsored or supported by Wargaming.

> This work includes trademarks and/or copyrighted works that are the exclusive property of Wargaming. All rights reserved by Wargaming. This work is unofficial and is not endorsed by Wargaming.
