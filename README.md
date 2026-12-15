# Legend of Student Yuki — *The Student Challenges the Master*

A 3D anime samurai duel with a story mode, playable in desktop browsers and on phones (always in landscape).
A silver-haired swordswoman in a straw hat challenges her old master, passes the trials of the old school,
and finally surpasses him in a golden clash.

## Play it

The game is a single static page. Fetching the models and music needs a web server, so opening
`index.html` straight from disk (`file://`) will not work.

```bash
# from the repository root
python3 -m http.server 8000
# then open http://localhost:8000
```

It also works as-is on GitHub Pages (Settings → Pages → deploy from the `main` branch, root folder).

First load downloads about 10 MB of character models; the soundtrack (about 8 MB) streams in the background.

## Controls

| Action | Keyboard | Touch |
|---|---|---|
| Move | A / D or ← / → | Drag on the left side of the screen |
| Dash (invulnerable) | L or Shift | Flick quickly on the left side |
| Slash (3-hit combo) | J | 斬 |
| Guard / **parry** | K (tap just as he strikes to parry) | 守 |
| Golden Tempest (when Ki is full) | Space | 閃 |
| Advance dialogue / skip cutscene | Enter / Esc | Tap / SKIP |

Phones held upright get the game rotated into landscape automatically; on Android it also tries to go full-screen and lock landscape.

## Story

| | Chapter | Stage | Opponent |
|---|---|---|---|
| Prologue | — | Crimson Courtyard | — |
| 1 | The Challenge | Crimson Courtyard | Master Kagen |
| 2 | Trial of Ink | Bamboo Grove at night | Ink Phantom |
| 3 | Trial of Reflection | Moon-Mirror Lake shrine | Mirror Yuki |
| 4 | The Golden Awakening | Crimson Courtyard at dusk | Master Kagen (golden) |
| Epilogue | Beyond the Master | Crimson Courtyard | — |

Progress is saved in the browser; the title screen offers chapter select for every chapter reached.

## Project layout

```
index.html                 the whole game (Three.js + three-vrm, loaded from jsDelivr)
models/yuki.vrm            Yuki (also used, restyled at runtime, for Mirror Yuki)
models/kagen.vrm           Master Kagen (also used, restyled at runtime, for the Ink Phantom)
music/*.mp3                soundtrack: calm, battle, ink, mirror, final, clash, finale
tools/music/synth.py       instrument models + mixer (koto, shakuhachi, taiko, strings, choir, bells, reverb)
tools/music/compose.py     the seven cues
tools/rewrite_models.py    texture recolour / compression pass used to make models/*.vrm
```

### Regenerating the soundtrack

Needs Python 3 with `numpy` and `scipy`, plus `ffmpeg` with `libmp3lame`.

```bash
python3 tools/music/compose.py              # all cues -> music/*.mp3
python3 tools/music/compose.py battle ink   # just some
```

### Rebuilding the models

`tools/rewrite_models.py SOURCE.vrm OUT.vrm girl|master` recolours the hair, eyes and clothing, shrinks the textures and drops the unused parts of the original sample models (see credits).

## Tech

- [Three.js](https://threejs.org/) r160: rendering, mirror floor (`Reflector`), bloom
- [@pixiv/three-vrm](https://github.com/pixiv/three-vrm) 3.4: VRM loading, MToon toon shading, spring-bone hair, facial expressions
- Two-bone IK for arms and legs, keyframed attack clips, Verlet-simulated hair and robe ribbons
- Web Audio for sound effects and gapless, crossfaded music loops

## Credits and licences

- **Yuki** is based on *VRM1_Constraint_Twist_Sample* © 2022 pixiv Inc., [VRM Public License 1.0](https://vrm.dev/licenses/1.0/) (modification and redistribution allowed; credit not required).
- **Master Kagen** is based on *Seed-san*, **Seed-san model by VirtualCast, Inc.**, [VRM Public License 1.0](https://vrm.dev/en/licenses/1.0/) (modification and redistribution allowed; credit required).
- Both models were restyled for this game (recoloured textures, added hat, hakama, robes, beard and katana, hidden parts).
- Three.js and three-vrm are MIT licensed.
- Music and all other art were made for this project.
