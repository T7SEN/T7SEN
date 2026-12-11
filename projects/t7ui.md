<p align="center">
  <img src="../assets/card-t7ui.svg" width="600" alt="T7UI: Football Manager 27 shows condition and sharpness as icons. T7UI shows them as colored percentages.">
</p>

<h1 align="center">T7UI</h1>

<p align="center">
  Game mod · Beta · C# · BepInEx 6 · GPL-3.0
</p>

T7UI is a plugin for Football Manager 27 on Windows. Where the game shows condition, sharpness and jadedness as icons, T7UI shows them as colored numbers. It changes only what the game shows on screen and never writes to saves or the game's files.

## What it does

- **Squad condition.** Condition and Match Sharpness show as colored percentages in the Squad and Tactics tables, next to the game's Morale word.
- **Jadedness.** A colored number in the game's own Fatigue column.
- **Merged technicals.** Technical and Set Pieces become one alphabetical list in the player profile and the hover tooltip.
- **Match tiles.** The colored Condition % replaces the condition icon in the live match squad bar.

Every feature has its own switch, and so does every screen. Colors follow the game's own bands, or a player can set their own.

## Built for game patches

Football Manager updates can break a mod. When a T7UI feature keeps failing, it switches itself off and the game carries on. A health badge on the main menu shows how many features work, and a click on it shows why one is off.

## How it's built

- C# on .NET 6, running in BepInEx 6 IL2CPP
- Il2CppInterop to reach the game's code, HarmonyX to patch it
- Unity UI Toolkit for the in-game badge and panel
- Core logic tested with xUnit v3 on .NET 10, run on every push by GitHub Actions
- GPL-3.0-only, with the license header in every source file

## Status

Version 1.0.0-beta.2 came out on December 9, 2026. It's tested on FM27 27.2.0 from Game Pass. Steam and Epic should work but aren't tested yet.

## Links

- [Repository](https://github.com/T7SEN/fm-t7ui)
- [Releases](https://github.com/T7SEN/fm-t7ui/releases)
- [Install guide](https://github.com/T7SEN/fm-t7ui/blob/main/docs/bepinex-guide.md)

---

<p align="center">
  <a href="https://github.com/T7SEN">Back to profile</a>
</p>
