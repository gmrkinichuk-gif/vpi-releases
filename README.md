# Vehicle Performance Index (VPI)

**A free World of Tanks EU mod for seeing how you perform in each tank.** VPI compares your results with an EU Random Battle benchmark for the same vehicle, taking its role into account. On the displayed scale, **1.000** is the vehicle benchmark. Account and vehicle ratings have separate six-rank scales.

[Website and player lookup](https://vpi.vpi-metronom.workers.dev/) · [Українською](docs/guide.uk.md) · [Support the project](https://buymeacoffee.com/metronom) · [Report a bug](https://github.com/gmrkinichuk-gif/vpi-releases/issues)

> **Public download is not open yet.** The current screenshots show the test build. When a release is available, check the supported WoT EU client version and download instructions on the [Releases page](https://github.com/gmrkinichuk-gif/vpi-releases/releases).

## Where you’ll see VPI

| Where | What it shows |
| --- | --- |
| **Hangar** | The **Account** and **Vehicle** tabs show your ratings, ranks and progress to the next rank. **Trend** shows your own recorded battles. |
| **Battle loading** | Ratings alongside the teams. A dash means there is no value to show yet. |
| **In battle** | Ratings in the team panels, the roster you open with `Tab`, and the markers above vehicles. Hold `Alt` to see vehicle-specific VPI and counted battles where supported. In the team panels, the numbers take the place of the vehicle name while Alt is held. Release Alt to restore the normal view. |
| **After battle** | VPI on team results. You can also see VPI in a player’s **Achievements** profile or in **Contacts**, where data and that display are available. |
| **Settings** | Use the gear on the hangar widget to choose display surfaces, rank colours and transparency, and select **Digit slide** or **Count-up** for Alt transitions. You can turn battle animations off. |
| **Search in WoT settings** | VPI gives the standard game settings a new look and a **Find a setting** field. Open **Esc → Settings**, type part of a setting’s name, and choose a result to open the corresponding tab. The VPI widget’s own settings are still under its gear icon. |

<details>
<summary>Screenshots (11)</summary>

| Hangar: account | Hangar: vehicle |
| --- | --- |
| [![Hangar: account rating](https://vpi.vpi-metronom.workers.dev/assets/rank6-account.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-account.jpg) | [![Hangar: selected vehicle](https://vpi.vpi-metronom.workers.dev/assets/rank6-vehicle.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-vehicle.jpg) |
| **Team panels** | **Tab** |
| [![Battle: team panels](https://vpi.vpi-metronom.workers.dev/assets/rank6-battle-panels.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-battle-panels.jpg) | [![Battle: Tab team list](https://vpi.vpi-metronom.workers.dev/assets/rank6-battle-tab.png)](https://vpi.vpi-metronom.workers.dev/assets/rank6-battle-tab.png) |
| **Achievements** | **Contacts** |
| [![Achievements: player rating](https://vpi.vpi-metronom.workers.dev/assets/rank6-achievements.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-achievements.jpg) | [![Contacts: rating column](https://vpi.vpi-metronom.workers.dev/assets/rank6-contacts.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-contacts.jpg) |
| **Team results** | **VPI settings** |
| [![Post-battle: team results](https://vpi.vpi-metronom.workers.dev/assets/results-allies.webp)](https://vpi.vpi-metronom.workers.dev/assets/results-allies.webp) | [![VPI settings](https://vpi.vpi-metronom.workers.dev/assets/rank6-settings.jpg)](https://vpi.vpi-metronom.workers.dev/assets/rank6-settings.jpg) |

### Standard WoT settings with search

| Game | Graphics | Markers |
| --- | --- | --- |
| [![WoT settings: Game](docs/images/settings-wot-game.jpg)](docs/images/settings-wot-game.jpg) | [![WoT settings: Graphics](docs/images/settings-wot-graphics.jpg)](docs/images/settings-wot-graphics.jpg) | [![WoT settings: Markers](docs/images/settings-wot-markers.jpg)](docs/images/settings-wot-markers.jpg) |

[View the full website gallery](https://vpi.vpi-metronom.workers.dev/#examples).

</details>

## Quick start when the download opens

1. Close World of Tanks. On the [Releases page](https://github.com/gmrkinichuk-gif/vpi-releases/releases), match the supported EU client version and download that release’s Windows installer.
2. Run Setup and select the World of Tanks EU folder. If Setup finds a supported XVM profile, choose **Use VPI** to give VPI priority on overlapping displays or **Keep XVM statistics** to keep XVM there. Leave other mod choices unchanged unless you intend to change them. If you also use the Crosshairs API mod, follow the compatibility notes for the release.
3. Launch the game and open the VPI widget in the hangar. To use online EU ratings, review **EU data** in VPI settings and choose whether to enable them. The [privacy notice](PRIVACY.md) explains what is processed.
4. Open **Account**, choose a tank to see **Vehicle**, and play a supported battle to add a point to **Trend**. Trend uses local history of your own battles; replays are not added to it.
5. In battle, use **Tab** for the team table and hold **Alt** to see the vehicle-specific numbers. If you don’t see VPI, check **EU data**, the relevant display toggle, and your installer choice for XVM.

## What the rating covers

VPI focuses on EU Random Battles and ratings for supported tier VIII and higher vehicles. It uses performance measures suited to the tank’s role, such as damage or assistance. It does not award points for wins, destroyed vehicles or base defence. The account and vehicle scales share the same rating concept but use different rank thresholds. A dash or missing rating does not mean zero; some vehicles or player records do not have enough data. See the [rating guide and rank thresholds](https://vpi.vpi-metronom.workers.dev/#ranks).

## Data sources and privacy

Wargaming is the source of the official World of Tanks EU player statistics supplied through the [Wargaming Public API](https://developers.wargaming.net/). VPI calculates its own ratings. The [VPI Privacy Notice](PRIVACY.md) explains VPI’s processing and your options. For how Wargaming processes data in its own services, see the [Wargaming Privacy Policy](https://legal.wargaming.net/en/user-documents/privacy/privacy-policy/view). See also [World of Tanks EU](https://worldoftanks.eu/) and [Wargaming Player Support](https://www.wargaming.net/support/en/products/wot/).

## Downloads, support and licence

- Use the exact files and game version listed for a release. To check a downloaded installer on Windows, run `certutil -hashfile "<file>" SHA256` and compare it with the release’s `SHA256SUMS.txt`. Published manifests are recorded in [`releases/`](releases/README.md).
- For a [bug report](https://github.com/gmrkinichuk-gif/vpi-releases/issues/new), include the VPI build, WoT EU version, what you expected, steps to reproduce, and any relevant mods. Remove player names, account IDs, tokens and other personal data from logs and screenshots before attaching them.
- Supporting development and hosting is optional: [Buy Me a Coffee](https://buymeacoffee.com/metronom). VPI is free for personal, non-commercial use under its licence.
- Thanks to [WoTInspector](https://wotinspector.com/) for aggregate vehicle data and [WotStat](https://wotstat.info/) for battle-level research and validation data. No raw research datasets are distributed here.

This repository contains public documentation and release records, not the mod’s source code, private builds or server code. See [Licence](LICENSE), [Copyright](COPYRIGHT.md), [Third-party notices](THIRD_PARTY_NOTICES.md) and [Privacy](PRIVACY.md). Licence translations: [Українська](LICENSE.uk.md) · [Русский](LICENSE.ru.md). For redistribution or modpack permission, use the [Licensing & Permissions form](https://github.com/gmrkinichuk-gif/vpi-releases/issues/new?template=licensing-permissions.yml).

VPI is an unofficial player-made modification. It is not affiliated with, endorsed, sponsored or supported by Wargaming.

> This work includes trademarks and/or copyrighted works that are the exclusive property of Wargaming. All rights reserved by Wargaming. This work is unofficial and is not endorsed by Wargaming.
