# Legend of Student Yuki — *The Student Challenges the Master*

A 3D anime samurai duel with a story mode, a stage map, an upgrade dojo and unlockable characters.
It plays in desktop browsers and on phones, always in landscape.
A silver-haired swordswoman in a straw hat walks the trials of the old school and finally surpasses her master in a golden clash.

## Play it

The game is a static page. Fetching the models and music needs a web server, so opening
`index.html` straight from disk (`file://`) will not work.

```bash
# from the repository root
python3 -m http.server 8000
# then open http://localhost:8000
```

It also works as-is on GitHub Pages (Settings → Pages → deploy from the `main` branch, root folder).

First load downloads two character models (about 10 MB). Other characters load when a stage needs them, and the soundtrack streams in the background.

## Controls

| Action | Keyboard | Touch |
|---|---|---|
| Move | A / D or ← / → | Drag on the left side of the screen |
| Dash (invulnerable) | L or Shift | Flick quickly on the left side |
| Slash (3-hit combo) | J | 斬 |
| Guard / **parry** | K (tap just as the attack lands to parry) | 守 |
| Ultimate (when Ki is full) | Space | 閃 |
| Advance dialogue / skip cutscene | Enter / Esc | Tap / SKIP |

Phones held upright get the game rotated into landscape automatically; on Android it also tries to go full-screen and lock landscape.

## Story: the path of the student

| Stage | Name | Location | Opponent | First-clear reward |
|---|---|---|---|---|
| 1 | The Challenge | Crimson Courtyard | Master Kagen | — |
| 2 | The Bamboo Path | Bamboo Grove at night | Ink Soldier | — |
| 3 | Trial of Ink | Bamboo Grove at night | Ink Phantom | — |
| 4 | Violet Thunder | Moon-Mirror Lake shrine | Rin, the Violet Thunder rival | Rin (playable), Thunder Fang |
| 5 | Trial of Reflection | Moon-Mirror Lake shrine | Mirror Yuki | Moonlit Edge |
| 6 | The Crimson Ronin | Snow Pass temple gate | Tsubaki, Kagen's former student | Tsubaki (playable), Crimson Maple |
| 7 | The Golden Awakening | Crimson Courtyard at dusk | Master Kagen, golden | Golden Sun, Golden Sage outfit |

Every stage has its own intro and outro scenes. Story battles are fought as Yuki; once a stage is cleared it can be replayed with any unlocked character for more Mon and better stars.

## Progression

- **Mon** (coins) for every win: the stage reward (half on replays), plus 40 per star and 10 per perfect parry.
- **Stars**: ★ win · ★ finish above half health · ★ two perfect parries or take no damage.
- **Dojo upgrades** (5 ranks each): Vitality (+HP), Blade Mastery (+damage), Focus (+Ki gain), Reflex (longer parry window), Swiftness (speed and dash cooldown).
- **Katanas**: Plain, Crimson Maple, Moonlit Edge, Thunder Fang and Golden Sun. Each has its own stats, blade colour and sword trail.
- **Outfits**: three to five per character.
- **Characters**:
  - **Yuki**: balanced.
  - **Rin**: fast and builds Ki quickly, but fragile.
  - **Tsubaki**: heavy hitter, tough, slower.

  Each has her own ultimate.

Progress is saved in the browser (`localStorage`).

## Project layout

```
index.html                 the whole game (Three.js + three-vrm, loaded from jsDelivr)
models/yuki.vrm            Yuki (also restyled at runtime as Mirror Yuki)
models/kagen.vrm           Master Kagen (also restyled at runtime as the Ink Soldier / Ink Phantom)
models/rin.vrm             Rin
models/tsu.vrm             Tsubaki
music/*.mp3                soundtrack: title, dojo, calm, battle, ink, rin, mirror, snow, final, clash, finale
tools/music/synth.py       instrument models + mixer (koto, shakuhachi, taiko, strings, choir, bells, reverb)
tools/music/compose.py     the soundtrack cues
tools/rewrite_models.py    texture recolour / compression pass used to make models/*.vrm
```

### Regenerating the soundtrack

Needs Python 3 with `numpy` and `scipy`, plus `ffmpeg` with `libmp3lame`.

```bash
python3 tools/music/compose.py                     # the original seven cues -> music/*.mp3
python3 tools/music/compose.py title dojo rin snow # the newer themes
```

## Tech

- [Three.js](https://threejs.org/) r160: rendering, mirror floor (`Reflector`), bloom
- [@pixiv/three-vrm](https://github.com/pixiv/three-vrm) 3.4: VRM 0.x and 1.0 loading, MToon toon shading, spring-bone hair, facial expressions
- Two-bone IK for arms and legs, keyframed attack clips, Verlet-simulated hair, robes and scarves
- Characters are loaded on demand and unloaded when no scene needs them, to keep phone memory low
- Web Audio for sound effects and gapless, crossfaded music loops

## Credits and licences

- **Yuki** is based on *VRM1_Constraint_Twist_Sample*, © 2022 pixiv Inc. It is under the [VRM Public License 1.0](https://vrm.dev/licenses/1.0/), which allows modification and redistribution and does not require credit.
- **Master Kagen** is based on *Seed-san*. **Seed-san model by VirtualCast, Inc.** It is under the [VRM Public License 1.0](https://vrm.dev/en/licenses/1.0/), which allows modification and redistribution and requires credit.
- **Rin** is based on *three-vrm-girl*, © 2019–2021 pixiv Inc. It is under the [VRM Public License 1.0](https://vrm.dev/licenses/1.0/), which allows modification and redistribution and does not require credit.
- **Tsubaki** is based on the VRoid sample *Sendagaya Shibu*, released under CC0.
- All models were restyled for this game: recoloured textures, and added hats, hakama, robes, scarves, a headband, a beard and katanas.
- Three.js and three-vrm are MIT licensed.
- The music and all other art were made for this project.
