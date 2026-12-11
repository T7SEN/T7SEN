<p align="center">
  <img src="../assets/hero.svg" width="100%" alt="T7SEN, software developer in Saudi Arabia">
</p>

<h1 align="center">About T7SEN</h1>

<p align="center">
  Software developer in Saudi Arabia · Open to full-time roles and freelance work
</p>

I build things and ship them. So far that's web apps, an online card game, a Windows tray app, a Football Manager mod and Discord bots. Most of it is TypeScript, with C# for the game mod and Rust for the desktop app.

## What I've shipped

| Project | What it is | Built with |
| --- | --- | --- |
| [T7UI](https://github.com/T7SEN/fm-t7ui) | A Football Manager 27 mod that shows numbers where the game shows icons | C#, BepInEx 6, HarmonyX |
| [Coup Online](https://github.com/T7SEN/coup-online) | The bluffing card game, online in real time | Next.js, Cloudflare Workers, Durable Objects |
| [ArcheLab](https://github.com/T7SEN/ArcheLab) | Free fan tools for The First Descendant | Next.js, ProseMirror |
| [ResSwap](https://github.com/T7SEN/ResSwap) | A Windows tray app for stretched resolutions | Rust, Tauri 2, React |
| [Leviathan](https://github.com/T7SEN/Leviathan-old) | A Discord leveling bot with ranks and seasons | discord.js, SQLite |
| SystemSeven | A Discord bot for Twitch live alerts (private repo) | discord.js, Twitch API |
| [t7sen-url](https://github.com/T7SEN/t7sen-url) | My link page, with a live Twitch card and short links | Next.js 16, React 19 |
| [t7sen.com v2](https://github.com/T7SEN/portfolio) | My next site, a WebGPU particle field | three.js, GSAP, Lenis |

The full list, with dates, is in the [project index](../projects/README.md).

## How I work

- t7sen-url and t7sen.com v2 run a type check, lint and a build before a change counts as finished. Most of my projects also have Vitest or Playwright tests, and T7UI runs its xUnit tests on every push.
- t7sen.com v2 pins every dependency to an exact version.
- When a T7UI feature keeps failing after a game update, it switches itself off and the game carries on.
- Coup Online's rooms, matchmaking and room codes run in Cloudflare Durable Objects, and players who drop can rejoin.

## Get in touch

Every way to reach me is on [links.t7sen.com](https://links.t7sen.com).

---

<p align="center">
  <a href="https://github.com/T7SEN">Back to profile</a>
</p>
