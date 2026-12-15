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

## Open world

The game is now an open world, about 800 × 800 m, explored in third person with a day/night cycle.

| Area | What's there |
|---|---|
| Momiji Village 紅葉村 | Market stalls, the village shrine, a training yard, the smith's forge, Elder Hana and the villagers |
| Maple Dojo 紅葉道場 | Walled courtyard under the maples, where Master Kagen waits |
| Whispering Bamboo 竹林 | Dense bamboo, ink totems guarded by ink shades, and the bamboo shrine |
| Moonmirror Lake 月鏡湖 | A long red bridge to the island pavilion and four shore lanterns to light at night |
| Mirror Hill 鏡ヶ丘 | A torii path up to the mirror shrine and three bells to ring |
| Shirayuki Peak 白雪峰 | A snowy bandit fort with towers and ice crystals |
| Bandit Pass, Ronin Hollow | Bandit camps to clear |
| Golden Rice Fields 稲田 | Paddies, farmhouses, scarecrows and haystacks |

**Missions.** The story is retold as 8 main missions given by NPCs: talk, travel, break totems, light lanterns at night, ring bells and clear the fort. Each one ends with the side-view boss duel and all its moves. Win and you return to the world. There are also 5 side missions: herbs for the healer, two bandit bounties, ten golden koi charms, and a clean-sweep job for the smith. They reward Mon, free upgrade ranks and an outfit.

**Combat in the world.** You fight bandits in real time. There are four bandit types (swordsman, spearman, archer, oni brute) plus ink shades and ronin. Only two enemies attack at once, and each attack is telegraphed by a glint or a red warning ring. Parrying staggers an enemy. Cleared camps come back after a while.

**Breakables.** Crates, barrels, pots, sake jars, bamboo, fences, haystacks, scarecrows, training dummies, barricades, ice crystals and ink totems all break into physics debris. Many drop Mon, health or Ki orbs.

**Interactables.** You can talk to NPCs and open 18 chests. Shrines heal you, save your game, set your respawn point, let you rest until night or morning, and unlock fast travel. You can also ring bells, light lanterns, gather moonpetal herbs, collect koi charms and read signposts and the notice board.

**Map and journal (M).** The map shows explored areas, roads, camps and your objective. Tap a shrine you have found to travel there. Progress saves automatically.

## Controls

### Open world

| Action | Keyboard / mouse | Touch |
|---|---|---|
| Move / sprint | WASD, hold Shift to sprint | Floating joystick under your left thumb; push it past the top to lock auto-run |
| Look | Drag the mouse, wheel to zoom | Drag anywhere on the right half of the screen |
| Slash combo | J or click | 斬 |
| Charged heavy (hold) | U | 重 |
| Guard / parry | K | 守 |
| Dodge | Shift or L (tap) | 疾 |
| Jump · air slash · plunge | Space, then J or U in the air | 跳 |
| Ultimate (Ki full) | Q | 閃 |
| Talk / open / pray | E | Pop-up action pill (話 Talk, 箱 Open, 祈 Pray…) |

On phones the buttons follow the situation, as in PUBG-style games. Guard and Heavy only appear in combat (Heavy also in the air for the plunge). Ultimate appears and pulses when Ki is full. The action pill only shows near something you can use, and the controls step aside during dialogue.

Villagers follow daily routines. They walk between market stalls, doorways, the well, the notice board and the shrine, turning and easing into their steps. They steer around each other and you, and when they arrive they browse, pray, look around or chat with a neighbour.
| Map & journal | M | 地図 |
| Pause | Esc | Ⅱ |

### Boss duels

Touch play in duels uses an 8-way **D-pad** on the left and five action buttons on the right. Directions combine with Slash and Heavy to make the moves below.

| Action | Keyboard | Touch |
|---|---|---|
| Move / crouch | A D (or ← →) / S (or ↓) | D-pad |
| Jump | W or ↑ | D-pad ▲ |
| Dash | L or Shift, or double-tap a direction | 疾 |
| Slash / Heavy (hold) | J / U | 斬 / 重 |
| Guard / **parry** | K | 守 |
| Ultimate | Space | 閃 |
| Pause | Esc or P | Ⅱ |

### Move list

| Move | Input | What it does |
|---|---|---|
| Lunge | → + Slash | Long-reach thrust, staggers |
| Sweep | ↓ + Slash | Low attack that knocks down |
| Counter stance | ← + Slash | Catches the next attack and strikes back hard |
| Rising cut | Jump, then Slash right away | Launches into the air for a juggle |
| Air slash | Slash in the air | Juggle follow-up |
| Plunge | Heavy in the air | Dive down with a shockwave |
| Charged cleave | Hold Heavy, release | Guard-breaking blow; stronger the longer you hold |
| Ki wave | ↓ + Heavy | Ranged crescent wave (costs Ki) |
| Quickdraw | → + Heavy | Dashing iai cut (costs Ki) |
| Whirlwind | ← + Heavy | Two-hit spin (costs Ki) |

Jump over low sweeps, crouch under waves, and watch for red warning rings on the ground before area attacks.

### Longer fights

Every opponent has more health. Bosses now fight in **forms**: at set health thresholds they power up into a second (and for the final master, third) form with new attacks such as Rin's thunder flurry, Tsubaki's flame pillars and the Mirror copying your last move.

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
- Graphics settings (Low, High, Ultra): physically based floor materials per stage (stone, moss, water, snow) with normal and roughness maps and wet puddles, environment-map reflections, volumetric-style light shafts, and Ultra adds 4K shadow maps and high-resolution mirror reflections
- **Ray-traced Photo Mode** (pause → Ray-Traced Photo): path-traces the paused frame with [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer) for real reflections, soft shadows and bounced light. Real-time gameplay uses rasterised lighting; true ray tracing is only in Photo Mode
- Web Audio for sound effects and gapless, crossfaded music loops

## Credits and licences

- **Yuki** is based on *VRM1_Constraint_Twist_Sample*, © 2022 pixiv Inc. It is under the [VRM Public License 1.0](https://vrm.dev/licenses/1.0/), which allows modification and redistribution and does not require credit.
- **Master Kagen** is based on *Seed-san*. **Seed-san model by VirtualCast, Inc.** It is under the [VRM Public License 1.0](https://vrm.dev/en/licenses/1.0/), which allows modification and redistribution and requires credit.
- **Rin** is based on *three-vrm-girl*, © 2019–2021 pixiv Inc. It is under the [VRM Public License 1.0](https://vrm.dev/licenses/1.0/), which allows modification and redistribution and does not require credit.
- **Tsubaki** is based on the VRoid sample *Sendagaya Shibu*, released under CC0.
- All models were restyled for this game: recoloured textures, and added hats, hakama, robes, scarves, a headband, a beard and katanas.
- Three.js and three-vrm are MIT licensed.
- The music and all other art were made for this project.
