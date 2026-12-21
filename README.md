<p align="center">
  <img src="assets/branding/banner.png" width="100%" alt="Synthetic Creative AI — Where artificial intelligence meets creative engineering." />
</p>

# Synthetic Creative AI

A curated index of projects where AI agents meet creative engineering: renderers, games, simulations, 3D pipelines, code-driven film and the tools behind them.

Every entry links to its original source and says, in our own words, what was built and how it works. Model attributions are reported as the authors state them, and licenses as they are published. The goal is not the largest collection on GitHub but one where each link teaches something you can study, reproduce or extend.

The index is model-agnostic. Its first research round drew heavily on the community builds around GPT-6.3 Astra; it also covers work made with Claude, Gemini, open-weight models and multi-model setups, and it is meant to outlast any single release.

<sub>75 projects, each checked against its original source on 2026-12-17. Nothing listed has been run or reproduced by the maintainers yet.</sub>

## Editorial philosophy

- **Quality over quantity.** A short list worth studying beats a long list of links.
- **Code over hype.** Source, prompts and workflows count for more than views.
- **Reproducibility first.** Each entry says what you can run, read or reuse.
- **Depth over popularity.** Stars and engagement are never a selection criterion.
- **Model-agnostic.** Any vendor or open model, with attribution only as the author states it.
- **Open knowledge, honest attribution.** Canonical links, original descriptions, licenses stated.
- **Maintainability.** Plain Markdown and a small research ledger; no tooling for its own sake.

## How to read an entry

> **[Project](#how-to-read-an-entry)** — What it is and how it works, in one sentence. Featured entries add what makes them stand out.<br>
> `Tag` `Tag` · License · Demo, prompts or workflow when verified · Model attribution when the author states one

- Licenses are shown as SPDX identifiers or expressions. *No license* means the code is publicly viewable but not open source: reuse needs the author's permission. Split licenses, such as code and art, are spelled out, and documentation pages show their type instead.
- *Per the author* marks an author-reported claim, such as which model built a project. It has not been reproduced.
- *Per the repository history* or *per the repository docs* means the claim comes from commit metadata or project documentation rather than a statement in the README.
- *Unofficial fan work* marks a project set in someone else's fictional world. Such projects are listed only when they use their own code and assets or follow the rights holder's published fan-work guidelines.
- Each project appears once. Featured projects are not repeated in their category.
- Images come from what each author published (their README, social preview or project page) and are linked from the author's own repository or site, pinned to a commit where possible. They are shown only for projects with a declared license; projects without a suitable image appear in the list alone.

## Contents

- [01 — Featured projects](#01--featured-projects)
- [02 — Games & interactive worlds](#02--games--interactive-worlds)
- [03 — Rendering, shaders & GPU engineering](#03--rendering-shaders--gpu-engineering)
- [04 — Procedural generation & simulations](#04--procedural-generation--simulations)
- [05 — Blender, 3D modeling & reconstruction](#05--blender-3d-modeling--reconstruction)
- [06 — Code-driven film, animation & audio](#06--code-driven-film-animation--audio)
- [07 — Creative applications & experimental interfaces](#07--creative-applications--experimental-interfaces)
- [08 — Agent skills, tools & workflows](#08--agent-skills-tools--workflows)
- [09 — Benchmarks & reproducible experiments](#09--benchmarks--reproducible-experiments)
- [10 — Selected learning resources](#10--selected-learning-resources)

[Inclusion criteria](#inclusion-criteria) · [Contributing](#contributing) · [Acknowledgments & sources](#acknowledgments--sources) · [License](#license)

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 01 — Featured projects

Technical depth, unusually transparent artifacts (source, prompts, process records or method) and a declared license.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/w1379/Asia-One"><img src="https://raw.githubusercontent.com/w1379/Asia-One/a57373969d69eb91cf3a302ea41fa5e070b5eb2b/docs/gallery/luyin-city-opening.webp" width="100%" alt="Image from Asia One" /></a><br>
<b><a href="https://github.com/w1379/Asia-One">Asia One</a></b><br>
A Blender Python pipeline that builds the 45 km rotating cylinder city from the <i>Three-Body</i> novels in eleven stages, with checksummed asset manifests, proof renders and film edits. Both full prompts, the agent instructions, a process guide and a record of which checks were actually run are published.<br>
<sub><code>Blender Python</code> <code>Cycles</code> <code>Procedural modeling</code> · MIT · <a href="https://w1379.com/asia-one/">Gallery</a> · <a href="https://github.com/w1379/Asia-One/blob/HEAD/PROMPTS.md">Prompts</a> · <a href="https://github.com/w1379/Asia-One/blob/HEAD/docs/process.md">Process</a> · <a href="https://www.bilibili.com/video/BV1vVst6eELd/">Film</a> · Unofficial fan work. Built with GPT-6.2 Astra in Codex, per the author</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Noniv/atlantis"><img src="https://raw.githubusercontent.com/Noniv/atlantis/db852e84a0f47e7c211d5cd906d8e7288e245aad/.github/screenshots/canal.jpg" width="100%" alt="Image from Atlantis" /></a><br>
<b><a href="https://github.com/Noniv/atlantis">Atlantis</a></b><br>
A procedural city you can fly through, rendered in WebGPU with GPU-culled instancing, cascaded shadows, deferred lighting, canal reflections and temporal anti-aliasing, with synthesized music. The starting prompt, the art bible, the concept images and the self-review method (an isolated critic subagent plus scripted GPU timing) are published beside readable source.<br>
<sub><code>WebGPU</code> <code>WGSL</code> <code>Procedural city</code> · MIT · <a href="https://noniv.github.io/atlantis/">Demo</a> · <a href="https://github.com/Noniv/atlantis/blob/HEAD/prompt.txt">Prompt</a> · <a href="https://github.com/Noniv/atlantis/blob/HEAD/artstyle.md">Art bible</a> · Built with Claude Code (Fable 5.2), per the author</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/wustep/instruments"><img src="https://raw.githubusercontent.com/wustep/instruments/82bcd436de63296539bf1965980b96e50066182d/apps/web/public/og/instruments-grand.jpg" width="100%" alt="Image from Instruments" /></a><br>
<b><a href="https://github.com/wustep/instruments">Instruments</a></b><br>
Sixteen physically modeled acoustic instruments (waveguide strings, bowed friction, reed and lip valves, struck membranes) synthesized in AudioWorklets without samples, calibrated against reference recordings and playable from MIDI. The calibration method, the research notes and the enforced agent rules are documented, and the README states which model wrote the code and which composed each piece.<br>
<sub><code>Web Audio</code> <code>AudioWorklet</code> <code>Physical modeling</code> · MIT · <a href="https://instruments-wustep.vercel.app">Play</a> · <a href="https://github.com/wustep/instruments/blob/main/AGENTS.md">Agent rules</a> · Code by Claude Opus 5.5 and Fable 5.2 in Claude Code, per the author</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/anteloc/ldraw-nova"><img src="https://raw.githubusercontent.com/anteloc/ldraw-nova/379be7a4c7b0954a4bc87ac8690ba92dd770630e/img/ldraw-nova-yt-thumb.jpg" width="100%" alt="Image from ldraw-nova" /></a><br>
<b><a href="https://github.com/anteloc/ldraw-nova">ldraw-nova</a></b><br>
A toolkit that lets coding agents design LDraw brick models: JSON build plans, part search, collision checks, headless renders and MuJoCo stability tests that point to the failing lines of a model. It ships the build prompt, a reference atlas and a scored benchmark with briefs, rubric and scorer.<br>
<sub><code>LDraw</code> <code>MuJoCo</code> <code>Agent tooling</code> · AGPL-3.0 · <a href="https://youtu.be/YDjjxGqWpgU">Demo video</a> · <a href="https://github.com/anteloc/ldraw-nova/blob/HEAD/prompts/ldraw-generative-tooling.md">Build prompt</a> · <a href="https://github.com/anteloc/ldraw-nova/blob/HEAD/instructions.md">Agent instructions</a> · Built with GPT-6 Astra and Claude Opus 5.5, per the author</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/HarleyCoops/Math-To-Manim"><img src="https://repository-images.githubusercontent.com/919420364/c4b4ea57-057c-44d0-b0a0-c3949c88b21b" width="100%" alt="Image from Math-To-Manim" /></a><br>
<b><a href="https://github.com/HarleyCoops/Math-To-Manim">Math-To-Manim</a></b><br>
Agent harnesses that turn mathematical results, preprints and Lean statements into Manim and Blender films, plus a reinforcement-learning environment that scores open models on their actual renders. Each film has a run record that lists its known defects, and the production prompts, source and reward rubric are published.<br>
<sub><code>Manim</code> <code>Blender</code> <code>Lean</code> · MIT · <a href="https://harleycoops.github.io/Math-To-Manim/">Gallery</a> · <a href="https://github.com/HarleyCoops/Math-To-Manim/blob/main/papers/transcendence-382/prompt_mythos.txt">Example prompt</a> · <a href="https://github.com/HarleyCoops/Math-To-Manim/blob/main/docs/MYTHOS_PIPELINE.md">Pipeline</a> · Harnesses for Claude, Gemini and GPT models, per the author</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/terrapapagalli1516/quake-srp"><img src="https://raw.githubusercontent.com/terrapapagalli1516/quake-srp/7afeca8b4e2cebdcc99a8d0fc85ce96f86cb08f9/screenshots/2026-e1m1.png" width="100%" alt="Image from Quake-SRP" /></a><br>
<b><a href="https://github.com/terrapapagalli1516/quake-srp">Quake-SRP</a></b><br>
WinQuake ported to Rust from the original C source, using only the standard library and no <code>unsafe</code> code: software renderer, QuakeC virtual machine, physics and sound mixer. Agent branches merged only after pixel, audio and demo-playback comparisons against a headless build of id Software's C code, and the remaining divergences are listed.<br>
<sub><code>Rust</code> <code>Software rendering</code> <code>Differential testing</code> · GPL-2.0 · <a href="https://quake-srp.pages.dev">Play</a> · <a href="https://github.com/terrapapagalli1516/quake-srp/blob/main/STATUS.md">Status</a> · <a href="https://news.ycombinator.com/item?id=50016312">Discussion</a> · Built with Claude Code, per the author</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/gokayfem/shader-skills"><img src="https://github.com/gokayfem/shader-skills/releases/download/showcase-previews-v1/example-sdf-2d-poster.webp" width="100%" alt="Image from Shader Skills" /></a><br>
<b><a href="https://github.com/gokayfem/shader-skills">Shader Skills</a></b><br>
An agent skill for procedural GLSL: a GPU-tested function library (signed distance fields, noise and its derivatives), a transitive include bundler and a lint-and-compile checker. Shaders compile under glslang and ANGLE, frame timings come with a reproduction method, and with-and-without-skill evaluations and reusable task prompts are published.<br>
<sub><code>GLSL</code> <code>WebGL2</code> <code>Agent Skills</code> · MIT · <a href="https://github.com/gokayfem/shader-skills/tree/main/prompts">Task prompts</a> · <a href="https://github.com/gokayfem/shader-skills/blob/main/skills/shader-art-coding/SKILL.md">Skill</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/witnesstodark/broken-sky"><img src="https://raw.githubusercontent.com/witnesstodark/broken-sky/6d76844bbeaf478773c5150b855a810da20c7813/docs/media/readme/road.webp" width="100%" alt="Image from World of Oldcraft: The Broken Sky" /></a><br>
<b><a href="https://github.com/witnesstodark/broken-sky">World of Oldcraft: The Broken Sky</a></b><br>
A small online RPG in Unreal Engine 5.9, with 37 quests, six races, a dedicated multiplayer server and simulated adventurers, built by coding agents working mostly alone and reviewed through play. The repository publishes the original brief, a build-by-build history and the token budget behind each phase.<br>
<sub><code>Unreal Engine</code> <code>C++</code> <code>Multiplayer</code> · MIT (code), CC BY 4.0 (art) · <a href="https://witnesstodark.itch.io/the-broken-sky">Play</a> · <a href="https://github.com/witnesstodark/broken-sky/blob/HEAD/wiki/pages/brief.html">Brief</a> · <a href="https://github.com/witnesstodark/broken-sky/blob/HEAD/docs/HISTORY.md">History</a> · <a href="https://youtu.be/q_KPwp2OXBM">Video</a> · Built with Claude Fable 5.2 and Opus 5.5, reviewed by GPT-6.2 Astra, per the author</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b><a href="https://github.com/simonw/battledrones">Battle Drones</a></b><br>
A mobile real-time strategy game on a deterministic TypeScript simulation, with lockstep online play, an experimental audio-modem multiplayer mode, replays and a harness in which language models command armies under fog of war. The prompt of every agent session is published and tied to its commits, next to a write-up of how the game was built.<br>
<sub><code>TypeScript</code> <code>Deterministic simulation</code> <code>Multiplayer</code> · Apache-2.0 · <a href="https://simonw.github.io/battledrones/">Play</a> · <a href="https://github.com/simonw/battledrones/blob/main/web-session-prompts.md">Session prompts</a> · <a href="https://github.com/simonw/battledrones/blob/main/AGENT-BATTLES.md">Model battles</a> · <a href="https://simonwillison.net/2026/Oct/20/battledrones/">Write-up</a> · Built with Claude Code for web, per the author</sub>
</td>
<td width="50%" valign="top">
<b><a href="https://github.com/davisbuilds/oneshots">oneshots</a></b><br>
An archive of single-brief agent runs (Blender films, a path tracer, a gate-level CPU, an orrery, games). Runs keep the verbatim brief, the agent's own progress log, numbered snapshots, the model used and reproduction steps; runs since the format was introduced also count human interventions, and CI validators enforce it.<br>
<sub><code>Agent runs</code> <code>Provenance</code> <code>WebGL</code> · MIT · <a href="https://github.com/davisbuilds/oneshots/releases">Builds</a> · <a href="https://github.com/davisbuilds/oneshots/tree/main/runs">Runs and briefs</a> · <a href="https://github.com/davisbuilds/oneshots/blob/main/RUNS.md">Run format</a> · Model recorded per run</sub>
</td>
</tr>
</table>


<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 02 — Games & interactive worlds

Playable games and explorable worlds with published source and a documented process.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/jason-c-dev/backroad-rally"><img src="https://raw.githubusercontent.com/jason-c-dev/backroad-rally/e5542f96b9a9a2912fdaa160396054e81f022f23/docs/images/slide-sunset.jpg" width="100%" alt="Image from Backroad Rally" /></a><br><sub><b>Backroad Rally</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/derek-wangpch/OpenCityMaker"><img src="https://raw.githubusercontent.com/derek-wangpch/OpenCityMaker/dc78e7fe87809470bfe13f95cee6c90b195cd2dd/docs/images/citymaker-game.png" width="100%" alt="Image from CityMaker" /></a><br><sub><b>CityMaker</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/breineng/how-to-suck"><img src="https://img.itch.zone/aW1nLzI5ODk0MzA3LnBuZw==/original/R8ScKX.png" width="100%" alt="Image from How To Suck" /></a><br><sub><b>How To Suck</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/LeeHongji/last-light-arcade"><img src="https://raw.githubusercontent.com/LeeHongji/last-light-arcade/2ad9ac50341ee8f0bf1e1ab7b77e2bf4d0cda32d/docs/media/knee-down-mesa.png" width="100%" alt="Image from Last Light Arcade" /></a><br><sub><b>Last Light Arcade</b></sub></td>
</tr>
</table>

- **[Backroad Rally](https://github.com/jason-c-dev/backroad-rally)** — Top-down diorama rally game that an agent first built in Unreal Engine 5, then ported to Three.js and Rapier, with weather-dependent grip, ghost runs and handling regression tests.<br>
  `Three.js` `Rapier` `Unreal Engine` · MIT · [Play](https://jason-c-dev.github.io/backroad-rally/) · [Making-of](https://github.com/jason-c-dev/backroad-rally/blob/HEAD/docs/making-of/README.md) · Built with Claude Opus 5.5 in Claude Code, per the author

- **[CityMaker](https://github.com/derek-wangpch/OpenCityMaker)** — 2048-style puzzle whose 132 tiles are procedurally modeled Three.js buildings from twelve cities, with a reusable agent skill for reference-driven modeling and geometry contract tests.<br>
  `Three.js` `TypeScript` `Agent Skills` · MIT · [Play](https://citymaker.0to1app.com) · [Modeling skill](https://github.com/derek-wangpch/OpenCityMaker/blob/HEAD/.agents/skills/building-reference-modeling/SKILL.md) · [Creation record](https://github.com/derek-wangpch/OpenCityMaker/blob/HEAD/docs/CREATION.md) · Building geometry by GPT-6 Astra, per the author

- **[Driftwing](https://github.com/KyleBuildsAI/driftwing)** — Endless procedural flight game on Three.js WebGPU with worker-streamed LOD terrain, seeded landmarks and weather, per-aircraft flight models, procedural audio and a voice-driven copilot.<br>
  `Three.js` `WebGPU` `Procedural terrain` · *No license* · [Play](https://kylebuildsai.github.io/driftwing/) · [Original prompt](https://github.com/KyleBuildsAI/driftwing#about-this-project) · [Specs](https://github.com/KyleBuildsAI/driftwing/tree/HEAD/docs/specs) · Built with Claude Opus 5.5 in Claude Code, per the author

- **[Ebru](https://github.com/Furkiozknn/ebru)** — Turkish paper-marbling puzzle in Three.js: closed-form drop, awl and comb deformations move paint polygons, pigment is stencil-rendered, and an autoplay bot verifies every lesson.<br>
  `Three.js` `WebGL` `Simulation` · MIT · [Play](https://furkiozknn.github.io/ebru/) · [Prompts](https://github.com/Furkiozknn/ebru/blob/main/prompts/ebru.md) · Built with Claude Fable 5.1 and 5.2 in Claude Code, per the author

- **[How To Suck](https://github.com/breineng/how-to-suck)** — First-person co-op Unity game for up to four players with host-authoritative networked simulation, suction physics, loot fired as projectiles, online lobbies and Blender-made assets.<br>
  `Unity` `C#` `Netcode` · MIT · [Play](https://breineng.itch.io/how-to-suck) · [Implementation plan](https://github.com/breineng/how-to-suck/blob/HEAD/docs/implementation-plan/README.md) · [Video](https://www.youtube.com/watch?v=tvfLzNi_Xsw) · Built with GPT-6 Astra in Codex, per the author

- **[Last Light Arcade](https://github.com/LeeHongji/last-light-arcade)** — Four single-file pixel-art games on raw WebGL2 with ray-marched or code-built worlds, Bayer-dithered palettes and synthesized audio, plus deterministic headless capture for the trailer.<br>
  `WebGL2` `GLSL` `Pixel art` · MIT · [Play](https://last-light-arcade.2020124002.workers.dev) · [Prompts](https://github.com/LeeHongji/last-light-arcade/tree/HEAD/prompts) · Built with Claude Fable 5.2 and Opus 5.5 in Claude Code, per the author

- **[Normal Service](https://github.com/skibitsky/normal-service)** — Half-hour narrative 3D game about a wartime radio sound artist, with code-built sets, a generated Web Audio score, three endings and automated playthroughs of every route.<br>
  `Three.js` `Web Audio` `Playwright` · *No license* · [Play](https://skibitsky.github.io/normal-service/) · [Development notes](https://github.com/skibitsky/normal-service/blob/HEAD/DEVELOPMENT.md) · Built with GPT-6.3 Astra, per the author

- **[The County](https://github.com/TheMizeGuy/fable-5.2-potatobench)** — Potato-farming strategy game built end to end by one agent from a one-line brief: deterministic simulation, Three.js terrain, synthesized audio, balance-testing bots and browser tests.<br>
  `TypeScript` `Three.js` `Deterministic simulation` · MIT · [Play](https://themizeguy.github.io/fable-5.2-potatobench/) · [Design](https://github.com/TheMizeGuy/fable-5.2-potatobench/blob/main/docs/DESIGN.md) · Built with Claude Fable 5.2 in Claude Code, per the author

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 03 — Rendering, shaders & GPU engineering

Renderers, engines and shader collections written with or for coding agents.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/gokayfem/glsl-studies"><img src="https://github.com/gokayfem/glsl-studies/releases/download/readme-previews-v1/mechanical-02.webp" width="100%" alt="Image from GLSL Studies" /></a><br><sub><b>GLSL Studies</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/jakildev/IrredenEngine"><img src="https://raw.githubusercontent.com/jakildev/IrredenEngine/c0457ccf5739ce1eca6732bed5424e8699e01bb1/docs/images/irriden_engine_baner.png" width="100%" alt="Image from Irreden Engine" /></a><br><sub><b>Irreden Engine</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/meshy-dev/ThreeRT"><img src="https://raw.githubusercontent.com/meshy-dev/ThreeRT/055fd112000c23a1e5ea59f52f7a0dcab470ff7f/site/media/bistro/hero-three.webp" width="100%" alt="Image from ThreeRT" /></a><br><sub><b>ThreeRT</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/sergioffpc/umbra"><img src="https://raw.githubusercontent.com/sergioffpc/umbra/c7d1dcb4ffec02b42f5438d89711180e9767ae2e/docs/images/showcase.png" width="100%" alt="Image from Umbra" /></a><br><sub><b>Umbra</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/voyager-so/vork"><img src="https://repository-images.githubusercontent.com/1447586025/c7dc900b-e055-48b4-868b-d204b7fe09a3" width="100%" alt="Image from vork" /></a><br><sub><b>vork</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Noniv/web-ocean"><img src="https://raw.githubusercontent.com/Noniv/web-ocean/a07c7fd522ef0a897601c114f927a49d93d95520/docs/front.jpg" width="100%" alt="Image from Web Ocean" /></a><br><sub><b>Web Ocean</b></sub></td>
</tr>
</table>

- **[GLSL Studies](https://github.com/gokayfem/glsl-studies)** — 653 procedural GLSL ES 3.00 studies in 44 collections (materials, fur, terrain, fluids, optics), plus the 347 Shader Skills showcases, with recorded methods and sources and glslang and WebGL validation.<br>
  `GLSL` `WebGL2` `Raymarching` · MIT · [Agent workflow](https://github.com/gokayfem/glsl-studies/blob/HEAD/AGENTS.md) · Agent workflow documented; model not named

- **[Irreden Engine](https://github.com/jakildev/IrredenEngine)** — Isometric voxel engine in C++23 with OpenGL and Metal backends and ECS prefabs, now developed by a fleet of coding agents with render-verification and backend-parity skills.<br>
  `C++23` `OpenGL` `Metal` · MIT · [Agent fleet](https://github.com/jakildev/IrredenEngine/blob/master/docs/fleet/README.md) · Claude Code agent fleet, per the repository docs

- **[ThreeRT](https://github.com/meshy-dev/ThreeRT)** — Native runtime for three.js on wgpu: a drop-in path-traced renderer for ray-tracing GPUs, hybrid ray tracing for the WebGPU renderer, and small desktop and mobile app packaging.<br>
  `three.js` `Rust` `Path tracing` · MIT · [Site](https://threert.dev) · [Agent skills](https://github.com/meshy-dev/ThreeRT/tree/main/.claude/skills) · Recent commits co-authored by coding agents, per the repository history

- **[Umbra](https://github.com/sergioffpc/umbra)** — Command-line physically based path tracer for USD stages that renders color, albedo, normal, depth and denoised outputs to OpenEXR across NUMA nodes, with a render-farm mode.<br>
  `C++` `OpenUSD` `Path tracing` · Apache-2.0 · [About the project](https://github.com/sergioffpc/umbra#about-this-project) · Written with Claude, per the author

- **[vork](https://github.com/voyager-so/vork)** — Rust engine on Vulkan and Metal in which agents write scene files and review renders: path and spectral tracing, motion graphics, physics and fluids, with SDKs and an agent skill.<br>
  `Rust` `Vulkan` `Metal` · MIT OR Apache-2.0 · [Site](https://vork.world/) · [Skill](https://github.com/voyager-so/vork/blob/HEAD/skills/vork/SKILL.md)

- **[Web Ocean](https://github.com/Noniv/web-ocean)** — Engine-free real-time WebGPU ocean in one 61 KB HTML file: FFT waves, foam and whitecaps, sun glitter, a physically based sunset sky with clouds, bloom and tone mapping.<br>
  `WebGPU` `WGSL` `FFT` · MIT · [Demo](https://ocean-noniv.vercel.app/) · [How it was made](https://github.com/Noniv/web-ocean#how-it-was-made) · Built with Claude Code (Opus 5.5), per the author

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 04 — Procedural generation & simulations

Worlds, terrain, vegetation and physical systems generated from rules and mathematics.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Chaotic-Pendulum/Gensokyo-3D"><img src="https://raw.githubusercontent.com/Chaotic-Pendulum/Gensokyo-3D/0f4b4c13c4bd850d8136ff0e98b4234c78c7b6a1/Gallery/scenes/01.jpg" width="100%" alt="Image from Gensokyo 3D" /></a><br><sub><b>Gensokyo 3D</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/DaMacDev/ExpoRush"><img src="https://raw.githubusercontent.com/DaMacDev/ExpoRush/3c4b261f86e797e2cbb44f9825f6b389af208e0b/docs/readme-hero.jpg" width="100%" alt="Image from LAAS (ExpoRush)" /></a><br><sub><b>LAAS (ExpoRush)</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/rreusser/rreusser.github.io"><img src="https://repository-images.githubusercontent.com/1031082257/3f396e51-f7f5-4d3e-89d1-0352f2f1403e" width="100%" alt="Image from rreusser.github.io notebooks" /></a><br><sub><b>rreusser.github.io notebooks</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/greggman/sedon"><img src="https://repository-images.githubusercontent.com/1244176516/3e0f821e-1fae-4a86-9edd-3a2eca3e3adf" width="100%" alt="Image from Sedon" /></a><br><sub><b>Sedon</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/SamG-Coder/ProcThreeTree"><img src="https://raw.githubusercontent.com/SamG-Coder/ProcThreeTree/2bb8c3a6348533b3d3d4b739ebeff6338530f264/docs/images/scene-designer.webp" width="100%" alt="Image from TreeGen Studio" /></a><br><sub><b>TreeGen Studio</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/raguilar011095/planet_heightmap_generation"><img src="https://orogen.studio/preview.png" width="100%" alt="Image from World Orogen" /></a><br><sub><b>World Orogen</b></sub></td>
</tr>
</table>

- **[Gensokyo 3D](https://github.com/Chaotic-Pendulum/Gensokyo-3D)** — Procedurally modeled Touhou fan world: Blender Python modeling scripts, a custom C++/Direct3D 11 walkthrough engine across 33 regions, and frame-reproducible shot scripts for a Cycles short.<br>
  `C++` `Direct3D 11` `Blender Python` · MIT · [Film and builds](https://github.com/Chaotic-Pendulum/Gensokyo-3D/releases/tag/film-4k-v1.0) · Unofficial fan work. Built with GPT-6.3 Astra, per the author

- **[LAAS (ExpoRush)](https://github.com/DaMacDev/ExpoRush)** — Seed-reproducible 4 × 4 km browser world: eroded heightfields, carved rivers, grammar-grown trees, GPU scattering, a physically based atmosphere, volumetric clouds and CDLOD terrain in WebGPU.<br>
  `WebGPU` `WGSL` `Terrain` · MIT · [Demo](https://damacdev.github.io/ExpoRush/) · [Brief](https://github.com/DaMacDev/ExpoRush/blob/main/PROJECT_LAAS_v2.md) · [Working notes](https://github.com/DaMacDev/ExpoRush/blob/main/STATUS.md) · Built with Claude Fable 5, per the author

- **[rreusser.github.io notebooks](https://github.com/rreusser/rreusser.github.io)** — Interactive math and physics notebooks (stable fluids, Kuramoto–Sivashinsky, channel-flow DNS, Kerr geodesics) ported to Observable Notebook Kit with regl and WebGPU.<br>
  `WebGPU` `Simulation` `MCP` · MIT · [Example notebook](https://rreusser.github.io/notebooks/stable-fluids/) · [Notebook MCP server](https://github.com/rreusser/mcp-observable-notebookkit-debug) · [Write-up](https://rreusser.github.io/notebooks/rewriting-my-website-in-observable-notebook-kit/) · Ported with Claude Code through an MCP feedback loop, per the author

- **[Sedon](https://github.com/greggman/sedon)** — Node-graph procedural 3D content generator on WebGPU compute and render pipelines, with geometry nodes such as bevel, cached evaluation, live previews and undo, aimed at large scenes from small files.<br>
  `WebGPU` `WGSL` `Node graph` · MIT · [Demo](https://greggman.github.io/sedon/?anim=1) · [Notes on the process](https://github.com/greggman/sedon#vibe-coding) · Written by Claude under the author's supervision, per the author

- **[TreeGen Studio](https://github.com/SamG-Coder/ProcThreeTree)** — Browser studio for recipe-based procedural trees, plants and terrain scenes, with a library of more than 1,500 models, a shader graph, visual scripting and exporters for major engines.<br>
  `Three.js` `Procedural vegetation` `WebMCP` · MIT · [Demo](https://samg-coder.github.io/ProcThreeTree/) · Commits co-authored by Devin and Claude Fable 5.2, per the repository history

- **[World Orogen](https://github.com/raguilar011095/planet_heightmap_generation)** — Browser planet builder that derives terrain from simulated plate tectonics, then layers climate, rivers and lakes, ice ages, geology, ores and food potential using named, simplified models.<br>
  `three.js` `Plate tectonics` `Climate` · GPL-3.0 · [Demo](https://orogen.studio/) · [Agent notes](https://github.com/raguilar011095/planet_heightmap_generation/blob/main/CLAUDE.md) · Commits co-authored by Claude Opus 5.5, per the repository history

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 05 — Blender, 3D modeling & reconstruction

Scripted modeling, CAD and reconstruction of real and imagined places and objects.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/yuechen-li-dev/Aetheris"><img src="https://github.com/user-attachments/assets/e1fe63d5-9ce1-4a84-8e71-6046f2a40df3" width="100%" alt="Image from Aetheris" /></a><br><sub><b>Aetheris</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/danielsobrado/Codex-and-Blender"><img src="https://raw.githubusercontent.com/danielsobrado/Codex-and-Blender/e2d41423437e7ed9142ab2991a8b68d15ea85515/docs/images/forestInterior.jpg" width="100%" alt="Image from Codex and Blender" /></a><br><sub><b>Codex and Blender</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/flowith-ai/OpenShanshui"><img src="https://raw.githubusercontent.com/flowith-ai/OpenShanshui/a468ff02c67ef5e705d9072b2dd2dfb31346e6f4/docs/stills/still-1.0s.jpg" width="100%" alt="Image from OpenShanshui" /></a><br><sub><b>OpenShanshui</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Roboparty/Scene2Sim"><img src="https://repository-images.githubusercontent.com/1385212125/55550228-572a-4e1e-b6e8-b6d5269efd40" width="100%" alt="Image from Scene2Sim" /></a><br><sub><b>Scene2Sim</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Ivan666jjj/yuanmingyuan-restoration"><img src="https://raw.githubusercontent.com/Ivan666jjj/yuanmingyuan-restoration/a6818aca361a01295fe5a429f47bda1e44c0a648/public/images/restorations/haiyantang.webp" width="100%" alt="Image from Yuanmingyuan Digital Restoration" /></a><br><sub><b>Yuanmingyuan Digital Restoration</b></sub></td>
</tr>
</table>

- **[Aetheris](https://github.com/yuechen-li-dev/Aetheris)** — Code-first boundary-representation CAD kernel in C# that compiles a typed modeling language into exact STEP AP242 solids, with sheet metal, FEA, manufacturing annotations and drawings.<br>
  `C#` `B-rep CAD` `STEP` · AGPL-3.0 · [Showcase](https://aetheris-difference-engine-showcase.yuechenli.workers.dev/) · [Development history](https://github.com/yuechen-li-dev/Aetheris/blob/HEAD/docs/development/history/README.md) · Built with GPT, Claude and Gemini models, per the author

- **[AHA-3D](https://github.com/KevinXu02/aha-3d)** — Agentic real-to-sim pipeline that rebuilds a filmed room as an editable Blender scene, with agents authoring and checking geometry, materials and lighting against photos.<br>
  `Blender Python` `Real-to-sim` `Agent Skills` · Apache-2.0 · [Demo](https://kevinxu02.github.io/real2sim-indoor-site/aha3d/) · [Pipeline](https://github.com/KevinXu02/aha-3d/blob/HEAD/docs/PIPELINE.md) · [Paper](https://arxiv.org/abs/2612.15487)

- **[Codex and Blender](https://github.com/danielsobrado/Codex-and-Blender)** — Git-controlled Blender pipeline: YAML specs and bpy scripts build scenes headlessly, renders pass structural and image checks, and a bounded agent loop applies source corrections.<br>
  `Blender Python` `YAML` `Render checks` · MIT · [Demo](https://danielsobrado.github.io/Codex-and-Blender/) · [Review prompt](https://github.com/danielsobrado/Codex-and-Blender/blob/main/prompts/visual_review.md) · [Agent rules](https://github.com/danielsobrado/Codex-and-Blender/blob/main/AGENTS.md) · Built with GPT-6 Astra in Codex, per the author

- **[OpenShanshui](https://github.com/flowith-ai/OpenShanshui)** — Blender Python and Cycles kit that stages 570 AI-painted ink-landscape peaks along a 10 km camera flight, with scripted materials, compositing, per-frame layout data and a three.js port.<br>
  `Blender Python` `Cycles` `three.js` · MIT · [Web version](https://flowith-ai.github.io/OpenShanshui/examples/web/) · [Original post](https://flowith.io/community/ink-then-mountains-570-painted-peaks-coded-in-bl) · Code by a coding agent and paintings by Nano Banana 3, per the author

- **[Scene2Sim](https://github.com/Roboparty/Scene2Sim)** — Real-to-sim toolkit that splits 3D Gaussian splats into PBR meshes with convex collision, exports USD and MJCF, verifies settling in MuJoCo and generates seeded scene variants.<br>
  `Gaussian splatting` `OpenUSD` `MuJoCo` · MIT · [Demo](https://huggingface.co/spaces/Wgeorge321/roboparty-real2sim-showcase) · [Original request](https://github.com/Roboparty/Scene2Sim/blob/main/USER_REQUEST.md) · [Agent rules](https://github.com/Roboparty/Scene2Sim/blob/main/AGENTS.md)

- **[USDCraft](https://github.com/NVlabs/USDCraft)** — Agent framework that models everyday objects as Python programs from text, images or scans, checks them against renders and measurements, and exports URDF and USD with PhysX action tests.<br>
  `OpenUSD` `PhysX` `Agent framework` · Apache-2.0 · [Project page](https://nvlabs.github.io/USDCraft/v2) · [Golden prompts](https://github.com/NVlabs/USDCraft/tree/HEAD/tests/golden/prompts) · [Paper](https://arxiv.org/abs/2612.03411)

- **[Yuanmingyuan Digital Restoration](https://github.com/Ivan666jjj/yuanmingyuan-restoration)** — Bilingual atlas reconstructing 77 Old Summer Palace scenes from 18th-century albums and Lei-family drawings, pairing Blender massing models with AI repaints and citing sources and prompts per scene.<br>
  `Blender` `Digital heritage` `Image models` · MIT · [Atlas](https://ivan666jjj.github.io/yuanmingyuan-restoration/) · [Scene data and prompts](https://github.com/Ivan666jjj/yuanmingyuan-restoration/blob/HEAD/src/data/scenes.json) · Image models recorded per scene

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 06 — Code-driven film, animation & audio

Films, animation and sound produced from code, and the tools that render them.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/petergpt/cpp-3d-styles"><img src="https://raw.githubusercontent.com/petergpt/cpp-3d-styles/21d98c164488e72c8a36d21b4824247d39ea9118/films/sora-in-cpp/shots/coffee/frame.jpg" width="100%" alt="Image from C++ 3D Styles" /></a><br><sub><b>C++ 3D Styles</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/showlab/Code2Video"><img src="https://raw.githubusercontent.com/showlab/Code2Video/637509294e936b231d220bb555cf74eeedcb9dfd/assets/videos/veo/Hanoi.gif" width="100%" alt="Image from Code2Video" /></a><br><sub><b>Code2Video</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/kajisho5/ffmpeg-skill"><img src="https://repository-images.githubusercontent.com/1356077516/f66b5343-33ba-4d7f-b3cc-72c5eab733f0" width="100%" alt="Image from ffmpeg-skill" /></a><br><sub><b>ffmpeg-skill</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/heygen-com/hyperframes"><img src="https://repository-images.githubusercontent.com/1177402105/22efe22c-0a60-4b45-90ef-316575d95375" width="100%" alt="Image from HyperFrames" /></a><br><sub><b>HyperFrames</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/OpenMontageInc/OpenMontage"><img src="https://repository-images.githubusercontent.com/1195360525/9b7633b4-c132-44c4-ad39-656c70b89d55" width="100%" alt="Image from OpenMontage" /></a><br><sub><b>OpenMontage</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/flowith-ai/remake-everything"><img src="https://raw.githubusercontent.com/flowith-ai/remake-everything/893710ab55d89f3301dca854f3911b9b59c3a705/docs/media/wall.webp" width="100%" alt="Image from Remake Everything" /></a><br><sub><b>Remake Everything</b></sub></td>
</tr>
</table>

- **[C++ 3D Styles](https://github.com/petergpt/cpp-3d-styles)** — 630 six-second C++ 3D style studies and 15 longer films, each with source and a look recipe, plus an agent skill that adapts a chosen style to a new story.<br>
  `C++` `Metal` `Agent Skills` · MIT · [Gallery](https://cpp-3d-styles.petergostev.chatgpt.site/) · [Skill](https://github.com/petergpt/cpp-3d-styles/blob/main/skills/code-to-video-cpp/SKILL.md)

- **[Code2Video](https://github.com/showlab/Code2Video)** — Planner, coder and critic agents storyboard, write and visually refine Manim code for educational videos, evaluated on the released MMMC set against pixel-space video generators.<br>
  `Manim` `Python` `Multi-agent` · MIT · [Project page](https://showlab.github.io/Code2Video/) · [Paper](https://arxiv.org/abs/2510.01174)

- **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** — Agent skill and MCP server wrapping 41 typed local FFmpeg tools (cuts, captions, reframing, loudness, multicam, delivery checks), with generated schemas and verification of every output.<br>
  `FFmpeg` `MCP` `Agent Skills` · MIT · [Docs](https://kajisho5.github.io/ffmpeg-skill/) · [Skill](https://github.com/kajisho5/ffmpeg-skill/blob/main/SKILL.md)

- **[HyperFrames](https://github.com/heygen-com/hyperframes)** — Renderer that steps timed HTML, CSS and JavaScript compositions frame by frame in headless Chrome and encodes reproducible MP4 with FFmpeg; ships a CLI, a block catalog and agent skills.<br>
  `HTML/CSS` `Headless Chrome` `FFmpeg` · Apache-2.0 · [Examples](https://hyperframes.heygen.com/examples) · [Skills](https://github.com/heygen-com/hyperframes/tree/main/skills/hyperframes)

- **[OpenMontage](https://github.com/OpenMontageInc/OpenMontage)** — Agent-orchestrated video production framework: YAML pipeline manifests and Markdown stage skills drive tools for scripting, asset generation, Remotion and FFmpeg rendering, and post-render checks.<br>
  `Python` `Remotion` `FFmpeg` · AGPL-3.0 · [Site](https://openmontage.video/) · [Prompt gallery](https://github.com/OpenMontageInc/OpenMontage/blob/main/PROMPT_GALLERY.md) · [Pipelines](https://github.com/OpenMontageInc/OpenMontage/tree/main/pipeline_defs)

- **[Remake Everything](https://github.com/flowith-ai/remake-everything)** — Agent skill and Python/FFmpeg tooling that rebuilds reference shots as code-rendered 3D scenes matched frame by frame, with SSIM diffs, comparison films, playable scenes and glTF export.<br>
  `Blender` `FFmpeg` `Agent Skills` · MIT · [Gallery](https://flowith-ai.github.io/remake-everything/) · [Skill](https://github.com/flowith-ai/remake-everything/blob/main/skills/remake-everything/SKILL.md) · Published remakes made with GPT-6.3 Astra in Codex, per the author

- **[Remotion Agent Skills](https://github.com/remotion-dev/skills)** — Official Remotion skills for agents writing React-based programmatic video: composition structure, timing, captions, map animation, rendering, Studio editing and upgrades.<br>
  `Remotion` `React` `Agent Skills` · *No license* · [Best-practices skill](https://github.com/remotion-dev/skills/tree/main/skills/remotion-best-practices)

- **[Strudel MCP (live-coding-music-mcp)](https://github.com/williamzujkowski/live-coding-music-mcp)** — MCP server that drives Strudel live-coding sessions through Playwright: pattern editing, playback, audio capture with FFT, tempo and key analysis, music-theory generators, and MIDI import and export.<br>
  `Strudel` `MCP` `Web Audio` · AGPL-3.0 · [Example patterns](https://github.com/williamzujkowski/live-coding-music-mcp/tree/main/patterns/examples)

- **[Zero Likes](https://github.com/simonw/zero-likes)** — Thirty-second vertical short composited on the CPU in C++ from six generated image triptychs, with simulated tears, procedural coins, a synthesized score and narration, and a hash-checked render.<br>
  `C++` `CPU rendering` `FFmpeg` · *No license* · [Film](https://static.simonwillison.net/static/2026/slop-video.mp4) · [Prompts](https://github.com/simonw/zero-likes/blob/HEAD/Zero-Likes-prompts.md) · Made with GPT-6.3 Astra in the ChatGPT app, per the author

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 07 — Creative applications & experimental interfaces

Tools for making things, with AI agents or models inside the workflow.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Adam-CAD/CADAM"><img src="https://raw.githubusercontent.com/Adam-CAD/CADAM/f48474f129358ae2c338c2e578f4711eb6c2ba06/benchmarks/13-v8-engine.gif" width="100%" alt="Image from CADAM" /></a><br><sub><b>CADAM</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Misakago/langcore-live2d-studio"><img src="https://raw.githubusercontent.com/Misakago/langcore-live2d-studio/8f5021d61034fc10957e4776c4bf114c43c88404/docs/previews/studio-desktop.webp" width="100%" alt="Image from LangCore Live2D Studio" /></a><br><sub><b>LangCore Live2D Studio</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/gulnoorCheema/OpenEngineering"><img src="https://gulnoorcheema.github.io/OpenEngineering/social/home.png" width="100%" alt="Image from OpenEngineering" /></a><br><sub><b>OpenEngineering</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Robinnnnn/yt-guitar-tabs"><img src="https://raw.githubusercontent.com/Robinnnnn/yt-guitar-tabs/03b4e2a1e1d957bed138925c0b02e874bd3d84a3/docs/images/autumn-leaves.jpg" width="100%" alt="Image from YouTube to Guitar Tabs" /></a><br><sub><b>YouTube to Guitar Tabs</b></sub></td>
</tr>
</table>

- **[CADAM](https://github.com/Adam-CAD/CADAM)** — Browser text- and image-to-CAD app in which a language model writes parametric OpenSCAD, rendered with OpenSCAD-WASM; dimensions become live sliders and models export to STL, SCAD or DXF.<br>
  `OpenSCAD` `WebAssembly` `Parametric CAD` · GPL-3.0 · [App](https://adam.new/cadam) · [Example prompts and outputs](https://github.com/Adam-CAD/CADAM/tree/master/benchmarks)

- **[LangCore Live2D Studio](https://github.com/Misakago/langcore-live2d-studio)** — Browser workbench that rigs layered anime character art with a custom WebGL2 Bezier-warp deformer, pendulum hair physics and local MediaPipe face tracking, plus an agent skill for new characters.<br>
  `WebGL2` `MediaPipe` `Agent Skills` · AGPL-3.0 · [Demo](https://langcore-live2d-studio.togetherconsider.workers.dev/) · [Skill](https://github.com/Misakago/langcore-live2d-studio/blob/main/.agents/skills/nb3-live2d-studio/SKILL.md)

- **[OpenEngineering](https://github.com/gulnoorCheema/OpenEngineering)** — Scroll-driven interactive 3D explainers for engines, gears, differentials and watch escapements, with mechanics computed in tested TypeScript and editable Blender part sources.<br>
  `React Three Fiber` `TypeScript` `Blender` · MIT · [Site](https://gulnoorcheema.github.io/OpenEngineering/) · [Brief](https://github.com/gulnoorCheema/OpenEngineering/blob/HEAD/docs/ASTRA-BRIEF.md) · [Build log](https://github.com/gulnoorCheema/OpenEngineering/blob/HEAD/docs/BUILD-LOG.md) · Built with GPT-6 Astra, per the author

- **[YouTube to Guitar Tabs](https://github.com/Robinnnnn/yt-guitar-tabs)** — Turns solo guitar recordings into time-aligned tablature: a note detector and fretboard mapper draft it, an optional multimodal model reviews passages, and a gesture-driven player plays it back.<br>
  `Audio` `Python` `Agent Skills` · MIT · [App](https://youtubetoguitartabs.com/) · [Skill](https://github.com/Robinnnnn/yt-guitar-tabs/blob/HEAD/.agents/skills/yt-guitar-tabs/SKILL.md)

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 08 — Agent skills, tools & workflows

Editor bridges, skills and toolkits that give agents real creative-engineering capabilities.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/samuelgursky/davinci-resolve-mcp"><img src="https://raw.githubusercontent.com/samuelgursky/davinci-resolve-mcp/0b150f773b4edbbf5e9944a76c6fc0c430107828/docs/images/control-panel/01-overview.png" width="100%" alt="Image from DaVinci Resolve MCP Server" /></a><br><sub><b>DaVinci Resolve MCP Server</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/healkeiser/fxhoudinimcp"><img src="https://repository-images.githubusercontent.com/1164114452/a00da9a8-bbc4-4861-b32a-f19e860fc249" width="100%" alt="Image from fxhoudinimcp" /></a><br><sub><b>fxhoudinimcp</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/instruktlabs/kiln"><img src="https://raw.githubusercontent.com/instruktlabs/kiln/abc397e776836998be8747401dd9596fc2cdc548/site/src/assets/live-games/sheepdog-sim.webp" width="100%" alt="Image from Kiln" /></a><br><sub><b>Kiln</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/CoplayDev/unity-mcp"><img src="https://repository-images.githubusercontent.com/950564038/eca80507-594c-42f0-b5b5-c1f7443ea535" width="100%" alt="Image from MCP for Unity" /></a><br><sub><b>MCP for Unity</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/8beeeaaat/touchdesigner-mcp"><img src="https://raw.githubusercontent.com/8beeeaaat/touchdesigner-mcp/4a9aa4e73e0f9c39faf8398cb8cf91e2a5b0e774/assets/particle_on_youtube.png" width="100%" alt="Image from TouchDesigner MCP" /></a><br><sub><b>TouchDesigner MCP</b></sub></td>
</tr>
</table>

- **[3DCodeVerse](https://github.com/gaoypeng/3dcodeverse)** — Research plugin that has coding agents write 3D objects and scenes as code (Blender, three.js, CadQuery, GLSL, URDF), with measure-render-gate tools, a judge subagent, training data and evals.<br>
  `Agent Skills` `Blender Python` `CadQuery` · Apache-2.0 · [Site](https://3dcodeverse.com) · [Harness](https://github.com/gaoypeng/3dcodeverse/blob/HEAD/harness/README.md) · [Paper](https://arxiv.org/abs/2610.22341)

- **[Blender Agent Skills](https://github.com/EL4CTEO/blender-skills)** — 28 agent skills and 45 headless Blender Python tools for modeling, materials, rigging, animation, rendering and export, each returning JSON checks, with a published with-and-without comparison.<br>
  `Blender Python` `Agent Skills` `Verification` · MIT · [Comparison](https://el4cteo.github.io/blender-skills/comparison/) · [Comparison protocol](https://github.com/EL4CTEO/blender-skills/blob/main/docs/comparison/protocol/README.md)

- **[cad (cli-cad)](https://github.com/andrewimm/cli-cad)** — Parametric CAD toolkit for coding agents: Python part scripts produce exact Open CASCADE solids with named features, measurement checks, deterministic renders, FEA, slicing and STEP/3MF export.<br>
  `Open CASCADE` `Python` `Agent Skills` · Apache-2.0 · [Skill](https://github.com/andrewimm/cli-cad/blob/HEAD/skills/cad/SKILL.md) · [Eval results](https://github.com/andrewimm/cli-cad/blob/HEAD/docs/EVAL_RESULTS.md)

- **[DaVinci Resolve MCP Server](https://github.com/samuelgursky/davinci-resolve-mcp)** — MCP server over DaVinci Resolve Studio's scripting API with documented API coverage, guarded editing, grading and render helpers, offline media analysis and bundled agent skills.<br>
  `DaVinci Resolve` `MCP` `Python` · MIT · [API coverage](https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/docs/reference/api-coverage.md)

- **[fxhoudinimcp](https://github.com/healkeiser/fxhoudinimcp)** — MCP server running inside Houdini with tools spanning SOPs, LOPs/USD, DOPs, PDG, COPs, HDAs, VEX and rendering, plus validated network building and version-matched documentation search.<br>
  `Houdini` `MCP` `USD` · MIT · [Docs](https://healkeiser.github.io/fxhoudinimcp/)

- **[Game Studio skills](https://github.com/openai/plugins/tree/main/plugins/game-studio)** — Official agent skill bundle for browser games: engine choice across Phaser, Three.js and React Three Fiber, glTF asset shipping, sprite pipelines, HUD design and browser playtesting.<br>
  `Three.js` `Phaser` `Agent Skills` · MIT per plugin manifest; no repository license · [Skills](https://github.com/openai/plugins/tree/main/plugins/game-studio/skills) · [References](https://github.com/openai/plugins/tree/main/plugins/game-studio/references)

- **[godot-mcp](https://github.com/satelliteoflove/godot-mcp)** — Godot editor add-on and MCP server built for agent self-verification: a frozen game clock with stepped time, structured runtime state digests, real input injection and scripted scenario setup.<br>
  `Godot` `MCP` `Playtesting` · MIT · [Tool docs](https://github.com/satelliteoflove/godot-mcp/tree/main/docs/tools)

- **[Kiln](https://github.com/instruktlabs/kiln)** — Procedural asset engine exposed over MCP, CLI and SDK: agents write JavaScript geometry programs, get multi-view renders and structural checks, and export parametric GLB assets.<br>
  `MCP` `Three.js` `glTF` · MIT · [Scenes](https://kilnstudio.tools/scenes/) · [Skills](https://github.com/instruktlabs/kiln/tree/main/skills)

- **[MCP for Blender](https://github.com/ahujasid/mcp-for-blender)** — Blender add-on and MCP server that lets agents run Python in a live Blender session, capture multi-view renders to check their work, and import library or generated assets.<br>
  `Blender` `MCP` `Python` · GPL-3.0 · [Demo video](https://www.youtube.com/watch?v=DqgKuLYUv00)

- **[MCP for Unity](https://github.com/CoplayDev/unity-mcp)** — Unity Editor bridge exposing MCP tools for scenes, assets, C# scripts, tests, profiling and builds, with multi-instance routing, tool groups and Roslyn script validation.<br>
  `Unity` `C#` `MCP` · MIT · [Tool reference](https://coplaydev.github.io/unity-mcp/reference/tools) · [Paper](https://doi.org/10.1145/3757376.3771417)

- **[TouchDesigner MCP](https://github.com/8beeeaaat/touchdesigner-mcp)** — Connects agents to TouchDesigner through its WebServer DAT for node creation, parameter edits, error checks and TOP image capture, with workflow skills served over MCP.<br>
  `TouchDesigner` `MCP` `Real-time visuals` · MIT · [Demo video](https://youtu.be/V2znaqGU7f4) · [Skills](https://github.com/8beeeaaat/touchdesigner-mcp/tree/main/plugins/touchdesigner/skills)

- **[Unreal MCP in Unreal Editor](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor)** — Epic's experimental MCP server inside the Unreal Editor: C++ or Python toolsets exposed through on-demand tool search, covering actors, Blueprints, materials, PCG, Sequencer and automation tests.<br>
  `Unreal Engine` `MCP` `Official docs` · Engine documentation

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 09 — Benchmarks & reproducible experiments

Same prompts across models, published outputs and a stated method for judging them.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/dimitrismallis/CADTestBench"><img src="https://raw.githubusercontent.com/dimitrismallis/CADTestBench/a165711e35fc9f4f72e6bf50180b34c2cd2c016d/assets/CADTestBenchViewer.png" width="100%" alt="Image from CADTestBench" /></a><br><sub><b>CADTestBench</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/waynchi/gamedevbench"><img src="https://raw.githubusercontent.com/waynchi/gamedevbench/54589a477d6c1a15255707a861db6b01126797aa/assets/taxonomy-examples.png" width="100%" alt="Image from GameDevBench" /></a><br><sub><b>GameDevBench</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/nagi-studio/nagi-bench"><img src="https://bench.nagi.fun/og-1200.png?v=2026-10-19-3" width="100%" alt="Image from NAGI Bench" /></a><br><sub><b>NAGI Bench</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/vibeprevisbench/vibeprevisbench"><img src="https://raw.githubusercontent.com/vibeprevisbench/vibeprevisbench/ec8f54240f3842bb5265ef7864620639dbe4e1e4/assets/fig_stats_cards.png" width="100%" alt="Image from VibePrevisBench" /></a><br><sub><b>VibePrevisBench</b></sub></td>
</tr>
</table>

- **[3DCodeBench](https://github.com/gaoypeng/3dcodebench)** — Models write Blender 5.0 Python that procedurally builds objects across 212 Infinigen-derived categories, scored on executability, image and shape similarity and judges, plus a human-preference arena.<br>
  `Blender Python` `Procedural 3D` `Arena` · Apache-2.0 · [Arena](https://www.3dcodebench.com/arena) · [Prompts](https://github.com/gaoypeng/3dcodebench/tree/main/prompts) · [Paper](https://arxiv.org/abs/2606.01057)

- **[Agent Demos](https://github.com/RezAIT00/agent-demos)** — Archive of about a hundred creative-coding briefs, each given verbatim to agent and model combinations, keeping every output and video, the agent's notes and per-run metadata such as harness and effort.<br>
  `Three.js` `WebGPU` `Same-prompt comparison` · *No license* · [Gallery](https://rezait00.github.io/agent-demos/) · [Prompts](https://github.com/RezAIT00/agent-demos/tree/main/prompts) · Model and harness recorded per run

- **[CADTestBench](https://github.com/dimitrismallis/CADTestBench)** — Text-to-CAD benchmark that replaces shape-similarity metrics with executable B-rep tests per prompt, with versioned data, pinned CadQuery and published baseline generations.<br>
  `CadQuery` `B-rep` `Executable tests` · MIT · [Viewer](https://cadtestbench-viewer.vercel.app/) · [Dataset](https://huggingface.co/datasets/dimitrismallis/CADTestBench) · [Paper](https://arxiv.org/abs/2605.07807)

- **[Frontier3DBench](https://github.com/Einsia/Frontier3D)** — 145 tasks scoring coding agents that script Blender objects and scenes or build interactive Unreal Engine levels, with a generation harness, judge-based evaluation and weighted scoring.<br>
  `Blender` `Unreal Engine` `Agent evaluation` · Apache-2.0 · [Site](https://lab.einsia.ai/frontier3dbench) · [Scoring](https://github.com/Einsia/Frontier3D/blob/HEAD/docs/en/scoring.md) · [Paper](https://arxiv.org/abs/2611.09017)

- **[GameDevBench](https://github.com/waynchi/gamedevbench)** — 333 Godot development tasks drawn from tutorials, covering 2D and 3D graphics, UI and gameplay, measuring agent success with and without image- and video-based visual feedback.<br>
  `Godot` `Agent evaluation` `Visual feedback` · Apache-2.0 · [Site](https://waynechi.com/gamedevbench) · [Paper](https://arxiv.org/abs/2602.11103)

- **[How GPS Works (Hvordan GPS virker)](https://github.com/Citaborg/how-does-gps-work)** — Thirteen models build an animated Norwegian explainer about GPS from one verbatim prompt; every output ships with redacted session logs, timings, token costs and analysis.<br>
  `Three.js` `WebGL` `Same-prompt comparison` · MIT (plus third-party notices) · [Results](https://www.bredland.no/gps/) · [Prompt](https://github.com/Citaborg/how-does-gps-work/blob/main/USER_PROMPTS.md) · [Session evidence](https://github.com/Citaborg/how-does-gps-work/blob/main/docs/SESSION_EVIDENCE.md)

- **[NAGI Bench](https://github.com/nagi-studio/nagi-bench)** — Fixed creative-coding tasks (voxel world, mechanical watch, shooter, physics explainer film, SVG drawing) run verbatim across model, harness and effort combinations, with blind pairwise voting.<br>
  `Three.js` `SVG` `Blind voting` · MIT · [Site](https://bench.nagi.fun/) · [Cases and prompts](https://github.com/nagi-studio/nagi-bench/blob/main/cases.json)

- **[Vibecode Benchmarks](https://senko.net/vibecode-bench/)** — Running benchmark that gives each model one fixed prompt for five single-file browser games and publishes every playable result with its source gist, harness, effort, cost and build time.<br>
  `Single-file HTML` `WebGL2` `Same-prompt comparison` · *No license* (source gists) · Model and harness labeled per result

- **[VibePrevisBench](https://github.com/vibeprevisbench/vibeprevisbench)** — 242 tasks in which agents turn scripts, photos or videos into executable Blender previs scenes; sandboxed replays are scored against hidden scene facts and by a vision-language judge.<br>
  `Blender Python` `Previs` `Agent evaluation` · Apache-2.0 · [Site](https://vibeprevisbench.github.io/) · [Dataset](https://huggingface.co/datasets/Kling-Keye/vibeprevisbench) · [Paper](https://arxiv.org/abs/2611.15789)

- **[WorldBench](https://github.com/KrishBakshi/worldbench)** — Models turn one long floating-island specification into a single Three.js file, scored on a 280-point rubric through quote-checked code judging, frame review and pixel metrics.<br>
  `Three.js` `Rubric scoring` `LLM-as-judge` · MIT · [Site](https://worldbench.krishbakshi.com) · [Prompt](https://github.com/KrishBakshi/worldbench/blob/main/prompts/prompt.md) · [Paper](https://arxiv.org/abs/2610.10622)

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

## 10 — Selected learning resources

References that teach these techniques beyond a single model release.

- **[AI-Assisted Vulkan Development](https://github.com/KhronosGroup/Vulkan-Tutorial/tree/main/en/AI_Assisted_Vulkan)** — Official Vulkan tutorial track on working with language models: setup and model choice, MCP servers for specification and registry data, agent-driven RenderDoc and GFXReconstruct analysis, and a capstone.<br>
  `Vulkan` `MCP` `RenderDoc` · CC-BY-SA-4.0 · [Read online](https://docs.vulkan.org/tutorial/latest/AI_Assisted_Vulkan/introduction.html)

- **[ChatGPT GIF to game-ready pixel art effects](https://github.com/kasperzackgames/chatgpt-pixel-effects)** — Step-by-step pipeline that turns image-model GIF effects into game-ready pixel-art sprite sheets through keying, grid fitting, palette reduction and anchoring, played back in Godot 4.<br>
  `Godot` `Pixel art` `Python` · MIT · [Prompt](https://github.com/kasperzackgames/chatgpt-pixel-effects/blob/HEAD/PROMPT.md) · [Video](https://www.youtube.com/watch?v=Zu3a0PBJk_s)

- **[gpt-6-astra-blender-pelican-bicycle](https://github.com/simonw/gpt-6-astra-blender-pelican-bicycle)** — A coding agent drives a local Blender install to render a pelican on a bicycle; the full session transcript, bpy scripts, renders and an agent-written skill are published.<br>
  `Blender Python` `Transcript` `Agent Skills` · *No license* · Archived · [Transcript](https://github.com/simonw/gpt-6-astra-blender-pelican-bicycle/blob/HEAD/codex-transcript.md) · [Write-up](https://til.simonwillison.net/llms/blender-coding-agents-macos) · Built with GPT-6 Astra in Codex, per the author

## Inclusion criteria

A project is listed when it meets all of these:

1. **Clear relationship to AI-assisted creative engineering:** built with AI agents or models, built for them, or evaluating what they produce.
2. **Canonical source:** the original author's repository or page, not a mirror, re-upload or catalog card.
3. **Something to learn from:** source code, prompts, transcripts, a documented workflow or a transparent method. A video alone is not enough.
4. **Honest attribution:** model claims appear only as the author makes them, and are labeled as such.
5. **Stated licensing:** open-source licenses are shown; code without a license is marked as such.
6. **Respect for rights:** nothing listed depends on redistributing someone else's assets, and fan works follow the rule described under [How to read an entry](#how-to-read-an-entry).
7. **Technical substance over reach:** popularity is never a reason to include or exclude a project.

Candidates that are promising but missing evidence are held for a later review instead of being listed. The full review record, including held and rejected candidates and the reasons, is in [`research/candidates.jsonl`](research/candidates.jsonl).

## Contributing

Suggestions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the requirements, the entry format and how submissions are reviewed.

## Acknowledgments & sources

Discovery started from community indexes that collect and document these builds. Every entry was then checked against its original source and described in our own words; nothing was copied from them.

- [flowith-ai/awesome-gpt-6.3-astra](https://github.com/flowith-ai/awesome-gpt-6.3-astra): a CC0 catalog of GPT-6.3 Astra builds whose structured data files made machine-readable extraction possible.
- [carpentry-liu/awesome-astra-3d](https://github.com/carpentry-liu/awesome-astra-3d) · [theolundqvist/frontier-games](https://github.com/theolundqvist/frontier-games) · [momozi1996/awesome-gpt-6.3-astra-games](https://github.com/momozi1996/awesome-gpt-6.3-astra-games) · [dataelement/awesome-6.3astra](https://github.com/dataelement/awesome-6.3astra) · [gdfsdjj145/awesome-gpt-6.3-astra-games](https://github.com/gdfsdjj145/awesome-gpt-6.3-astra-games) · [JackChen-me/awesome-gpt-6.3-astra-blender](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender) · [BeatAPI/awesome-3d-prompts](https://github.com/BeatAPI/awesome-3d-prompts) · [TripoGrowthLab/awesome-astra-prompts](https://github.com/TripoGrowthLab/awesome-astra-prompts) · [liyupi/awesome-vibe-coding-websites](https://github.com/liyupi/awesome-vibe-coding-websites)
- Independent searches of GitHub, project sites, papers and engineering write-ups for work these indexes do not cover.

Being listed as a source does not mean that every project in it was accepted here.

Thanks to every author who publishes source, prompts and process notes alongside their work: that transparency is what makes an index like this possible. The sources inspected, the verification method and the open issues are documented in [`research/SOURCES.md`](research/SOURCES.md) and [`research/AUDIT.md`](research/AUDIT.md).

## License

The curated index, the original descriptions and the research records in this repository are dedicated to the public domain under [CC0 1.0 Universal](LICENSE).

The dedication covers only original material in this repository. It does not cover:

- the brand assets in [`assets/branding/`](assets/branding/), which remain all rights reserved by the project owner;
- the short quotations from third-party sources kept as evidence in `research/candidates.jsonl`, which belong to their authors;
- the project images shown in this README, which are linked from each project rather than stored here and belong to their authors;
- the linked projects, each governed by its own license. Entries marked *No license* are publicly viewable but not open source; reusing them requires the author's permission.
