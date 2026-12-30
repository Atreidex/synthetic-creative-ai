<p align="center">
  <img src="assets/branding/banner.png" width="100%" alt="Synthetic Creative AI — Where artificial intelligence meets creative engineering." />
</p>

<p align="center">
  <a href="https://syntheticcreative.dev/en/"><img src="assets/readme/badge-website.png" height="32" alt="Explore syntheticcreative.dev" /></a>
  <a href="#contents"><img src="assets/readme/badge-projects.png" height="32" alt="171 projects" /></a>
  <a href="research/AUDIT.md#demos-opened-in-a-browser"><img src="assets/readme/badge-demos.png" height="32" alt="Demos that loaded in a browser: 43 of 45" /></a>
  <a href="https://syntheticcreative.dev/"><img src="assets/readme/badge-spanish.png" height="32" alt="En español: ver la web" /></a>
  <a href="LICENSE"><img src="assets/readme/badge-license.png" height="32" alt="License: CC0 1.0" /></a>
  <a href="CONTRIBUTING.md"><img src="assets/readme/badge-contribute.png" height="32" alt="Missing one? Suggest it" /></a>
</p>

# Synthetic Creative AI

A curated index of projects where AI agents meet creative engineering: renderers, games, simulations, 3D pipelines, code-driven film and the tools behind them.

**[Explore it at syntheticcreative.dev](https://syntheticcreative.dev/en/)**: the same index as an interactive site, in English and Spanish, with filters by type, technology and what opens in the browser.

<p align="center">
  <a href="https://syntheticcreative.dev/en/"><picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/site-cut-still.webp" />
    <img src="assets/readme/site-cut.webp" width="100%" alt="The website: a green slash cuts a 3D knot made of nine materials and opens the first section, Games &amp; worlds." />
  </picture></a>
</p>

<table>
<tr>
<td width="33%" valign="top"><a href="https://syntheticcreative.dev/en/"><img src="assets/readme/site-filter.webp" width="100%" alt="Menu of the website with the number of projects for each technology" /></a><br><b>Ask in one sentence</b><br><sub>Choose a kind of project, a technology and a condition.</sub></td>
<td width="33%" valign="top"><a href="https://syntheticcreative.dev/en/p/humanoit/"><img src="assets/readme/site-project.webp" width="100%" alt="Page of a project on the website, with its description and its links" /></a><br><b>A page for each project</b><br><sub>What it is, its license, its links and what opens in the browser.</sub></td>
<td width="33%" valign="top"><a href="https://syntheticcreative.dev/"><img src="assets/readme/site-phone.webp" width="100%" alt="The website on a phone, before, during and after the cut" /></a><br><b>On a phone, and in Spanish</b><br><sub>The same index in two languages.</sub></td>
</tr>
</table>

Every entry links to its original source and says, in our own words, what was built and how it works. Model attributions are reported as the authors state them, and licenses as they are published. The goal is not the largest collection on GitHub but one where each link teaches something you can study, reproduce or extend.

The index is model-agnostic. Its first research round drew heavily on the community builds around GPT-6.3 Astra; it also covers work made with Claude, Gemini, open-weight models and multi-model setups, and it is meant to outlast any single release.

<sub>171 projects, each checked against its original source between 2026-12-17 and 2026-12-30. The 45 demos we classed as interactive, from their links and descriptions, were opened once in a browser on 2026-12-27 and 2026-12-28, and 43 loaded; the other demo links were not part of that test. [The list is in the audit](research/AUDIT.md#demos-opened-in-a-browser). No author's claim has been reproduced.</sub>

## Contents

<table>
<tr>
<td colspan="3"><a href="#01--featured-projects"><img src="assets/readme/section-featured.webp" width="100%" alt="01 — Featured projects" /></a></td>
</tr>
<tr>
<td width="33%"><a href="#02--games--interactive-worlds"><img src="assets/readme/section-games.webp" width="100%" alt="02 — Games &amp; interactive worlds" /></a></td>
<td width="33%"><a href="#03--rendering-shaders--gpu-engineering"><img src="assets/readme/section-rendering.webp" width="100%" alt="03 — Rendering, shaders &amp; GPU engineering" /></a></td>
<td width="33%"><a href="#04--procedural-generation--simulations"><img src="assets/readme/section-simulation.webp" width="100%" alt="04 — Procedural generation &amp; simulations" /></a></td>
</tr>
<tr>
<td width="33%"><a href="#05--blender-3d-modeling--reconstruction"><img src="assets/readme/section-blender-3d.webp" width="100%" alt="05 — Blender, 3D modeling &amp; reconstruction" /></a></td>
<td width="33%"><a href="#06--code-driven-film-animation--audio"><img src="assets/readme/section-film-audio.webp" width="100%" alt="06 — Code-driven film, animation &amp; audio" /></a></td>
<td width="33%"><a href="#07--creative-applications--experimental-interfaces"><img src="assets/readme/section-apps.webp" width="100%" alt="07 — Creative applications &amp; experimental interfaces" /></a></td>
</tr>
<tr>
<td width="33%"><a href="#08--agent-skills-tools--workflows"><img src="assets/readme/section-agent-tools.webp" width="100%" alt="08 — Agent skills, tools &amp; workflows" /></a></td>
<td width="33%"><a href="#09--benchmarks--reproducible-experiments"><img src="assets/readme/section-benchmarks.webp" width="100%" alt="09 — Benchmarks &amp; reproducible experiments" /></a></td>
<td width="33%"><a href="#10--selected-learning-resources"><img src="assets/readme/section-learning.webp" width="100%" alt="10 — Selected learning resources" /></a></td>
</tr>
</table>

<details>
<summary>The same list as text</summary>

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

</details>

[Editorial philosophy](#editorial-philosophy) · [How to read an entry](#how-to-read-an-entry) · [Inclusion criteria](#inclusion-criteria) · [Contributing](#contributing) · [Acknowledgments & sources](#acknowledgments--sources) · [License](#license)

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
<a href="https://github.com/drcollect/bike-lisbon"><img src="https://raw.githubusercontent.com/drcollect/bike-lisbon/fb90549aa2f5b703eea88e360f9db6485a3380e3/docs/centre.jpg" width="100%" alt="Image from Bike Lisbon" /></a><br>
<b><a href="https://github.com/drcollect/bike-lisbon">Bike Lisbon</a></b><br>
Browser cycling through two districts of Lisbon rebuilt from OpenStreetMap, Overture Maps and a national laser height survey, with custom bike physics, traffic lights, weather and a race against a simulated tram. The four prompts, data pipeline, robot-rider tests and a table of costly mistakes are published, so the method can be repeated for another city.<br>
<sub><code>three.js</code> <code>Geodata pipeline</code> <code>Robot playtests</code> · MIT (code), ODbL-1.0 (map data), CC BY 4.0 (heights) · <a href="https://drcollect.github.io/bike-lisbon/">Play</a> · <a href="https://github.com/drcollect/bike-lisbon/blob/HEAD/RECIPE.md">Prompts and recipe</a> · Built with Claude Opus 5.6 in Claude Code, per the author</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/nuttallp/antikythera"><img src="https://raw.githubusercontent.com/nuttallp/antikythera/71660e50175ddad2dc16cf8c3cefe86d98734a65/docs/img/film_still.jpg" width="100%" alt="Image from The Antikythera mechanism, working" /></a><br>
<b><a href="https://github.com/nuttallp/antikythera">The Antikythera mechanism, working</a></b><br>
A working model of the Antikythera mechanism generated from one specification of 69 gears: browser simulator, code-rendered film and a printable kit with STL, 3MF and STEP parts. Scripts check tooth meshing, eclipse marks, collisions, assembly order and gear strength, and the documentation separates surviving bronze from published reconstructions and its own choices.<br>
<sub><code>Python CAD</code> <code>3D printing</code> <code>Three.js</code> · MIT (code), CC BY 4.0 (media and CAD) · <a href="https://nuttallp.github.io/antikythera/simulator.html">Simulator</a> · <a href="https://github.com/nuttallp/antikythera/blob/main/docs/verification.md">Checks</a> · <a href="https://github.com/nuttallp/antikythera/blob/main/docs/assembly.md">Assembly guide</a> · Built with Claude Opus 5.6, per the author</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/ezjones/cab-9-chase"><img src="https://raw.githubusercontent.com/ezjones/cab-9-chase/212e82f7d5e977be9d5f8e63448a9afc8f091fcf/docs/hero.jpg" width="100%" alt="Image from Cab 9 Chase" /></a><br>
<b><a href="https://github.com/ezjones/cab-9-chase">Cab 9 Chase</a></b><br>
A 37.5-second film rendered by its own C++ and Vulkan path tracer: hardware ray queries, resampled light selection over tens of thousands of lamps, procedural materials and motion blur from rebuilding the scene 64 times per frame. The README keeps the prompts, the drafts they produced and a driver crash that moved denoising to the CPU.<br>
<sub><code>C++</code> <code>Vulkan</code> <code>Path tracing</code> · MIT · <a href="https://github.com/ezjones/cab-9-chase/releases/latest">Film</a> · <a href="https://github.com/ezjones/cab-9-chase#how-it-was-made">Prompts and iterations</a> · Built with Claude Opus 5.6 in Claude Code, per the author</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/emollick/yeoldetransformer"><img src="https://raw.githubusercontent.com/emollick/yeoldetransformer/bc850126cacac1793f3e0bc29d1ae1630a61c195/site/og.jpg" width="100%" alt="Image from Ye Olde Transformer: The Answering Machine" /></a><br>
<b><a href="https://github.com/emollick/yeoldetransformer">Ye Olde Transformer: The Answering Machine</a></b><br>
A 24-word, one-layer language model turned into a virtual brass machine: one kinematic description drives a Blender film and a three.js page, so an answer can be followed through cams, cords and tablets. An audit recomputes answers from the drawn geometry, training can be repeated, and the README lists which motions are staged and which forces are ignored.<br>
<sub><code>Blender Python</code> <code>three.js</code> <code>Kinematics</code> · MIT · <a href="https://the-answering-machine.netlify.app">Interactive page</a> · <a href="https://github.com/emollick/yeoldetransformer/blob/HEAD/am/SPEC.md">Specification</a> · <a href="https://github.com/emollick/yeoldetransformer/tree/HEAD/am/rev">Audit</a> · <a href="https://www.oneusefulthing.org/p/machines-i-built-in-my-sleep">Write-up</a> · Built with Claude Opus 5.6, per the author</sub>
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

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 02 — Games & interactive worlds

Playable games and explorable worlds with published source and a documented process.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/jason-c-dev/backroad-rally"><img src="https://raw.githubusercontent.com/jason-c-dev/backroad-rally/e5542f96b9a9a2912fdaa160396054e81f022f23/docs/images/slide-sunset.jpg" width="100%" alt="Image from Backroad Rally" /></a><br><sub><b>Backroad Rally</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/derek-wangpch/OpenCityMaker"><img src="https://raw.githubusercontent.com/derek-wangpch/OpenCityMaker/dc78e7fe87809470bfe13f95cee6c90b195cd2dd/docs/images/citymaker-game.png" width="100%" alt="Image from CityMaker" /></a><br><sub><b>CityMaker</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/nearbycoder/every-color-overboard"><img src="https://raw.githubusercontent.com/nearbycoder/every-color-overboard/7fdf4bff35e48b3b2d2637ac9c8538acb6f3a6af/docs/media/cover.jpg" width="100%" alt="Image from Every Color Overboard" /></a><br><sub><b>Every Color Overboard</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/PunkImagine/floppy-horror"><img src="https://raw.githubusercontent.com/PunkImagine/floppy-horror/c991bd624ac058c95e48ea9488233f8e4aeef475/Docs/Title.png" width="100%" alt="Image from Floppy Horror" /></a><br><sub><b>Floppy Horror</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/wisepilot071/hit-me-beehive"><img src="https://raw.githubusercontent.com/wisepilot071/hit-me-beehive/2959ae60127a792b72e1ef2bf02db8438e164250/docs/screenshots/2-night-market.jpg" width="100%" alt="Image from Hit Me" /></a><br><sub><b>Hit Me</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/snowmaker/howthebayworks"><img src="https://raw.githubusercontent.com/snowmaker/howthebayworks/bcfd4d2dd983245e646cabe9a1a571d5464627e0/img/og.jpg" width="100%" alt="Image from How the Bay Works" /></a><br><sub><b>How the Bay Works</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/breineng/how-to-suck"><img src="https://img.itch.zone/aW1nLzI5ODk0MzA3LnBuZw==/original/R8ScKX.png" width="100%" alt="Image from How To Suck" /></a><br><sub><b>How To Suck</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/hasan-furkan/imago-vr"><img src="https://raw.githubusercontent.com/hasan-furkan/imago-vr/27454d3ca696e35558f4eb3ca988033cf0269d00/public/share.jpg" width="100%" alt="Image from Imago" /></a><br><sub><b>Imago</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/SamG-Coder/instar"><img src="https://raw.githubusercontent.com/SamG-Coder/instar/eaa9dcf593e51f6fa270d8c91a324e693e7eac48/docs/colony.jpg" width="100%" alt="Image from INSTAR: Kingdoms of the Leaf Litter" /></a><br><sub><b>INSTAR: Kingdoms of the Leaf Litter</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/dannomayernotabot/jetpack-city"><img src="https://raw.githubusercontent.com/dannomayernotabot/jetpack-city/39b530feae30f50ae7a3a4e189de75f008bcbf4e/docs/kerry-park.jpg" width="100%" alt="Image from Jetpack City" /></a><br><sub><b>Jetpack City</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/LeeHongji/last-light-arcade"><img src="https://raw.githubusercontent.com/LeeHongji/last-light-arcade/2ad9ac50341ee8f0bf1e1ab7b77e2bf4d0cda32d/docs/media/knee-down-mesa.png" width="100%" alt="Image from Last Light Arcade" /></a><br><sub><b>Last Light Arcade</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/ruariobrien/limerick-visit-by-a-grey"><img src="https://raw.githubusercontent.com/ruariobrien/limerick-visit-by-a-grey/d5a39c985ae59067dab8473e9ba8d6c27e10b506/docs/screenshots/pub.jpg" width="100%" alt="Image from Limerick: a visit by a Grey" /></a><br><sub><b>Limerick: a visit by a Grey</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/ammosu/off-at-ten"><img src="https://raw.githubusercontent.com/ammosu/off-at-ten/c1377b5e2795cee29933fd9d6f679017d3470853/out/studies/final/preview.jpg" width="100%" alt="Image from Off at Ten" /></a><br><sub><b>Off at Ten</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/jreinach-alt/sf-gt"><img src="https://raw.githubusercontent.com/jreinach-alt/sf-gt/2bced66d01054d418f6c98500994655d8dbefd89/docs/readme/greywall_dam.png" width="100%" alt="Image from SuperForge GT" /></a><br><sub><b>SuperForge GT</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/petruhonk/supra"><img src="https://raw.githubusercontent.com/petruhonk/supra/29e8109bead81445ceb4b993c36478ba6dd80016/docs/screenshots.jpg" width="100%" alt="Image from SUPRA" /></a><br><sub><b>SUPRA</b></sub></td>
</tr>
</table>

- **[Backroad Rally](https://github.com/jason-c-dev/backroad-rally)** — Top-down diorama rally game that an agent first built in Unreal Engine 5, then ported to Three.js and Rapier, with weather-dependent grip, ghost runs and handling regression tests.<br>
  `Three.js` `Rapier` `Unreal Engine` · MIT · [Play](https://jason-c-dev.github.io/backroad-rally/) · [Making-of](https://github.com/jason-c-dev/backroad-rally/blob/HEAD/docs/making-of/README.md) · Built with Claude Opus 5.5 in Claude Code, per the author

- **[CityMaker](https://github.com/derek-wangpch/OpenCityMaker)** — 2048-style puzzle whose 132 tiles are procedurally modeled Three.js buildings from twelve cities, with a reusable agent skill for reference-driven modeling and geometry contract tests.<br>
  `Three.js` `TypeScript` `Agent Skills` · MIT · [Play](https://citymaker.0to1app.com) · [Modeling skill](https://github.com/derek-wangpch/OpenCityMaker/blob/HEAD/.agents/skills/building-reference-modeling/SKILL.md) · [Creation record](https://github.com/derek-wangpch/OpenCityMaker/blob/HEAD/docs/CREATION.md) · Building geometry by GPT-6 Astra, per the author

- **[Driftwing](https://github.com/KyleBuildsAI/driftwing)** — Endless procedural flight game on Three.js WebGPU with worker-streamed LOD terrain, seeded landmarks and weather, per-aircraft flight models, procedural audio and a voice-driven copilot.<br>
  `Three.js` `WebGPU` `Procedural terrain` · *No license* · [Play](https://kylebuildsai.github.io/driftwing/) · [Original prompt](https://github.com/KyleBuildsAI/driftwing#about-this-project) · [Specs](https://github.com/KyleBuildsAI/driftwing/tree/HEAD/docs/specs) · Built with Claude Opus 5.5 in Claude Code, per the author

- **[Echo Beam](https://github.com/vnmoorthy/echo-beam)** — Cave-racing game in plain JavaScript whose deterministic simulation lets a GitHub Action verify leaderboard entries by replaying the submitted steering inputs, while a bot test keeps difficulty inside a stated range.<br>
  `WebGL2` `Deterministic simulation` `Replay verification` · MIT · [Play](https://vnmoorthy.github.io/echo-beam/) · [Build brief](https://github.com/vnmoorthy/echo-beam/blob/main/SPEC.md) · [Lighting review](https://github.com/vnmoorthy/echo-beam/blob/main/REVIEW-6.md) · Built with GLM 5.3, Kimi K3.1 Pro and Claude Opus 5.6, per the author

- **[Every Color Overboard](https://github.com/nearbycoder/every-color-overboard)** — Incremental game about a paper-marbling shop: each print is a list of drops, combs and swirls evaluated backwards at any point, so the rules in WebAssembly and the shader on screen agree at every size.<br>
  `Mathematical marbling` `WebAssembly` `Incremental game` · MIT (code), CC BY 4.0 (media) · [Play](https://nearbycoder.github.io/every-color-overboard/play/) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[Floppy Horror](https://github.com/PunkImagine/floppy-horror)** — First-person horror game in 32-bit x86 assembly, drawn by the processor alone and sized to fill a 1.44 MB floppy disk, with the agents' work orders, status reports and byte ledger published in German.<br>
  `x86 assembly` `Software rendering` `Size coding` · MIT · [Project page](https://punkimagine.com/v/floppy) · [Work orders](https://github.com/PunkImagine/floppy-horror/tree/main/Auftrag) · [Status reports](https://github.com/PunkImagine/floppy-horror/tree/main/Status) · Game built with GPT-6.3 Astra in Codex, Linux layer with DeepSeek V4.1 Flash, checked by Claude Opus 5.6, per the author

- **[Hit Me](https://github.com/wisepilot071/hit-me-beehive)** — Browser game about Taiwan's Yanshui fireworks festival in which rockets must be met, not dodged; three bots play whole nights as tests, and a browser check limits flashes to three per second for photosensitive players.<br>
  `Three.js` `Photosensitivity` `Bot playtests` · MIT · [Play](https://wisepilot071.github.io/hit-me-beehive/) · [Tests](https://github.com/wisepilot071/hit-me-beehive/blob/HEAD/docs/TESTING.md) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[How the Bay Works](https://github.com/snowmaker/howthebayworks)** — Six short browser games about real Bay Area jobs, such as piloting a container ship or moving a bridge's median barrier; the repository of each game keeps the instructions its creator gave the agent, in order.<br>
  `Job simulators` `Three.js` `Prompt history` · MIT · [Play](https://howthebayworks.com) · [Prompts](https://github.com/snowmaker/bay-pilot/blob/HEAD/prompts/history/README.md) · Built with GPT-6.3 Astra in Codex, per the author

- **[How To Suck](https://github.com/breineng/how-to-suck)** — First-person co-op Unity game for up to four players with host-authoritative networked simulation, suction physics, loot fired as projectiles, online lobbies and Blender-made assets.<br>
  `Unity` `C#` `Netcode` · MIT · [Play](https://breineng.itch.io/how-to-suck) · [Implementation plan](https://github.com/breineng/how-to-suck/blob/HEAD/docs/implementation-plan/README.md) · [Video](https://www.youtube.com/watch?v=tvfLzNi_Xsw) · Built with GPT-6 Astra in Codex, per the author

- **[Imago](https://github.com/hasan-furkan/imago-vr)** — Three-minute WebXR story for bare hands in a night-time palm house: a giant moth generated in Python answers lamp and touch, and the held lamp relights a prerendered building using stored depth.<br>
  `WebXR` `React Three Fiber` `Procedural character` · MIT (code), CC BY-NC 4.0 (assets) · [Demo](https://imago.ihfk.me) · [Fur study](https://github.com/hasan-furkan/imago-vr/blob/main/docs/FUR.md) · Built with Claude Opus 5.6, per the author

- **[INSTAR: Kingdoms of the Leaf Litter](https://github.com/SamG-Coder/instar)** — Browser real-time strategy game among insects: a fixed-point deterministic Rust simulation compiled to WebAssembly, WebGPU rendering, WebRTC lockstep that survives losing the host, and scripts that generate every model, texture and sound.<br>
  `Rust` `WebGPU` `Lockstep netcode` · MIT · [Play](https://samg-coder.github.io/instar/) · [Design rules](https://github.com/SamG-Coder/instar/blob/main/docs/DESIGN.md) · [Asset pipeline](https://github.com/SamG-Coder/instar/blob/main/docs/ASSETS.md) · Built with Claude Opus 5.6, per the repository history

- **[Jetpack City](https://github.com/dannomayernotabot/jetpack-city)** — Cycling and jetpack flight through cities streamed from open map data; a contribution guide lets a coding agent add a city's landmarks and keep checking them against photographs until two review rounds in a row pass.<br>
  `Open map data` `Three.js` `Agent contributions` · MIT · [Play](https://jetpackcity.com) · [City guide](https://github.com/dannomayernotabot/jetpack-city/blob/HEAD/cities/README.md) · Recent commits co-authored by Claude Opus 5.6, per the repository history

- **[Last Light Arcade](https://github.com/LeeHongji/last-light-arcade)** — Four single-file pixel-art games on raw WebGL2 with ray-marched or code-built worlds, Bayer-dithered palettes and synthesized audio, plus deterministic headless capture for the trailer.<br>
  `WebGL2` `GLSL` `Pixel art` · MIT · [Play](https://last-light-arcade.2020124002.workers.dev) · [Prompts](https://github.com/LeeHongji/last-light-arcade/tree/HEAD/prompts) · Built with Claude Fable 5.2 and Opus 5.5 in Claude Code, per the author

- **[Limerick: a visit by a Grey](https://github.com/ruariobrien/limerick-visit-by-a-grey)** — Browser walk through Limerick by a visiting alien, on OpenStreetMap streets and public terrain data; a local Mistral model wrote most of the code over 33 tasks that a stronger model planned, tested and, when needed, returned.<br>
  `Three.js` `OpenStreetMap` `Local model` · MIT · Code by a local Mistral model led by Claude Opus 5.6, later chapter by Claude Fable 5.2, per the author

- **[Normal Service](https://github.com/skibitsky/normal-service)** — Half-hour narrative 3D game about a wartime radio sound artist, with code-built sets, a generated Web Audio score, three endings and automated playthroughs of every route.<br>
  `Three.js` `Web Audio` `Playwright` · *No license* · [Play](https://skibitsky.github.io/normal-service/) · [Development notes](https://github.com/skibitsky/normal-service/blob/HEAD/DEVELOPMENT.md) · Built with GPT-6.3 Astra, per the author

- **[Off at Ten](https://github.com/ammosu/off-at-ten)** — Walkable three.js rebuild of a lift ride taken from 50 seconds of phone footage, with the original camera move as a replay; the brief, the reference notes and the journal of a six-hour unattended session are published.<br>
  `Three.js` `Video to 3D` `Work journal` · MIT · [Demo](https://ammosu.github.io/off-at-ten/) · [Brief](https://github.com/ammosu/off-at-ten/blob/HEAD/process/PROMPT.md) · [Development log](https://github.com/ammosu/off-at-ten/blob/HEAD/JOURNAL.md) · First session by GPT-6.3 Astra in Codex CLI, per the author; later commits co-authored by Claude Fable 5.2 and Claude Opus 5.5, per the repository history

- **[SuperForge GT](https://github.com/jreinach-alt/sf-gt)** — Career racing game for the Super Nintendo in 65816 assembly with per-scanline Mode 7 roads; the ROM builds byte for byte, emulator tests read its rendered output, and planted defects check the tests themselves.<br>
  `65816 assembly` `Mode 7` `Emulator tests` · Zlib (code), CC0-1.0 (docs) · [ROM releases](https://github.com/jreinach-alt/sf-gt/releases) · [Design record](https://github.com/jreinach-alt/sf-gt/blob/HEAD/docs/fgt/design.md) · [Kit and prompts](https://github.com/jreinach-alt/sf-gt/blob/HEAD/KIT.md) · Built with Claude Fable 5.2, per the author; later commits co-authored by Claude Opus 5.5 and 5.6, per the repository history

- **[SUPRA](https://github.com/petruhonk/supra)** — First-person shooter in three.js where a meat grinder feeds hungry painted animals instead of hurting them; the single prompt, the design document and the generation jobs for images, meshes and film are published.<br>
  `three.js` `Local asset generation` `Bot playtests` · MIT (code), generated assets under model terms · [Play](https://supra.games.petruhonk.com) · [Prompt](https://github.com/petruhonk/supra#readme) · [Design document](https://github.com/petruhonk/supra/blob/HEAD/DESIGN.md) · [Asset jobs](https://github.com/petruhonk/supra/tree/HEAD/art/jobs) · Built with Claude Opus 5.6, per the author

- **[The County](https://github.com/TheMizeGuy/fable-5.2-potatobench)** — Potato-farming strategy game built end to end by one agent from a one-line brief: deterministic simulation, Three.js terrain, synthesized audio, balance-testing bots and browser tests.<br>
  `TypeScript` `Three.js` `Deterministic simulation` · MIT · [Play](https://themizeguy.github.io/fable-5.2-potatobench/) · [Design](https://github.com/TheMizeGuy/fable-5.2-potatobench/blob/main/docs/DESIGN.md) · Built with Claude Fable 5.2 in Claude Code, per the author

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 03 — Rendering, shaders & GPU engineering

Renderers, engines and shader collections written with or for coding agents.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/bps2414/ana-4d"><img src="https://raw.githubusercontent.com/bps2414/ana-4d/0512183ed7cd3b47d0b156954ecf0056b3d1db65/docs/img/parede-dobrada.jpg" width="100%" alt="Image from ANA" /></a><br><sub><b>ANA</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Grownz/blackwood"><img src="https://raw.githubusercontent.com/Grownz/blackwood/d4a46a500e1d6c70ca4701ab7b334ed15039ddde/docs/lattice.jpg" width="100%" alt="Image from BLACKWOOD" /></a><br><sub><b>BLACKWOOD</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/guanting112/buncho-garden-screensaver"><img src="https://raw.githubusercontent.com/guanting112/buncho-garden-screensaver/ffdff92b4d672bc421f2e313978eec6bf732eb2b/docs/moss.jpg" width="100%" alt="Image from Buncho Garden" /></a><br><sub><b>Buncho Garden</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/ForgeAX/forgeax-engine"><img src="https://forgeax.github.io/assets/games/covers/tiangong-warframe.jpg" width="100%" alt="Image from ForgeAX Engine" /></a><br><sub><b>ForgeAX Engine</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/gokayfem/glsl-studies"><img src="https://github.com/gokayfem/glsl-studies/releases/download/readme-previews-v1/mechanical-02.webp" width="100%" alt="Image from GLSL Studies" /></a><br><sub><b>GLSL Studies</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/jakildev/IrredenEngine"><img src="https://raw.githubusercontent.com/jakildev/IrredenEngine/c0457ccf5739ce1eca6732bed5424e8699e01bb1/docs/images/irriden_engine_baner.png" width="100%" alt="Image from Irreden Engine" /></a><br><sub><b>Irreden Engine</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/locke-explorations/lamplit"><img src="https://raw.githubusercontent.com/locke-explorations/lamplit/49c17e95dc2d24d6bf9cdf1432dc7707018f06b1/media/lakeside-walk-still.webp" width="100%" alt="Image from Lamplit" /></a><br><sub><b>Lamplit</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/floooh/llm-knight-test"><img src="https://raw.githubusercontent.com/floooh/llm-knight-test/6b15b499c2757bdcde9ef1f51f232c38a8c04afa/screenshots/screenshot.png" width="100%" alt="Image from llm-knight-test" /></a><br><sub><b>llm-knight-test</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/nishida-s-08/long-exposure"><img src="https://nishida-s-08.github.io/long-exposure/ogp.jpg" width="100%" alt="Image from long-exposure" /></a><br><sub><b>long-exposure</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/EddizEge/nobody"><img src="https://raw.githubusercontent.com/EddizEge/nobody/285b40c7970913da2d9d978711de83ea645ffe45/docs/ages.jpg" width="100%" alt="Image from Nobody" /></a><br><sub><b>Nobody</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/goodside/pelican-20k"><img src="https://raw.githubusercontent.com/goodside/pelican-20k/efb19dc46529e625e827fd2cb8d22bd54096bb49/docs/preview.jpg" width="100%" alt="Image from Pelican on a bicycle, in 20KB" /></a><br><sub><b>Pelican on a bicycle, in 20KB</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/ukslim/the-rain-knows"><img src="https://raw.githubusercontent.com/ukslim/the-rain-knows/7ce8ad46c98b74d16d5142116c65197948b8feea/public/share.jpg" width="100%" alt="Image from The Rain Knows" /></a><br><sub><b>The Rain Knows</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/meshy-dev/ThreeRT"><img src="https://raw.githubusercontent.com/meshy-dev/ThreeRT/055fd112000c23a1e5ea59f52f7a0dcab470ff7f/site/media/bistro/hero-three.webp" width="100%" alt="Image from ThreeRT" /></a><br><sub><b>ThreeRT</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/sergioffpc/umbra"><img src="https://raw.githubusercontent.com/sergioffpc/umbra/c7d1dcb4ffec02b42f5438d89711180e9767ae2e/docs/images/showcase.png" width="100%" alt="Image from Umbra" /></a><br><sub><b>Umbra</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/voyager-so/vork"><img src="https://repository-images.githubusercontent.com/1447586025/c7dc900b-e055-48b4-868b-d204b7fe09a3" width="100%" alt="Image from vork" /></a><br><sub><b>vork</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Noniv/web-ocean"><img src="https://raw.githubusercontent.com/Noniv/web-ocean/a07c7fd522ef0a897601c114f927a49d93d95520/docs/front.jpg" width="100%" alt="Image from Web Ocean" /></a><br><sub><b>Web Ocean</b></sub></td>
</tr>
</table>

- **[ANA](https://github.com/bps2414/ana-4d)** — Puzzle in a four-dimensional grid, drawn by a WebGL 2 ray tracer that walks rays through 4D cells as the player rotates the visible slice; a breadth-first solver checks every generated level.<br>
  `WebGL2` `Ray tracing` `4D geometry` · MIT · [Play](https://bps2414.github.io/ana-4d/) · [Prompt and making-of](https://github.com/bps2414/ana-4d/blob/main/docs/COMO-NASCEU.md) · [Engine notes](https://github.com/bps2414/ana-4d/blob/main/docs/MOTOR.md) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[BLACKWOOD](https://github.com/Grownz/blackwood)** — Clarinet rhythm game packed as a 56,832-byte Windows program: ray-marched worlds, a path-traced instrument and six songs written in a compact score format, with all graphics and sound generated by code.<br>
  `64K intro` `Ray marching` `Synthesis` · MIT · [Spec](https://github.com/Grownz/blackwood/blob/HEAD/SPEC.md) · Built with Claude Opus 5.6 and Claude Sonnet 5.6 in Claude Code, per the author

- **[Buncho Garden](https://github.com/guanting112/buncho-garden-screensaver)** — Four Java sparrows wander through Japanese gardens on an idle Mac: a Metal path tracer bakes each setting, feathers are culled and drawn individually in real time, and a wave-equation solver moves the water.<br>
  `Swift` `Metal` `Path tracing` · MIT · [Builds](https://github.com/guanting112/buncho-garden-screensaver/releases/latest) · [How it works](https://github.com/guanting112/buncho-garden-screensaver#how-it-works) · Code written with Claude Opus 5.6, per the author

- **[ForgeAX Engine](https://github.com/ForgeAX/forgeax-engine)** — TypeScript engine for 3D games written by agents: WebGPU rendering, ECS, Rapier physics and assets generated in code, run through a JSON command line with live inspection, replayable frame captures and project skills.<br>
  `WebGPU` `TypeScript` `ECS` · Apache-2.0 (code), sample assets under mixed terms · [Games](https://forgeax.github.io/showcase/) · [Skills](https://github.com/ForgeAX/forgeax-engine/tree/HEAD/skills) · [Principles](https://github.com/ForgeAX/forgeax-engine/blob/HEAD/PRINCIPLES.md)

- **[Glaze](https://github.com/opencodepers/glaze)** — Node-based PBR material studio with CLI and MCP tools that build tileable materials, validate graphs, render maps and lit mesh previews and export texture sets with engine presets.<br>
  `PBR materials` `Rust` `MCP` · MIT · [Docs](https://github.com/opencodepers/glaze/blob/HEAD/docs/MCP.md)

- **[GLSL Studies](https://github.com/gokayfem/glsl-studies)** — 653 procedural GLSL ES 3.00 studies in 44 collections (materials, fur, terrain, fluids, optics), plus the 347 Shader Skills showcases, with recorded methods and sources and glslang and WebGL validation.<br>
  `GLSL` `WebGL2` `Raymarching` · MIT · [Agent workflow](https://github.com/gokayfem/glsl-studies/blob/HEAD/AGENTS.md) · Agent workflow documented; model not named

- **[Irreden Engine](https://github.com/jakildev/IrredenEngine)** — Isometric voxel engine in C++23 with OpenGL and Metal backends and ECS prefabs, now developed by a fleet of coding agents with render-verification and backend-parity skills.<br>
  `C++23` `OpenGL` `Metal` · MIT · [Agent fleet](https://github.com/jakildev/IrredenEngine/blob/master/docs/fleet/README.md) · Claude Code agent fleet, per the repository docs

- **[Lamplit](https://github.com/locke-explorations/lamplit)** — Colored light for Game Boy Color scenes in two forms: a browser tool that bakes switchable lamps into ordinary cartridges, and an FPGA core for one handheld that computes glow and shadows live.<br>
  `Game Boy Color` `FPGA` `Baked lighting` · GPL-3.0 (chip, scenes), MIT (maker, kit) · [Play](https://locke-explorations.github.io/lamplit/play.html) · [Scene maker](https://locke-explorations.github.io/lamplit/maker.html) · [Test record](https://github.com/locke-explorations/lamplit/blob/main/TESTED.md) · Built with Claude Opus 5.6, per the author

- **[llm-knight-test](https://github.com/floooh/llm-knight-test)** — Knights, samurai and zombies built in C on the Sokol headers without asset files: meshes, gaits and equipment are generated, and capes are solved in fragment shaders or, with WebGPU, compute shaders.<br>
  `C` `Procedural animation` `Cloth simulation` · Unlicense · [Demo](https://floooh.github.io/llm-knight-test/) · [Editor](https://floooh.github.io/llm-knight-test/knight-ui.html) · [Decisions](https://github.com/floooh/llm-knight-test/blob/HEAD/docs/decisions.md) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[long-exposure](https://github.com/nishida-s-08/long-exposure)** — Module of about 100 lines that gives a three.js scene a photographic look by averaging many ordinary draws while the sun, one sky light, the lens point and the pixel grid shift slightly between them.<br>
  `Three.js` `Accumulation` `Soft shadows` · MIT · [Demo](https://nishida-s-08.github.io/long-exposure/) · Commits co-authored by Claude Opus 5.6, per the repository history

- **[Nobody](https://github.com/EddizEge/nobody)** — Portrait of an invented man drawn in WebGPU from tables measured on generated photographs: spectral skin color, a cheek of 51,855 soft-tissue elements that can be pulled, individual hairs and a continuous age slider.<br>
  `WebGPU` `Skin rendering` `Soft tissue` · MIT · [Demo](https://lab.edizegemercan.com/play/nobody/) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[Pelican on a bicycle, in 20KB](https://github.com/goodside/pelican-20k)** — Eighty-two-second Linux demo whose 20,477-byte executable holds every scene and the soundtrack: signed-distance shapes, a score-driven synthesizer and a custom context-mixing packer, with a byte budget per part.<br>
  `Demoscene` `GLSL` `Size coding` · MIT · [Video](https://github.com/goodside/pelican-20k/releases/latest) · [Direction](https://github.com/goodside/pelican-20k#how-it-was-made) · [Build notes](https://github.com/goodside/pelican-20k/blob/main/docs/NOTES.md) · Built with Claude Opus 5.6, per the author

- **[The Rain Knows](https://github.com/ukslim/the-rain-knows)** — Inverse caustics in WebGPU: gradient descent times and places some 4,500 drops so their ripples briefly focus sunlight into a picture, and touching the pool makes the solver re-aim the remaining rain.<br>
  `WebGPU` `Caustics` `Inverse design` · Unlicense · [Demo](https://john.hartnup.uk/the-rain-knows/) · [Brief](https://github.com/ukslim/the-rain-knows/blob/main/brief.md) · [Decisions](https://github.com/ukslim/the-rain-knows/blob/main/DECISIONS.md) · Built with Claude Opus 5.6, per the author

- **[ThreeRT](https://github.com/meshy-dev/ThreeRT)** — Native runtime for three.js on wgpu: a drop-in path-traced renderer for ray-tracing GPUs, hybrid ray tracing for the WebGPU renderer, and small desktop and mobile app packaging.<br>
  `three.js` `Rust` `Path tracing` · MIT · [Site](https://threert.dev) · [Agent skills](https://github.com/meshy-dev/ThreeRT/tree/main/.claude/skills) · Recent commits co-authored by coding agents, per the repository history

- **[Umbra](https://github.com/sergioffpc/umbra)** — Command-line physically based path tracer for USD stages that renders color, albedo, normal, depth and denoised outputs to OpenEXR across NUMA nodes, with a render-farm mode.<br>
  `C++` `OpenUSD` `Path tracing` · Apache-2.0 · [About the project](https://github.com/sergioffpc/umbra#about-this-project) · Written with Claude, per the author

- **[vork](https://github.com/voyager-so/vork)** — Rust engine on Vulkan and Metal in which agents write scene files and review renders: path and spectral tracing, motion graphics, physics and fluids, with SDKs and an agent skill.<br>
  `Rust` `Vulkan` `Metal` · MIT OR Apache-2.0 · [Site](https://vork.world/) · [Skill](https://github.com/voyager-so/vork/blob/HEAD/skills/vork/SKILL.md)

- **[Web Ocean](https://github.com/Noniv/web-ocean)** — Engine-free real-time WebGPU ocean in one 61 KB HTML file: FFT waves, foam and whitecaps, sun glitter, a physically based sunset sky with clouds, bloom and tone mapping.<br>
  `WebGPU` `WGSL` `FFT` · MIT · [Demo](https://ocean-noniv.vercel.app/) · [How it was made](https://github.com/Noniv/web-ocean#how-it-was-made) · Built with Claude Code (Opus 5.5), per the author

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 04 — Procedural generation & simulations

Worlds, terrain, vegetation and physical systems generated from rules and mathematics.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Entract/babbage-difference-engine"><img src="https://raw.githubusercontent.com/Entract/babbage-difference-engine/cbd0b947cd23d9a9abba82d923283c7c58045338/site/img/card.jpg" width="100%" alt="Image from Babbage's Difference Engine No. 2" /></a><br><sub><b>Babbage's Difference Engine No. 2</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/metavert-io/daedala"><img src="https://raw.githubusercontent.com/metavert-io/daedala/dd02798ba36943113d4c6e547db66596726360ef/examples/destruction/thumbnail.jpg" width="100%" alt="Image from Daedala" /></a><br><sub><b>Daedala</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Chaotic-Pendulum/Gensokyo-3D"><img src="https://raw.githubusercontent.com/Chaotic-Pendulum/Gensokyo-3D/0f4b4c13c4bd850d8136ff0e98b4234c78c7b6a1/Gallery/scenes/01.jpg" width="100%" alt="Image from Gensokyo 3D" /></a><br><sub><b>Gensokyo 3D</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/DaMacDev/ExpoRush"><img src="https://raw.githubusercontent.com/DaMacDev/ExpoRush/3c4b261f86e797e2cbb44f9825f6b389af208e0b/docs/readme-hero.jpg" width="100%" alt="Image from LAAS (ExpoRush)" /></a><br><sub><b>LAAS (ExpoRush)</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/timkosters/murmuration-simulator"><img src="https://raw.githubusercontent.com/timkosters/murmuration-simulator/7f0d756a5509063cce2b25d69e0bb9e997fd0ba7/docs/whole-flock.jpg" width="100%" alt="Image from Murmuration Simulator" /></a><br><sub><b>Murmuration Simulator</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/alxpalacios/one-strand"><img src="https://raw.githubusercontent.com/alxpalacios/one-strand/1941a72d7c331263cb35db8ce183920f0828f12f/media/stages.jpg" width="100%" alt="Image from One strand" /></a><br><sub><b>One strand</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/freakme83/robarista"><img src="https://raw.githubusercontent.com/freakme83/robarista/05736974a43cc6f72615e165f4b886377433de69/docs/media/preview.gif" width="100%" alt="Image from Robarista" /></a><br><sub><b>Robarista</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/rreusser/rreusser.github.io"><img src="https://repository-images.githubusercontent.com/1031082257/3f396e51-f7f5-4d3e-89d1-0352f2f1403e" width="100%" alt="Image from rreusser.github.io notebooks" /></a><br><sub><b>rreusser.github.io notebooks</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/greggman/sedon"><img src="https://repository-images.githubusercontent.com/1244176516/3e0f821e-1fae-4a86-9edd-3a2eca3e3adf" width="100%" alt="Image from Sedon" /></a><br><sub><b>Sedon</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/matthewthedude/snowbench"><img src="https://raw.githubusercontent.com/matthewthedude/snowbench/8014ee7702bfe8ea627a3bc6016403b46060a791/docs/pictures/midnight.jpg" width="100%" alt="Image from SnowBench" /></a><br><sub><b>SnowBench</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/SamG-Coder/ProcThreeTree"><img src="https://raw.githubusercontent.com/SamG-Coder/ProcThreeTree/2bb8c3a6348533b3d3d4b739ebeff6338530f264/docs/images/scene-designer.webp" width="100%" alt="Image from TreeGen Studio" /></a><br><sub><b>TreeGen Studio</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/raguilar011095/planet_heightmap_generation"><img src="https://orogen.studio/preview.png" width="100%" alt="Image from World Orogen" /></a><br><sub><b>World Orogen</b></sub></td>
</tr>
</table>

- **[Babbage's Difference Engine No. 2](https://github.com/Entract/babbage-difference-engine)** — Simulated 1840s calculating machine with parts measured from scans of its inventor's drawings: wheels and levers push each other by contact, sums are read from where they stop, and sabotaged versions must fail.<br>
  `Contact simulation` `Three.js` `Historical reconstruction` · MIT (code), CC BY-NC-SA 4.0 (models, notes) · [Demo](https://guyentract.com/babbage/) · [How it was checked](https://guyentract.com/babbage/making.html) · [Readings](https://github.com/Entract/babbage-difference-engine/tree/main/readings) · Built with Claude Opus 5.6, with a second reading by Astra 6.3 in Codex, per the author

- **[Daedala](https://github.com/metavert-io/daedala)** — Physics and geometry toolkit in which scenes are TypeScript graphs: agents cook, inspect, render and test them from the command line or MCP, with solvers for water, smoke, sand and cloth, typed errors and conservation checks.<br>
  `WebGPU` `Physics solvers` `MCP` · MIT · [Site](https://metavert.io/daedala) · [Demo](https://demos.metavert.io/gather/index.html) · [Demo source](https://github.com/metavert-io/gather) · Most recent commits co-authored by Claude Opus 5.5 and 5.6, per the repository history

- **[Gensokyo 3D](https://github.com/Chaotic-Pendulum/Gensokyo-3D)** — Procedurally modeled Touhou fan world: Blender Python modeling scripts, a custom C++/Direct3D 11 walkthrough engine across 33 regions, and frame-reproducible shot scripts for a Cycles short.<br>
  `C++` `Direct3D 11` `Blender Python` · MIT · [Film and builds](https://github.com/Chaotic-Pendulum/Gensokyo-3D/releases/tag/film-4k-v1.0) · Unofficial fan work. Built with GPT-6.3 Astra, per the author

- **[LAAS (ExpoRush)](https://github.com/DaMacDev/ExpoRush)** — Seed-reproducible 4 × 4 km browser world: eroded heightfields, carved rivers, grammar-grown trees, GPU scattering, a physically based atmosphere, volumetric clouds and CDLOD terrain in WebGPU.<br>
  `WebGPU` `WGSL` `Terrain` · MIT · [Demo](https://damacdev.github.io/ExpoRush/) · [Brief](https://github.com/DaMacDev/ExpoRush/blob/main/PROJECT_LAAS_v2.md) · [Working notes](https://github.com/DaMacDev/ExpoRush/blob/main/STATUS.md) · Built with Claude Fable 5, per the author

- **[Murmuration Simulator](https://github.com/timkosters/murmuration-simulator)** — Browser flight among ten thousand birds simulated in C compiled to WebAssembly SIMD, where each bird follows its seven nearest neighbours; four species use published flocking studies, with terrain from map data and scripted Blender models.<br>
  `WebAssembly` `Flocking` `Three.js` · MIT · [Demo](https://www.timourkosters.com/explorations/murmuration-simulator) · Built with Claude Opus 5.6, per the author

- **[Nobody designed this animal](https://github.com/Yusufkuscu/nobody-designed-this-animal)** — Creatures evolved in MuJoCo from random bones and joints, then given skin and filmed in Blender as a short documentary; genomes, a summarizing prompt and the scoring rules that evolution exploited are published.<br>
  `MuJoCo` `Evolutionary simulation` `Blender Python` · MIT (code, genomes); film, images and sound not covered · [Film](https://github.com/Yusufkuscu/nobody-designed-this-animal/blob/main/docs/film.mp4) · [Prompt](https://github.com/Yusufkuscu/nobody-designed-this-animal/blob/main/PROMPT.md) · [Run records](https://github.com/Yusufkuscu/nobody-designed-this-animal/blob/main/evolution/runs.csv) · Built with Claude Opus 5.6, per the author

- **[One strand](https://github.com/alxpalacios/one-strand)** — Film of a knitted scarf unraveling, computed as a single 6,316-point yarn with bending, twisting and self-contact; the brief with its pass marks, seven build rounds and repeated pull tests are documented.<br>
  `Yarn simulation` `Offline rendering` `Single-file HTML` · MIT · [Brief](https://github.com/alxpalacios/one-strand/blob/HEAD/docs/BRIEF.md) · [How it was made](https://github.com/alxpalacios/one-strand/blob/HEAD/docs/HOW_IT_WAS_BUILT.md) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[Robarista](https://github.com/freakme83/robarista)** — Simulated robot arm that finds a randomly placed cup, pulls an espresso and serves it in MuJoCo, published as a one-prompt experiment with untouched code, a development log and 300 randomized trials, failures included.<br>
  `MuJoCo` `Motion planning` `Three.js` · MIT · [Prompt](https://github.com/freakme83/robarista/blob/main/PROMPT.txt) · [Validation](https://github.com/freakme83/robarista/blob/main/docs/VALIDATION.md) · [Development log](https://github.com/freakme83/robarista/blob/main/docs/DEVELOPMENT_LOG.md) · [Film](https://github.com/freakme83/robarista/releases/download/v1.0.0/robarista.mp4) · Built with Claude Opus 5.6 from one prompt, per the author

- **[rreusser.github.io notebooks](https://github.com/rreusser/rreusser.github.io)** — Interactive math and physics notebooks (stable fluids, Kuramoto–Sivashinsky, channel-flow DNS, Kerr geodesics) ported to Observable Notebook Kit with regl and WebGPU.<br>
  `WebGPU` `Simulation` `MCP` · MIT · [Example notebook](https://rreusser.github.io/notebooks/stable-fluids/) · [Notebook MCP server](https://github.com/rreusser/mcp-observable-notebookkit-debug) · [Write-up](https://rreusser.github.io/notebooks/rewriting-my-website-in-observable-notebook-kit/) · Ported with Claude Code through an MCP feedback loop, per the author

- **[Sedon](https://github.com/greggman/sedon)** — Node-graph procedural 3D content generator on WebGPU compute and render pipelines, with geometry nodes such as bevel, cached evaluation, live previews and undo, aimed at large scenes from small files.<br>
  `WebGPU` `WGSL` `Node graph` · MIT · [Demo](https://greggman.github.io/sedon/?anim=1) · [Notes on the process](https://github.com/greggman/sedon#vibe-coding) · Written by Claude under the author's supervision, per the author

- **[SnowBench](https://github.com/matthewthedude/snowbench)** — Winter yard in the browser where snow is a conserved quantity: steps, rolled balls and breaking snowmen only move mass between 8 mm columns, on a custom WebGPU renderer whose notes say which modules can be reused.<br>
  `WebGPU` `Snow simulation` `Custom renderer` · MIT (code), CC BY 4.0 (content) · [Play](https://snowbenchbymatthewabides.xyz) · [How it works](https://github.com/matthewthedude/snowbench/blob/HEAD/docs/snow.md) · Built mostly with Claude Opus 5.6 in Claude Code, per the author

- **[The Desert on a Drum](https://github.com/avihet1405/desert-on-a-drum)** — WebXR walk at eight-millimeter scale on a vibrating drum skin: humming excites membrane modes computed from Bessel zeros, and sand drifts away from the motion to uncover buried objects; physics, pitch and playthrough tests are included.<br>
  `WebXR` `Acoustics` `Granular simulation` · MIT · [Play](https://avihet1405.github.io/desert-on-a-drum/) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[TreeGen Studio](https://github.com/SamG-Coder/ProcThreeTree)** — Browser studio for recipe-based procedural trees, plants and terrain scenes, with a library of more than 1,500 models, a shader graph, visual scripting and exporters for major engines.<br>
  `Three.js` `Procedural vegetation` `WebMCP` · MIT · [Demo](https://samg-coder.github.io/ProcThreeTree/) · Commits co-authored by Devin and Claude Fable 5.2, per the repository history

- **[World Orogen](https://github.com/raguilar011095/planet_heightmap_generation)** — Browser planet builder that derives terrain from simulated plate tectonics, then layers climate, rivers and lakes, ice ages, geology, ores and food potential using named, simplified models.<br>
  `three.js` `Plate tectonics` `Climate` · GPL-3.0 · [Demo](https://orogen.studio/) · [Agent notes](https://github.com/raguilar011095/planet_heightmap_generation/blob/main/CLAUDE.md) · Commits co-authored by Claude Opus 5.5, per the repository history

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 05 — Blender, 3D modeling & reconstruction

Scripted modeling, CAD and reconstruction of real and imagined places and objects.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/yuechen-li-dev/Aetheris"><img src="https://github.com/user-attachments/assets/e1fe63d5-9ce1-4a84-8e71-6046f2a40df3" width="100%" alt="Image from Aetheris" /></a><br><sub><b>Aetheris</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Sunwood-ai-labs/ai-rally-cars-cadquery"><img src="https://raw.githubusercontent.com/Sunwood-ai-labs/ai-rally-cars-cadquery/15e304c236af9204a2b329c738246f364d154743/docs/media/kirisame13-poster.jpg" width="100%" alt="Image from AI Rally Cars in CadQuery" /></a><br><sub><b>AI Rally Cars in CadQuery</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Hekxagonal/barro"><img src="https://raw.githubusercontent.com/Hekxagonal/barro/9e541a5fe657efce2f85ebfd554b995c443f999e/docs/img/cartoons.png" width="100%" alt="Image from Barro" /></a><br><sub><b>Barro</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/danielsobrado/Codex-and-Blender"><img src="https://raw.githubusercontent.com/danielsobrado/Codex-and-Blender/e2d41423437e7ed9142ab2991a8b68d15ea85515/docs/images/forestInterior.jpg" width="100%" alt="Image from Codex and Blender" /></a><br><sub><b>Codex and Blender</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/y4h2/garment-workshop"><img src="https://raw.githubusercontent.com/y4h2/garment-workshop/7481c240e50887e23b14c4fd338361f4137048b7/examples/dress/preview.jpg" width="100%" alt="Image from garment-workshop" /></a><br><sub><b>garment-workshop</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/ndr3svt/humanLab"><img src="https://raw.githubusercontent.com/ndr3svt/humanLab/9eda343b0a33063e5ec2fe5f9ebaf5b262ca310d/docs/media/hero-night.jpg" width="100%" alt="Image from Human Lab" /></a><br><sub><b>Human Lab</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/louistrue/eiffel-tower-ifc"><img src="https://raw.githubusercontent.com/louistrue/eiffel-tower-ifc/b16ea2f20e7e88645a6baf4c8a223c5ea9b4d014/docs/Views/Parvis.png" width="100%" alt="Image from La Tour Eiffel (IFC)" /></a><br><sub><b>La Tour Eiffel (IFC)</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/flowith-ai/OpenShanshui"><img src="https://raw.githubusercontent.com/flowith-ai/OpenShanshui/a468ff02c67ef5e705d9072b2dd2dfb31346e6f4/docs/stills/still-1.0s.jpg" width="100%" alt="Image from OpenShanshui" /></a><br><sub><b>OpenShanshui</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Roboparty/Scene2Sim"><img src="https://repository-images.githubusercontent.com/1385212125/55550228-572a-4e1e-b6e8-b6d5269efd40" width="100%" alt="Image from Scene2Sim" /></a><br><sub><b>Scene2Sim</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Ivan666jjj/yuanmingyuan-restoration"><img src="https://raw.githubusercontent.com/Ivan666jjj/yuanmingyuan-restoration/a6818aca361a01295fe5a429f47bda1e44c0a648/public/images/restorations/haiyantang.webp" width="100%" alt="Image from Yuanmingyuan Digital Restoration" /></a><br><sub><b>Yuanmingyuan Digital Restoration</b></sub></td>
</tr>
</table>

- **[Aetheris](https://github.com/yuechen-li-dev/Aetheris)** — Code-first boundary-representation CAD kernel in C# that compiles a typed modeling language into exact STEP AP242 solids, with sheet metal, FEA, manufacturing annotations and drawings.<br>
  `C#` `B-rep CAD` `STEP` · AGPL-3.0 · [Showcase](https://aetheris-difference-engine-showcase.yuechenli.workers.dev/) · [Development history](https://github.com/yuechen-li-dev/Aetheris/blob/HEAD/docs/development/history/README.md) · Built with GPT, Claude and Gemini models, per the author

- **[AHA-3D](https://github.com/KevinXu02/aha-3d)** — Agentic real-to-sim pipeline that rebuilds a filmed room as an editable Blender scene, with agents authoring and checking geometry, materials and lighting against photos.<br>
  `Blender Python` `Real-to-sim` `Agent Skills` · Apache-2.0 · [Demo](https://kevinxu02.github.io/real2sim-indoor-site/aha3d/) · [Pipeline](https://github.com/KevinXu02/aha-3d/blob/HEAD/docs/PIPELINE.md) · [Paper](https://arxiv.org/abs/2612.15487)

- **[AI Rally Cars in CadQuery](https://github.com/Sunwood-ai-labs/ai-rally-cars-cadquery)** — Fictional rally cars designed as CadQuery code by three models, before and after they had to compare drivetrain layouts; the nine specifications, work logs, saved revisions and Blender film scripts are published.<br>
  `CadQuery` `Model comparison` `Blender Python` · MIT · [Demo](https://sunwood-ai-labs.github.io/ai-rally-cars-cadquery/?lang=en) · [Specs](https://github.com/Sunwood-ai-labs/ai-rally-cars-cadquery/tree/HEAD/prompts) · [Design record](https://github.com/Sunwood-ai-labs/ai-rally-cars-cadquery/tree/HEAD/cars) · Cars designed by Claude Opus 5.6, Claude Sonnet 5.6 and GLM 5.4, per the author

- **[Barro](https://github.com/Hekxagonal/barro)** — Modeling engine for printable figures and other organic forms: agents write a small text language, evaluated in Rust as signed distance fields, and get four-view renders, printability checks and human grading sheets over MCP.<br>
  `Rust` `Signed distance fields` `MCP` · Apache-2.0 · [Demo](https://hekxagonal.github.io/barro/) · [Skill](https://github.com/Hekxagonal/barro/blob/main/skills/barro/SKILL.md) · [Evaluation notes](https://github.com/Hekxagonal/barro/blob/main/docs/status.md) · Sample figures by Claude Opus 5.6 and Sonnet 5.6, per the author

- **[Calibre 5.6](https://github.com/BigAL1486/calibre-5-6)** — Hand-wound tourbillon watch defined by closed-form kinematics, modeled and filmed through Blender Python and mirrored in a three.js page; tests measure gear-tooth overlap and compare film and page angles.<br>
  `Blender Python` `Three.js` `Kinematics` · MIT · [Live watch](https://bigal1486.github.io/calibre-5-6/) · [Movement tests](https://github.com/BigAL1486/calibre-5-6/blob/main/tests/test_movement.py) · [Film](https://github.com/BigAL1486/calibre-5-6/releases/latest) · Built with Claude Opus 5.6, per the author

- **[Codex and Blender](https://github.com/danielsobrado/Codex-and-Blender)** — Git-controlled Blender pipeline: YAML specs and bpy scripts build scenes headlessly, renders pass structural and image checks, and a bounded agent loop applies source corrections.<br>
  `Blender Python` `YAML` `Render checks` · MIT · [Demo](https://danielsobrado.github.io/Codex-and-Blender/) · [Review prompt](https://github.com/danielsobrado/Codex-and-Blender/blob/main/prompts/visual_review.md) · [Agent rules](https://github.com/danielsobrado/Codex-and-Blender/blob/main/AGENTS.md) · Built with GPT-6 Astra in Codex, per the author

- **[garment-workshop](https://github.com/y4h2/garment-workshop)** — Garment pipeline for 3D characters that starts from flat pattern pieces: browser editors for a dress and coats, Blender cloth simulation for idle, walk and run, and motion compressed to bones in a GLB with clipping checks.<br>
  `Sewing patterns` `Cloth simulation` `glTF` · MIT · [Editor](https://dress.thought2x.com) · [Examples](https://github.com/y4h2/garment-workshop/tree/HEAD/examples) · Code written with Claude and fabric prints with Codex, per the author

- **[Human Lab](https://github.com/ndr3svt/humanLab)** — Meta's parametric MHR body ported from PyTorch to browser JavaScript, then given simulated hair and garments, planted footsteps, moods and camera tracking; a person is stored as about 1 KB of JSON.<br>
  `Parametric characters` `Three.js` `Cloth simulation` · Apache-2.0 · [Demo](https://ndr3svt.github.io/humanLab/) · [Pipeline](https://github.com/ndr3svt/humanLab/tree/HEAD/pipeline) · [Checks](https://github.com/ndr3svt/humanLab#checked) · Built with Claude Opus 5.6, per the author

- **[Humanoit](https://github.com/azakhary/humanoit)** — Browser editor for 3D characters that joins body and face sculpting, strand hair, sewn-pattern clothing and animation; agents can build in the open project over MCP, with user-granted permissions and approval steps.<br>
  `Three.js` `Character modeling` `MCP` · MIT (code), assets under mixed terms · [Editor](https://humanoit.dev/) · [Skills](https://github.com/azakhary/humanoit/tree/HEAD/skills) · [Asset licenses](https://github.com/azakhary/humanoit/blob/HEAD/LICENSES.md)

- **[La Tour Eiffel (IFC)](https://github.com/louistrue/eiffel-tower-ifc)** — Eiffel Tower at full 330 m as an IFC building model, written in Python by several agents on shared datums; checks on the exported file found lift clashes, and sources, tasks and token counts are published.<br>
  `IFC` `Python` `Parametric modeling` · MPL-2.0 · [Viewer](https://louistrue.github.io/eiffel-tower-ifc/Explore.html) · [Process](https://github.com/louistrue/eiffel-tower-ifc/blob/HEAD/PROCESS.md) · Built with GPT-6.3 Astra and GPT-6.2 Sol in Codex, per the author

- **[maquette](https://github.com/Francesco149/maquette)** — Kit for a coding agent to model an anime character in Blender from one drawing: one source file, checks that report faults with coordinates, and a final review by an agent that has not seen the run.<br>
  `Blender` `Character modeling` `Blind review` · MIT (kit), sample characters not covered · [Project page](https://francesco149.github.io/maquette/) · [How it works](https://github.com/Francesco149/maquette/blob/HEAD/docs/how-it-works.md) · Most recent commits co-authored by Claude Opus 5.6, per the repository history

- **[measured-cad](https://github.com/wldblbll/measured-cad)** — Loop that turns eight photographs into an editable CadQuery program and shows the model its errors in millimeters; on four invented objects, two corrections raised the correct surface from 29 to 67 percent, per the author.<br>
  `CadQuery` `Photo to CAD` `Measured feedback` · Apache-2.0 · [Write-up](https://walidbelballi.com/articles/can-you-trust-ai-cad) · [Report](https://github.com/wldblbll/measured-cad/blob/HEAD/docs/REPORT.md) · [Prompts](https://github.com/wldblbll/measured-cad/blob/HEAD/measured_cad/prompts.py) · Commits co-authored by Claude Code, per the repository history

- **[OpenShanshui](https://github.com/flowith-ai/OpenShanshui)** — Blender Python and Cycles kit that stages 570 AI-painted ink-landscape peaks along a 10 km camera flight, with scripted materials, compositing, per-frame layout data and a three.js port.<br>
  `Blender Python` `Cycles` `three.js` · MIT · [Web version](https://flowith-ai.github.io/OpenShanshui/examples/web/) · [Original post](https://flowith.io/community/ink-then-mountains-570-painted-peaks-coded-in-bl) · Code by a coding agent and paintings by Nano Banana 3, per the author

- **[Scene2Sim](https://github.com/Roboparty/Scene2Sim)** — Real-to-sim toolkit that splits 3D Gaussian splats into PBR meshes with convex collision, exports USD and MJCF, verifies settling in MuJoCo and generates seeded scene variants.<br>
  `Gaussian splatting` `OpenUSD` `MuJoCo` · MIT · [Demo](https://huggingface.co/spaces/Wgeorge321/roboparty-real2sim-showcase) · [Original request](https://github.com/Roboparty/Scene2Sim/blob/main/USER_REQUEST.md) · [Agent rules](https://github.com/Roboparty/Scene2Sim/blob/main/AGENTS.md)

- **[turkisi-cad-agent](https://github.com/TurkisiEngineering/turkisi-cad-agent)** — Agent workspace for mechanical CAD in SolidCraft, build123d, FreeCAD and Fusion 360, with separate specifying, modeling, measuring and reviewing roles; its worked example is a six-station assembly machine rejected and revised after independent review.<br>
  `Mechanical CAD` `MCP` `Agent Skills` · Apache-2.0 · [Worked example](https://github.com/TurkisiEngineering/turkisi-cad-agent/tree/main/examples/opus56-mechanical-automation) · [First review](https://github.com/TurkisiEngineering/turkisi-cad-agent/blob/main/examples/opus56-mechanical-automation/REVIEW_R1.md) · [Agent rules](https://github.com/TurkisiEngineering/turkisi-cad-agent/blob/main/AGENTS.md) · Example machine designed by Claude Opus 5.6, per the author

- **[USDCraft](https://github.com/NVlabs/USDCraft)** — Agent framework that models everyday objects as Python programs from text, images or scans, checks them against renders and measurements, and exports URDF and USD with PhysX action tests.<br>
  `OpenUSD` `PhysX` `Agent framework` · Apache-2.0 · [Project page](https://nvlabs.github.io/USDCraft/v2) · [Golden prompts](https://github.com/NVlabs/USDCraft/tree/HEAD/tests/golden/prompts) · [Paper](https://arxiv.org/abs/2612.03411)

- **[Yuanmingyuan Digital Restoration](https://github.com/Ivan666jjj/yuanmingyuan-restoration)** — Bilingual atlas reconstructing 77 Old Summer Palace scenes from 18th-century albums and Lei-family drawings, pairing Blender massing models with AI repaints and citing sources and prompts per scene.<br>
  `Blender` `Digital heritage` `Image models` · MIT · [Atlas](https://ivan666jjj.github.io/yuanmingyuan-restoration/) · [Scene data and prompts](https://github.com/Ivan666jjj/yuanmingyuan-restoration/blob/HEAD/src/data/scenes.json) · Image models recorded per scene

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 06 — Code-driven film, animation & audio

Films, animation and sound produced from code, and the tools that render them.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/bangtutorial/bang-motion"><img src="https://raw.githubusercontent.com/bangtutorial/bang-motion/2383b228dca8497b6d046f7c215ceeb969b79c8a/docs/gallery/hero.jpg" width="100%" alt="Image from Bang Motion" /></a><br><sub><b>Bang Motion</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/ChetasLua/bide"><img src="https://raw.githubusercontent.com/ChetasLua/bide/d581a308b9ff88f1ce58b03de5167c1c658ad671/docs/s3.jpg" width="100%" alt="Image from bide" /></a><br><sub><b>bide</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/petergpt/cpp-3d-styles"><img src="https://raw.githubusercontent.com/petergpt/cpp-3d-styles/21d98c164488e72c8a36d21b4824247d39ea9118/films/sora-in-cpp/shots/coffee/frame.jpg" width="100%" alt="Image from C++ 3D Styles" /></a><br><sub><b>C++ 3D Styles</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/showlab/Code2Video"><img src="https://raw.githubusercontent.com/showlab/Code2Video/637509294e936b231d220bb555cf74eeedcb9dfd/assets/videos/veo/Hanoi.gif" width="100%" alt="Image from Code2Video" /></a><br><sub><b>Code2Video</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/kajisho5/ffmpeg-skill"><img src="https://raw.githubusercontent.com/kajisho5/ffmpeg-skill/0fb5316d31e568f06b5c96856d1f892d503e3449/brand/social-preview.jpg" width="100%" alt="Image from ffmpeg-skill" /></a><br><sub><b>ffmpeg-skill</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Meenic/firing-order"><img src="https://raw.githubusercontent.com/Meenic/firing-order/3fca86de542cb09463357f49e6f981f1e308d6f1/media/screenshot.png" width="100%" alt="Image from Firing Order" /></a><br><sub><b>Firing Order</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/heygen-com/hyperframes"><img src="https://repository-images.githubusercontent.com/1177402105/22efe22c-0a60-4b45-90ef-316575d95375" width="100%" alt="Image from HyperFrames" /></a><br><sub><b>HyperFrames</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Phantom-Con-Artist/jatraa"><img src="https://raw.githubusercontent.com/Phantom-Con-Artist/jatraa/36e2d3a1fdc8f0aa36140e8a51567fce51e18912/assets/readme/films/paper-forest.webp" width="100%" alt="Image from Jatraa" /></a><br><sub><b>Jatraa</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/JakobThiessen/MuseScore_MCP_Server"><img src="https://raw.githubusercontent.com/JakobThiessen/MuseScore_MCP_Server/25e1f197c81bfcd58dcd8cc3691da60ea684e613/docs/images/create_score.png" width="100%" alt="Image from MuseScore MCP Server" /></a><br><sub><b>MuseScore MCP Server</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/OpenMontageInc/OpenMontage"><img src="https://repository-images.githubusercontent.com/1195360525/9b7633b4-c132-44c4-ad39-656c70b89d55" width="100%" alt="Image from OpenMontage" /></a><br><sub><b>OpenMontage</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/joseph-robert-f/pangea-radio"><img src="https://raw.githubusercontent.com/joseph-robert-f/pangea-radio/5a7ccdbcc9b150d7e6c5866dd98aff2523c5c6e3/docs/media/radio.png" width="100%" alt="Image from Pangea Radio" /></a><br><sub><b>Pangea Radio</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/flowith-ai/remake-everything"><img src="https://raw.githubusercontent.com/flowith-ai/remake-everything/893710ab55d89f3301dca854f3911b9b59c3a705/docs/media/wall.webp" width="100%" alt="Image from Remake Everything" /></a><br><sub><b>Remake Everything</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/anstapnever/snow-globe"><img src="https://raw.githubusercontent.com/anstapnever/snow-globe/941f15439b6ca7e5333f7a355eca8f0dd87a05b8/docs/stills/poster.jpg" width="100%" alt="Image from Snow Globe" /></a><br><sub><b>Snow Globe</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/michaelrubloff/splat-walkthrough"><img src="https://raw.githubusercontent.com/michaelrubloff/splat-walkthrough/e8592fa947909ea1b0c3f343065ac81e8c6ad888/media/still-street.jpg" width="100%" alt="Image from splat-walkthrough" /></a><br><sub><b>splat-walkthrough</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/miskibin/synkopa"><img src="https://raw.githubusercontent.com/miskibin/synkopa/babf71ed713439e86889f8bf099743fbd2a0fbd8/site/img/readme-hero.webp" width="100%" alt="Image from Synkopa" /></a><br><sub><b>Synkopa</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/MACVXACE/unrung"><img src="https://macvxace.github.io/unrung/og-image.png" width="100%" alt="Image from Unrung" /></a><br><sub><b>Unrung</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/dososo/tiangong"><img src="https://raw.githubusercontent.com/dososo/tiangong/367670fa0e1101d1d123679d2f4308ec5c1d365d/media/cover.jpg" width="100%" alt="Image from 天宫 · The Celestial Palace" /></a><br><sub><b>天宫 · The Celestial Palace</b></sub></td>
</tr>
</table>

- **[Agentic Music Studio](https://github.com/keijiro/agentic-music-studio)** — Python package that turns scores written by coding agents into finished audio, with chord notation, General MIDI instruments, synthetic singing, stems, loudness targets and piano-roll checks; a linked repository uses it for a music video.<br>
  `Score to audio` `Python` `Synthetic singing` · Unlicense · [Music video](https://github.com/keijiro/tebanashi-bloom) · [Comparison](https://github.com/keijiro/agentic-music-test) · Music video made with Claude Opus 5.6 and GPT-6.3 Astra, per the author

- **[Bang Motion](https://github.com/bangtutorial/bang-motion)** — Agent skill, written in Indonesian, for browser motion graphics: rules the agent checks in its own code to avoid slide-like scenes, twelve HTML starters, synthesized sound effects and frame-by-frame export.<br>
  `Agent Skills` `GSAP` `Canvas 2D` · MIT · [Skill](https://github.com/bangtutorial/bang-motion/blob/HEAD/SKILL.md) · [Slide-avoidance rules](https://github.com/bangtutorial/bang-motion/blob/HEAD/references/anti-ppt.md) · [Starters](https://github.com/bangtutorial/bang-motion/tree/HEAD/assets)

- **[bide](https://github.com/ChetasLua/bide)** — Film of Danny Boy sung by a vocal tract simulated in standard-library Python, backed by modeled harp, strings and whistle, and redrawn live in WebGL2 as pastel and pencil inside one HTML file.<br>
  `Vocal-tract synthesis` `Python` `WebGL2` · MIT · [Film (HTML)](https://github.com/ChetasLua/bide/blob/main/dist/bide.html) · [Voice source](https://github.com/ChetasLua/bide/tree/main/voice) · Built with Claude Opus 5.5, per the author

- **[Bloodshot](https://github.com/anomalyco/bloodshot)** — Film engine in the Blood language: shots are pure functions of time, drawn in 2D or path-traced 3D with synthesized sound; an agent skill guides authoring and CPU checks catch defects before rendering.<br>
  `Path tracing` `Motion graphics` `Agent Skills` · MIT · [Example films](https://github.com/anomalyco/bloodshot/blob/HEAD/docs/films.md) · [Skill](https://github.com/anomalyco/bloodshot/blob/HEAD/skills/bloodshot/SKILL.md) · [Architecture](https://github.com/anomalyco/bloodshot/blob/HEAD/ARCHITECTURE.md)

- **[C++ 3D Styles](https://github.com/petergpt/cpp-3d-styles)** — 630 six-second C++ 3D style studies and 15 longer films, each with source and a look recipe, plus an agent skill that adapts a chosen style to a new story.<br>
  `C++` `Metal` `Agent Skills` · MIT · [Gallery](https://cpp-3d-styles.petergostev.chatgpt.site/) · [Skill](https://github.com/petergpt/cpp-3d-styles/blob/main/skills/code-to-video-cpp/SKILL.md)

- **[Code2Video](https://github.com/showlab/Code2Video)** — Planner, coder and critic agents storyboard, write and visually refine Manim code for educational videos, evaluated on the released MMMC set against pixel-space video generators.<br>
  `Manim` `Python` `Multi-agent` · MIT · [Project page](https://showlab.github.io/Code2Video/) · [Paper](https://arxiv.org/abs/2510.01174)

- **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** — Local video-editing program for agents, written in Rust around FFmpeg: one command combines cuts, reframing, captions and loudness in a single encode, then measures the written file; also served over MCP.<br>
  `FFmpeg` `Rust` `MCP` · MIT · [Docs](https://kajisho5.github.io/ffmpeg-skill/) · [Skill](https://github.com/kajisho5/ffmpeg-skill/blob/main/skills/ffmpeg-skill/SKILL.md)

- **[Firing Order](https://github.com/Meenic/firing-order)** — Combustion engines heard live in a terminal from one C++ file: valve timing, gas flow and pipe pressure waves make the sound while a simulated clutch, gearbox and car load the crankshaft.<br>
  `Physical modeling` `C++` `Real-time audio` · MIT · [Releases](https://github.com/Meenic/firing-order/releases/latest) · [Source](https://github.com/Meenic/firing-order/blob/main/firing-order.cpp) · Original code written with Claude Opus 5.6, per the author

- **[HyperFrames](https://github.com/heygen-com/hyperframes)** — Renderer that steps timed HTML, CSS and JavaScript compositions frame by frame in headless Chrome and encodes reproducible MP4 with FFmpeg; ships a CLI, a block catalog and agent skills.<br>
  `HTML/CSS` `Headless Chrome` `FFmpeg` · Apache-2.0 · [Examples](https://hyperframes.heygen.com/examples) · [Skills](https://github.com/heygen-com/hyperframes/tree/main/skills/hyperframes)

- **[Jatraa](https://github.com/Phantom-Con-Artist/jatraa)** — Desktop motion design studio where a person and an agent edit one timeline: MCP tools make undoable changes, report speed, overshoot and distances as numbers, and test stated conditions on each frame.<br>
  `Motion design` `MCP` `Motion measurement` · MIT · [Example films](https://github.com/Phantom-Con-Artist/jatraa#films-agents-made-with-it) · [Research notes](https://github.com/Phantom-Con-Artist/jatraa/tree/HEAD/docs/research) · [Comparison](https://github.com/Phantom-Con-Artist/jatraa#jatraa-and-hyperframes) · Built with Claude Opus 5.6, per the repository history

- **[MuseScore MCP Server](https://github.com/JakobThiessen/MuseScore_MCP_Server)** — MCP server for MuseScore Studio with a headless file backend and a live plugin: score analysis, editing, transposition, parts, rehearsal tracks and MusicXML, MIDI, PDF or audio export.<br>
  `MuseScore` `Notation` `MCP` · MIT · [API coverage](https://github.com/JakobThiessen/MuseScore_MCP_Server/blob/HEAD/docs/COVERAGE.md) · Most recent commits co-authored by Claude Sonnet 5.5, per the repository history

- **[OpenMontage](https://github.com/OpenMontageInc/OpenMontage)** — Agent-orchestrated video production framework: YAML pipeline manifests and Markdown stage skills drive tools for scripting, asset generation, Remotion and FFmpeg rendering, and post-render checks.<br>
  `Python` `Remotion` `FFmpeg` · AGPL-3.0 · [Site](https://openmontage.video/) · [Prompt gallery](https://github.com/OpenMontageInc/OpenMontage/blob/main/PROMPT_GALLERY.md) · [Pipelines](https://github.com/OpenMontageInc/OpenMontage/tree/main/pipeline_defs)

- **[Pangea Radio](https://github.com/joseph-robert-f/pangea-radio)** — Browser radio that composes from a city's current weather using synthesized sound only, with a case study on whether a model can judge music: 48 hours of agent critiques, then blind trials at matched loudness.<br>
  `Web Audio` `Sonification` `Blind tests` · MIT · [Listen](https://pangearadio.app) · [Blind test](https://github.com/joseph-robert-f/pangea-radio/blob/HEAD/scripts/listen.mjs) · Music critiqued by GPT-6.3 Astra, per the author; some commits co-authored by Claude Opus 5.6, per the repository history

- **[Remake Everything](https://github.com/flowith-ai/remake-everything)** — Agent skill and Python/FFmpeg tooling that rebuilds reference shots as code-rendered 3D scenes matched frame by frame, with SSIM diffs, comparison films, playable scenes and glTF export.<br>
  `Blender` `FFmpeg` `Agent Skills` · MIT · [Gallery](https://flowith-ai.github.io/remake-everything/) · [Skill](https://github.com/flowith-ai/remake-everything/blob/main/skills/remake-everything/SKILL.md) · Published remakes made with GPT-6.3 Astra in Codex, per the author

- **[Remotion Agent Skills](https://github.com/remotion-dev/skills)** — Official Remotion skills for agents writing React-based programmatic video: composition structure, timing, captions, map animation, rendering, Studio editing and upgrades.<br>
  `Remotion` `React` `Agent Skills` · Remotion License (source-available) · [Best-practices skill](https://github.com/remotion-dev/skills/tree/main/skills/remotion-best-practices)

- **[Snow Globe](https://github.com/anstapnever/snow-globe)** — Thirty-second Blender Cycles short built from Python, where poses, camera and synthesized sound read one timeline file so any frame renders alone; ships the production brief, a mistakes log and geometry and audio checks.<br>
  `Blender Python` `Cycles` `Procedural audio` · MIT · [Film](https://github.com/anstapnever/snow-globe/blob/main/film/snow-globe.mp4) · [Prompt](https://github.com/anstapnever/snow-globe/blob/main/PROMPT.md) · [Making-of](https://github.com/anstapnever/snow-globe/blob/main/docs/MAKING.md) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough)** — Agent skill for filming inside a Gaussian splat: it plans a route, simulates a handheld phone camera, checks for collisions and blur, and can add narration to the finished video.<br>
  `Gaussian splats` `Agent Skills` `Camera simulation` · Apache-2.0 · [Skill](https://github.com/michaelrubloff/splat-walkthrough/blob/HEAD/SKILL.md) · Written with Claude Code, per the author; most recent commits co-authored by Claude Fable 5.2 and Claude Opus 5.6, per the repository history

- **[Strudel MCP (live-coding-music-mcp)](https://github.com/williamzujkowski/live-coding-music-mcp)** — MCP server that drives Strudel live-coding sessions through Playwright: pattern editing, playback, audio capture with FFT, tempo and key analysis, music-theory generators, and MIDI import and export.<br>
  `Strudel` `MCP` `Web Audio` · AGPL-3.0 · [Example patterns](https://github.com/williamzujkowski/live-coding-music-mcp/tree/main/patterns/examples)

- **[Synkopa](https://github.com/miskibin/synkopa)** — Open-source desktop DAW that agents can drive from a command line or MCP: project contents come back as JSON, notes and sidechains can be edited, and offline bounces report peak, loudness and clipping.<br>
  `DAW` `Rust` `CLI` · AGPL-3.0 · [Docs](https://github.com/miskibin/synkopa/blob/HEAD/docs/cli.md)

- **[Unrung](https://github.com/MACVXACE/unrung)** — Enumeration of an entire family of change-ringing methods for eight bells, 501,783,677 by its stated definition, any of which can be played and compared with the 7,941 rung since 1718; proof and blind test are published.<br>
  `Bell ringing` `Enumeration` `Data study` · MIT · [Atlas](https://macvxace.github.io/unrung/) · [Proof](https://github.com/MACVXACE/unrung/blob/HEAD/PROOF.md) · Built with Claude Opus 5.6 and 5.5 in Claude Code, per the author

- **[Zero Likes](https://github.com/simonw/zero-likes)** — Thirty-second vertical short composited on the CPU in C++ from six generated image triptychs, with simulated tears, procedural coins, a synthesized score and narration, and a hash-checked render.<br>
  `C++` `CPU rendering` `FFmpeg` · *No license* · [Film](https://static.simonwillison.net/static/2026/slop-video.mp4) · [Prompts](https://github.com/simonw/zero-likes/blob/HEAD/Zero-Likes-prompts.md) · Made with GPT-6.3 Astra in the ChatGPT app, per the author

- **[天宫 · The Celestial Palace](https://github.com/dososo/tiangong)** — Film and walkable web palace after chapter four of Journey to the West, both drawn by one engine-free WebGL2 renderer, with storyboard, scripted score and a verification report that compares re-rendered frames by hash.<br>
  `WebGL2` `SDF modeling` `Procedural audio` · Apache-2.0 · [Watch and walk in](https://dososo.github.io/tiangong/) · [Storyboard](https://github.com/dososo/tiangong/blob/HEAD/docs/STORYBOARD.md) · [Verification report](https://github.com/dososo/tiangong/blob/HEAD/docs/verification/VERIFICATION_REPORT.md) · Built with Claude Opus 5.6 in Claude Code, per the author

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 07 — Creative applications & experimental interfaces

Tools for making things, with AI agents or models inside the workflow.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/gregce/by-taking-away"><img src="https://raw.githubusercontent.com/gregce/by-taking-away/404d8a3b93477a537a9ce49460850be902ace0a9/docs/readme/stone.webp" width="100%" alt="Image from By Taking Away" /></a><br><sub><b>By Taking Away</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Adam-CAD/CADAM"><img src="https://raw.githubusercontent.com/Adam-CAD/CADAM/f48474f129358ae2c338c2e578f4711eb6c2ba06/benchmarks/13-v8-engine.gif" width="100%" alt="Image from CADAM" /></a><br><sub><b>CADAM</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/fltman/citywerk"><img src="https://raw.githubusercontent.com/fltman/citywerk/a5962326f381d0a2b50d0136a126ea47bbe11a5e/docs/vallingby.png" width="100%" alt="Image from Citywerk" /></a><br><sub><b>Citywerk</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/yungbose/ESPgotchi"><img src="https://raw.githubusercontent.com/yungbose/ESPgotchi/74e772f32f5d1177b7075e13873f5b73f8320e28/docs/pictures/hero-still.webp" width="100%" alt="Image from ESPgotchi" /></a><br><sub><b>ESPgotchi</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/ericflo/exhibit"><img src="https://raw.githubusercontent.com/ericflo/exhibit/a08b3416b2ca76079dc2f74dd4f1a510d9424672/docs/hole.png" width="100%" alt="Image from Exhibit" /></a><br><sub><b>Exhibit</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Misakago/langcore-live2d-studio"><img src="https://raw.githubusercontent.com/Misakago/langcore-live2d-studio/8f5021d61034fc10957e4776c4bf114c43c88404/docs/previews/studio-desktop.webp" width="100%" alt="Image from LangCore Live2D Studio" /></a><br><sub><b>LangCore Live2D Studio</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Rektoooooo/nothing-but-nand"><img src="https://raw.githubusercontent.com/Rektoooooo/nothing-but-nand/0bd44b2d61bdc097578f653c6ad9c9609b86ed61/preview.jpg" width="100%" alt="Image from Nothing but NAND" /></a><br><sub><b>Nothing but NAND</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/gulnoorCheema/OpenEngineering"><img src="https://gulnoorcheema.github.io/OpenEngineering/social/home.png" width="100%" alt="Image from OpenEngineering" /></a><br><sub><b>OpenEngineering</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/ukslim/stand-further-back"><img src="https://raw.githubusercontent.com/ukslim/stand-further-back/1042ce6b40cb667815720240a1c7b4d6ad0af615/public/share.jpg" width="100%" alt="Image from Stand Further Back" /></a><br><sub><b>Stand Further Back</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/Robinnnnn/yt-guitar-tabs"><img src="https://raw.githubusercontent.com/Robinnnnn/yt-guitar-tabs/03b4e2a1e1d957bed138925c0b02e874bd3d84a3/docs/images/autumn-leaves.jpg" width="100%" alt="Image from YouTube to Guitar Tabs" /></a><br><sub><b>YouTube to Guitar Tabs</b></sub></td>
</tr>
</table>

- **[By Taking Away](https://github.com/gregce/by-taking-away)** — Scroll-driven essay in which a marble cat is carved from its block in real time: 701 interlocking stones cut by Python tools, falls precomputed by a rigid-body solver, and marble computed in three.js shaders.<br>
  `three.js` `GLSL` `Procedural geometry` · Apache-2.0 (code, tools, shapes); essay text and hero picture all rights reserved · [Read](https://www.gregceccarelli.com/writing/by-taking-away) · [Prompt](https://github.com/gregce/by-taking-away/blob/HEAD/PROMPT.md) · [Process](https://github.com/gregce/by-taking-away/blob/HEAD/docs/HOW-IT-WAS-MADE.md) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[CADAM](https://github.com/Adam-CAD/CADAM)** — Browser text- and image-to-CAD app in which a language model writes parametric OpenSCAD, rendered with OpenSCAD-WASM; dimensions become live sliders and models export to STL, SCAD or DXF.<br>
  `OpenSCAD` `WebAssembly` `Parametric CAD` · GPL-3.0 · [App](https://adam.new/cadam) · [Example prompts and outputs](https://github.com/Adam-CAD/CADAM/tree/master/benchmarks)

- **[Citywerk](https://github.com/fltman/citywerk)** — Swedish town districts patched like a modular synthesizer, with shops as modules, opening hours as dials and simulated residents as the signal; a search proposes rewirings and scores them on unseen residents.<br>
  `Agent-based simulation` `WebGL2` `Modular interface` · MIT (code), ODbL-1.0 (map data) · [Evidence](https://github.com/fltman/citywerk/blob/HEAD/data/evidence.json) · [Checks](https://github.com/fltman/citywerk/blob/HEAD/tools/check.mjs) · Built with Claude Opus 5.6, per the repository history

- **[ESPgotchi](https://github.com/yungbose/ESPgotchi)** — Virtual pet for Espressif's ESP-Mosaico touch device: a dog modeled from photographs is prerendered in Blender and composited live in C with loose-block physics, hair and sound; a staged prompt covers making another dog.<br>
  `Embedded C` `Blender` `Virtual pet` · Apache-2.0 (code), CC BY-NC-SA 4.0 (art) · [Film](https://yungbose.github.io/ESPgotchi/) · [Prompt](https://github.com/yungbose/ESPgotchi/blob/HEAD/docs/your-dog-prompt.md) · [How it was made](https://github.com/yungbose/ESPgotchi/blob/HEAD/docs/how-it-was-made.md) · Built with GPT-6.3 Astra and Claude Opus 5.6, per the author

- **[Exhibit](https://github.com/ericflo/exhibit)** — Small language whose programs are interactive diagrams: readers drag its quantities, a question mark reveals the steps behind a value, and stated claims are proved or tested, with a checker and a text reference for agents.<br>
  `Explorable explanation` `DSL` `Proof checks` · MIT · [Playground](https://exhibitlang.com/play/) · [Agent notes](https://exhibitlang.com/agents/) · Commits co-authored by Claude Opus 5.6, per the repository history

- **[LangCore Live2D Studio](https://github.com/Misakago/langcore-live2d-studio)** — Browser workbench that rigs layered anime character art with a custom WebGL2 Bezier-warp deformer, pendulum hair physics and local MediaPipe face tracking, plus an agent skill for new characters.<br>
  `WebGL2` `MediaPipe` `Agent Skills` · AGPL-3.0 · [Demo](https://langcore-live2d-studio.togetherconsider.workers.dev/) · [Skill](https://github.com/Misakago/langcore-live2d-studio/blob/main/.agents/skills/nb3-live2d-studio/SKILL.md)

- **[Live ontwerpen in VR](https://github.com/stevedep/vr-live-ontwerpen)** — WebXR room linked to a coding-agent session on the same network: the designer stands inside a 3D model, speaks a change, and the agent edits the model or the room while it is being viewed.<br>
  `WebXR` `Voice` `Live editing` · MIT · [Video](https://www.youtube.com/watch?v=3maehpK6B8g) · Commits co-authored by Claude Opus 5.6, per the repository history

- **[Nothing but NAND](https://github.com/Rektoooooo/nothing-but-nand)** — Small 8-bit computer simulated from 12,989 NAND gates that the page places and wires itself; it runs two games while viewers zoom down to transistors, trace a pixel backwards or jam a gate.<br>
  `Logic simulation` `WebGL2` `Interactive explainer` · MIT · [Demo](https://nand.sebthe.dev) · [Instruction set](https://github.com/Rektoooooo/nothing-but-nand/blob/main/docs/isa.md) · [Tests](https://github.com/Rektoooooo/nothing-but-nand/tree/main/test) · Built with Claude Opus 5.6, per the author

- **[OpenEngineering](https://github.com/gulnoorCheema/OpenEngineering)** — Scroll-driven interactive 3D explainers for engines, gears, differentials and watch escapements, with mechanics computed in tested TypeScript and editable Blender part sources.<br>
  `React Three Fiber` `TypeScript` `Blender` · MIT · [Site](https://gulnoorcheema.github.io/OpenEngineering/) · [Brief](https://github.com/gulnoorCheema/OpenEngineering/blob/HEAD/docs/ASTRA-BRIEF.md) · [Build log](https://github.com/gulnoorCheema/OpenEngineering/blob/HEAD/docs/BUILD-LOG.md) · Built with GPT-6 Astra, per the author

- **[Somnium: a dream of the night sky](https://github.com/pkaeding/somnium)** — Night-sky explorer that keeps true scale from a field on Earth to the whole galaxy; each scene answers one astronomy question with real catalogues, unit and browser tests, and a logged prompt with its decisions.<br>
  `three.js` `TypeScript` `Prompt log` · *No license* · [Site](https://pkaeding.github.io/somnium/) · [Spec](https://github.com/pkaeding/somnium/blob/HEAD/docs/SPEC.md) · [Prompt log](https://github.com/pkaeding/somnium/tree/HEAD/prompts) · [Data credits](https://github.com/pkaeding/somnium/blob/HEAD/docs/CREDITS.md) · Built with Claude Opus 5.6, per the repository history

- **[Stand Further Back](https://github.com/ukslim/stand-further-back)** — Scroll-driven explainer of telephoto perspective: 3D scenes built in metres, with live 2D diagrams, let readers separate camera distance from focal length, recreate a dolly zoom and frame a giant moon.<br>
  `three.js` `TypeScript` `Explorable explanation` · Unlicense · [Site](https://john.hartnup.uk/stand-further-back/) · [Prompt](https://github.com/ukslim/stand-further-back#the-prompt) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[YouTube to Guitar Tabs](https://github.com/Robinnnnn/yt-guitar-tabs)** — Turns solo guitar recordings into time-aligned tablature: a note detector and fretboard mapper draft it, an optional multimodal model reviews passages, and a gesture-driven player plays it back.<br>
  `Audio` `Python` `Agent Skills` · MIT · [App](https://youtubetoguitartabs.com/) · [Skill](https://github.com/Robinnnnn/yt-guitar-tabs/blob/HEAD/.agents/skills/yt-guitar-tabs/SKILL.md)

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 08 — Agent skills, tools & workflows

Editor bridges, skills and toolkits that give agents real creative-engineering capabilities.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/0x0funky/agent-sprite-forge"><img src="https://raw.githubusercontent.com/0x0funky/agent-sprite-forge/6b4e565a14712af701d94acd13cdbbeb1633d14a/src/pixel-v07/cast.gif" width="100%" alt="Image from Agent Sprite Forge" /></a><br><sub><b>Agent Sprite Forge</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/Kanji-Miyatani/code-painter"><img src="https://raw.githubusercontent.com/Kanji-Miyatani/code-painter/7be863537db1a47aaaf7aafe515ce4ad6a538eeb/examples/woodblock_moon.webp" width="100%" alt="Image from code-painter" /></a><br><sub><b>code-painter</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/samuelgursky/davinci-resolve-mcp"><img src="https://raw.githubusercontent.com/samuelgursky/davinci-resolve-mcp/0b150f773b4edbbf5e9944a76c6fc0c430107828/docs/images/control-panel/01-overview.png" width="100%" alt="Image from DaVinci Resolve MCP Server" /></a><br><sub><b>DaVinci Resolve MCP Server</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/dcc-mcp/showcase"><img src="https://dcc-mcp.github.io/showcase/docs/showcase/max-mechanical-iris-denoise/hero.jpg" width="100%" alt="Image from DCC-MCP Showcase" /></a><br><sub><b>DCC-MCP Showcase</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/JakobThiessen/FreeCad_MCP_Server"><img src="https://raw.githubusercontent.com/JakobThiessen/FreeCad_MCP_Server/d56d4cd43470abb34c1de79234a4f5773c51d6ab/docs/media/parametric-edit.gif" width="100%" alt="Image from FreeCAD MCP Server" /></a><br><sub><b>FreeCAD MCP Server</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/healkeiser/fxhoudinimcp"><img src="https://repository-images.githubusercontent.com/1164114452/a00da9a8-bbc4-4861-b32a-f19e860fc249" width="100%" alt="Image from fxhoudinimcp" /></a><br><sub><b>fxhoudinimcp</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/SarutobiSasuke8/gimp-agent-mcp"><img src="https://raw.githubusercontent.com/SarutobiSasuke8/gimp-agent-mcp/1c1ae39d7bd71655cd2ca49d6ebe3374ca3135f7/docs/gimp-demo.gif" width="100%" alt="Image from GIMP Agent MCP" /></a><br><sub><b>GIMP Agent MCP</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/aravindev/inkscape_mcp"><img src="https://raw.githubusercontent.com/aravindev/inkscape_mcp/e46e0cd23d8ceeb267448a3226bf1748eda7c618/assets/social-preview.png" width="100%" alt="Image from Inkscape MCP" /></a><br><sub><b>Inkscape MCP</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/bdhmin/interleaved-interfaces"><img src="https://raw.githubusercontent.com/bdhmin/interleaved-interfaces/ae50a532e68ab61473844586c45fa01eaeb3d476/docs/mortgage.gif" width="100%" alt="Image from Interleaved Interfaces" /></a><br><sub><b>Interleaved Interfaces</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/instruktlabs/kiln"><img src="https://raw.githubusercontent.com/instruktlabs/kiln/abc397e776836998be8747401dd9596fc2cdc548/site/src/assets/live-games/sheepdog-sim.webp" width="100%" alt="Image from Kiln" /></a><br><sub><b>Kiln</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/nurikw3/kinoform"><img src="https://raw.githubusercontent.com/nurikw3/kinoform/b3f16dc4ee7cfa9b0421030cddf33a2f4ca8fa53/docs/storyboard.png" width="100%" alt="Image from Kinoform" /></a><br><sub><b>Kinoform</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/ersingvn/ludra"><img src="https://raw.githubusercontent.com/ersingvn/ludra/2787bb9ab458e0b82291f348563fce2b6a643604/docs/media/crystal-grove.png" width="100%" alt="Image from Ludra" /></a><br><sub><b>Ludra</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/CoplayDev/unity-mcp"><img src="https://repository-images.githubusercontent.com/950564038/eca80507-594c-42f0-b5b5-c1f7443ea535" width="100%" alt="Image from MCP for Unity" /></a><br><sub><b>MCP for Unity</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/JohnnyTheTank/openscad-mcp-v2"><img src="https://raw.githubusercontent.com/JohnnyTheTank/openscad-mcp-v2/b1f0705efab650b23c9200a9f8b7a01ee5b8ea38/docs/images/knob.png" width="100%" alt="Image from OpenSCAD MCP v2" /></a><br><sub><b>OpenSCAD MCP v2</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/xikhar/pixelcore"><img src="https://raw.githubusercontent.com/xikhar/pixelcore/8c77ab403d5a7bcc9e23e34b65d0e24f82d043ac/skills/pixelcore/assets/gallery/source/cave-village-warm-windows.png" width="100%" alt="Image from pixelcore" /></a><br><sub><b>pixelcore</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/wrong-nebula/sculta"><img src="https://raw.githubusercontent.com/wrong-nebula/sculta/9a2e4cae299dc2794b34b282cd5c72e62dec73b4/assets/readme_quad_views.png" width="100%" alt="Image from Sculta" /></a><br><sub><b>Sculta</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/google/three-live"><img src="https://raw.githubusercontent.com/google/three-live/e740118d1d53d601db741f7d92b586a1de7de33d/examples/assets/slide-product-ios.gif" width="100%" alt="Image from Three-Live" /></a><br><sub><b>Three-Live</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/8beeeaaat/touchdesigner-mcp"><img src="https://raw.githubusercontent.com/8beeeaaat/touchdesigner-mcp/4a9aa4e73e0f9c39faf8398cb8cf91e2a5b0e774/assets/particle_on_youtube.png" width="100%" alt="Image from TouchDesigner MCP" /></a><br><sub><b>TouchDesigner MCP</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/simpsoka/zigzag"><img src="https://zigzag.diy/assets/zigzag-preview.jpg" width="100%" alt="Image from ZigZag" /></a><br><sub><b>ZigZag</b></sub></td>
</tr>
</table>

- **[3DCodeVerse](https://github.com/gaoypeng/3dcodeverse)** — Research plugin that has coding agents write 3D objects and scenes as code (Blender, three.js, CadQuery, GLSL, URDF), with measure-render-gate tools, a judge subagent, training data and evals.<br>
  `Agent Skills` `Blender Python` `CadQuery` · Apache-2.0 · [Site](https://3dcodeverse.com) · [Harness](https://github.com/gaoypeng/3dcodeverse/blob/HEAD/harness/README.md) · [Paper](https://arxiv.org/abs/2610.22341)

- **[Agent Sprite Forge](https://github.com/0x0funky/agent-sprite-forge)** — Agent skills for 2D game art: image models paint characters, moves and maps, then Python tools fix pixel grid, palette and timing before export to Aseprite, Godot, Tiled or LDtk.<br>
  `Agent Skills` `Sprites` `Python` · MIT · [Prompts](https://github.com/0x0funky/agent-sprite-forge/blob/HEAD/docs/prompts.md) · [Known limitations](https://github.com/0x0funky/agent-sprite-forge/blob/HEAD/docs/known-limitations.md) · Commits co-authored by Claude Opus 5.5, per the repository history

- **[awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)** — 82 agent skills for game development across twelve engines: a router detects the project's engine and version, a loop builds and playtests whole games, and skill-selection tests are published with their results.<br>
  `Agent Skills` `Game engines` `Playtesting` · Apache-2.0 · [Catalog](https://gamedev-skills.github.io/awesome-gamedev-agent-skills/) · [Router](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/router/SKILL.md) · [Game Loop](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/workflows/game-loop/SKILL.md) · [Routing tests](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/evals/GAME-LOOP.md)

- **[Blender Agent Skills](https://github.com/EL4CTEO/blender-skills)** — 28 agent skills and 45 headless Blender Python tools for modeling, materials, rigging, animation, rendering and export, each returning JSON checks, with a published with-and-without comparison.<br>
  `Blender Python` `Agent Skills` `Verification` · MIT · [Comparison](https://el4cteo.github.io/blender-skills/comparison/) · [Comparison protocol](https://github.com/EL4CTEO/blender-skills/blob/main/docs/comparison/protocol/README.md)

- **[cad (cli-cad)](https://github.com/andrewimm/cli-cad)** — Parametric CAD toolkit for coding agents: Python part scripts produce exact Open CASCADE solids with named features, measurement checks, deterministic renders, FEA, slicing and STEP/3MF export.<br>
  `Open CASCADE` `Python` `Agent Skills` · Apache-2.0 · [Skill](https://github.com/andrewimm/cli-cad/blob/HEAD/skills/cad/SKILL.md) · [Eval results](https://github.com/andrewimm/cli-cad/blob/HEAD/docs/EVAL_RESULTS.md)

- **[code-painter](https://github.com/Kanji-Miyatani/code-painter)** — Agent skill that paints watercolors, oils and woodblock prints from short Python scenes: one shared camera and sun fix perspective and shadow, then per-medium engines simulate drying pigment, bristles and carved blocks.<br>
  `Agent Skills` `Python` `Non-photorealistic rendering` · MIT · [Skill](https://github.com/Kanji-Miyatani/code-painter/blob/main/SKILL.md) · [Techniques](https://github.com/Kanji-Miyatani/code-painter/blob/main/references/techniques.md) · Commits co-authored by Claude Opus 5.6, per the repository history

- **[Comfy MCP](https://github.com/Comfy-Org/comfy-mcp)** — Official local MCP server for ComfyUI that wraps comfy-cli so agents can search templates and nodes, run workflow graphs on their own machine and fetch the outputs.<br>
  `ComfyUI` `Image generation` `MCP` · AGPL-3.0-or-later OR commercial · Some recent commits co-authored by Claude Opus 5.5, per the repository history

- **[DaVinci Resolve MCP Server](https://github.com/samuelgursky/davinci-resolve-mcp)** — MCP server over DaVinci Resolve Studio's scripting API with documented API coverage, guarded editing, grading and render helpers, offline media analysis and bundled agent skills.<br>
  `DaVinci Resolve` `MCP` `Python` · MIT · [API coverage](https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/docs/reference/api-coverage.md)

- **[DCC-MCP Showcase](https://github.com/dcc-mcp/showcase)** — Bilingual gallery of works made through DCC-MCP adapters in real creative applications, publishing reusable prompts, recorded tool evidence, native files where available and stated limits.<br>
  `MCP` `Multi-app pipeline` `Prompts` · MIT · [Gallery](https://dcc-mcp.github.io/showcase/) · [Core](https://github.com/dcc-mcp/dcc-mcp-core)

- **[FreeCAD MCP Server](https://github.com/JakobThiessen/FreeCad_MCP_Server)** — MCP server for a running FreeCAD with structured tools for sketches, parts, assemblies, drawings and exchange formats, measurement checks, undo and an optional raw Python tool.<br>
  `FreeCAD` `Parametric CAD` `MCP` · MIT · [Docs](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/HEAD/docs/USER_GUIDE.md) · [Examples](https://github.com/JakobThiessen/FreeCad_MCP_Server/tree/HEAD/demos) · Most recent commits co-authored by Claude Sonnet 5.6, per the repository history

- **[fxhoudinimcp](https://github.com/healkeiser/fxhoudinimcp)** — MCP server running inside Houdini with tools spanning SOPs, LOPs/USD, DOPs, PDG, COPs, HDAs, VEX and rendering, plus validated network building and version-matched documentation search.<br>
  `Houdini` `MCP` `USD` · MIT · [Docs](https://healkeiser.github.io/fxhoudinimcp/)

- **[Game Studio skills](https://github.com/openai/plugins/tree/main/plugins/game-studio)** — Official agent skill bundle for browser games: engine choice across Phaser, Three.js and React Three Fiber, glTF asset shipping, sprite pipelines, HUD design and browser playtesting.<br>
  `Three.js` `Phaser` `Agent Skills` · MIT per plugin manifest; no repository license · [Skills](https://github.com/openai/plugins/tree/main/plugins/game-studio/skills) · [References](https://github.com/openai/plugins/tree/main/plugins/game-studio/references)

- **[GIMP Agent MCP](https://github.com/SarutobiSasuke8/gimp-agent-mcp)** — MCP server for GIMP 3 with layered editing, grouped undo, renders, before and after comparison and pixel measurements, plus agent skills for batch jobs and sprite sheets.<br>
  `GIMP` `Image editing` `MCP` · Apache-2.0 · [Skills](https://github.com/SarutobiSasuke8/gimp-agent-mcp/tree/HEAD/skills) · [Validation](https://github.com/SarutobiSasuke8/gimp-agent-mcp/blob/HEAD/docs/VALIDATION.md) · Half of the commits co-authored by Claude Fable 5.1 and Claude Opus 5.5, per the repository history

- **[godot-mcp](https://github.com/satelliteoflove/godot-mcp)** — Godot editor add-on and MCP server built for agent self-verification: a frozen game clock with stepped time, structured runtime state digests, real input injection and scripted scenario setup.<br>
  `Godot` `MCP` `Playtesting` · MIT · [Tool docs](https://github.com/satelliteoflove/godot-mcp/tree/main/docs/tools)

- **[Inkscape MCP](https://github.com/aravindev/inkscape_mcp)** — MCP server that drives Inkscape headlessly or beside an open window: path booleans, tracing, path effects, alignment, layer export and PNG or PDF output from editable SVG.<br>
  `Inkscape` `SVG` `MCP` · MIT · [Docs](https://github.com/aravindev/inkscape_mcp/blob/HEAD/docs/USAGE.md)

- **[Interleaved Interfaces](https://github.com/bdhmin/interleaved-interfaces)** — Agent skill that answers questions with one interactive page: the model writes script-free HTML whose attributes tie values in the sentences to drawings and later text; raw replies in three formats are published.<br>
  `Agent Skills` `SVG` `Interactive explanation` · MIT · [Demo](https://bdhmin.github.io/interleaved-interfaces/) · [Skill](https://github.com/bdhmin/interleaved-interfaces/blob/HEAD/skills/interleaved-interfaces/SKILL.md) · [Prompts and raw replies](https://github.com/bdhmin/interleaved-interfaces/tree/HEAD/demo) · Some commits co-authored by Claude Opus 5.6, per the repository history

- **[KiCAD MCP Server](https://github.com/mixelpixx/KiCAD-MCP-Server)** — MCP server over KiCad that covers schematic and board editing, routing, electrical and design rule checks, renders and exports of Gerber, STEP and other fabrication files.<br>
  `KiCad` `PCB design` `MCP` · MIT · [Docs](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/HEAD/docs/INDEX.md)

- **[Kiln](https://github.com/instruktlabs/kiln)** — Procedural asset engine exposed over MCP, CLI and SDK: agents write JavaScript geometry programs, get multi-view renders and structural checks, and export parametric GLB assets.<br>
  `MCP` `Three.js` `glTF` · MIT · [Scenes](https://kilnstudio.tools/scenes/) · [Skills](https://github.com/instruktlabs/kiln/tree/main/skills)

- **[Kinoform](https://github.com/nurikw3/kinoform)** — Linter for three.js animations written by agents: it records all frames in Node, reports subjects that leave the shot, sink into objects or float, and can compute a corrected camera path.<br>
  `Three.js` `Animation linting` `MCP` · MIT · [Demo](https://nurikw3.github.io/kinoform/) · [Benchmark](https://github.com/nurikw3/kinoform/blob/main/bench/README.md) · [Scene API](https://github.com/nurikw3/kinoform/blob/main/docs/scene-api.md) · Built with Claude Opus 5.6, per the repository history

- **[Ludra](https://github.com/ersingvn/ludra)** — Game engine for coding agents: scenes are JSON, scripts TypeScript, and a deterministic headless simulation lets them play, screenshot and test a game, search for a winning route and fuzz for crashes or softlocks.<br>
  `TypeScript` `Headless playtesting` `Agent Skills` · MIT · [Skill](https://github.com/ersingvn/ludra/blob/HEAD/plugins/ludra/skills/make-games/SKILL.md) · [Example games](https://github.com/ersingvn/ludra/tree/HEAD/examples) · [Architecture](https://github.com/ersingvn/ludra/blob/HEAD/docs/ARCHITECTURE.md) · Most commits co-authored by Claude Opus 5.5, per the repository history

- **[MCP for Blender](https://github.com/ahujasid/mcp-for-blender)** — Blender add-on and MCP server that lets agents run Python in a live Blender session, capture multi-view renders to check their work, and import library or generated assets.<br>
  `Blender` `MCP` `Python` · GPL-3.0 · [Demo video](https://www.youtube.com/watch?v=DqgKuLYUv00)

- **[MCP for Unity](https://github.com/CoplayDev/unity-mcp)** — Unity Editor bridge exposing MCP tools for scenes, assets, C# scripts, tests, profiling and builds, with multi-instance routing, tool groups and Roslyn script validation.<br>
  `Unity` `C#` `MCP` · MIT · [Tool reference](https://coplaydev.github.io/unity-mcp/reference/tools) · [Paper](https://doi.org/10.1145/3757376.3771417)

- **[OpenSCAD MCP v2](https://github.com/JohnnyTheTank/openscad-mcp-v2)** — Local MCP server where agents write parametric OpenSCAD, see real renders, check the size against a printer's build volume, fix errors and export 3MF with the source kept.<br>
  `OpenSCAD` `3D printing` `MCP` · MIT · Half of the recent commits co-authored by Claude Opus 5.5, per the repository history

- **[pixelcore](https://github.com/xikhar/pixelcore)** — Agent skill with a dependency-free WebGL2 engine for pixel art: surfaces carry shape, normals and material, light is computed in 2D, and headless scripts measure each look round against the reference.<br>
  `WebGL2` `Pixel art` `Agent Skills` · MIT · [Skill](https://github.com/xikhar/pixelcore/blob/HEAD/skills/pixelcore/SKILL.md) · [Gallery notes](https://github.com/xikhar/pixelcore/blob/HEAD/skills/pixelcore/references/gallery.md)

- **[QGIS MCP](https://github.com/nkarasiak/qgis-mcp)** — QGIS plugin and MCP server that let agents manage layers, run processing algorithms, style maps, build print layouts and atlases, render the canvas and export the results.<br>
  `QGIS` `Cartography` `MCP` · GPL-2.0 · Most recent commits co-authored by Claude Opus 5.5 and 5.6, per the repository history

- **[Sculta](https://github.com/wrong-nebula/sculta)** — Headless polyhedral modeling engine in Rust and WebAssembly: agents write a compact pipe language with semantic edge selectors, inline geometric asserts and transactional rollback, through a CLI, four MCP tools or a skill.<br>
  `Rust` `CSG` `MCP` · MIT · [Skill](https://github.com/wrong-nebula/sculta/blob/HEAD/skills/sculta/SKILL.md) · [Benchmark method](https://github.com/wrong-nebula/sculta/blob/HEAD/bench/README.md)

- **[Three-Live](https://github.com/google/three-live)** — Toolkit that runs generated three.js in a sandbox, checks scenes headlessly through a CLI and MCP tools for overlaps and bounds, and exports GLB or USDZ without a GPU.<br>
  `three.js` `Verification` `MCP` · Apache-2.0 · [Skills](https://github.com/google/three-live/tree/HEAD/skills) · [Docs](https://github.com/google/three-live/tree/HEAD/docs)

- **[TouchDesigner MCP](https://github.com/8beeeaaat/touchdesigner-mcp)** — Connects agents to TouchDesigner through its WebServer DAT for node creation, parameter edits, error checks and TOP image capture, with workflow skills served over MCP.<br>
  `TouchDesigner` `MCP` `Real-time visuals` · MIT · [Demo video](https://youtu.be/V2znaqGU7f4) · [Skills](https://github.com/8beeeaaat/touchdesigner-mcp/tree/main/plugins/touchdesigner/skills)

- **[Unreal MCP in Unreal Editor](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor)** — Epic's experimental MCP server inside the Unreal Editor: C++ or Python toolsets exposed through on-demand tool search, covering actors, Blueprints, materials, PCG, Sequencer and automation tests.<br>
  `Unreal Engine` `MCP` `Official docs` · Engine documentation

- **[ZigZag](https://github.com/simpsoka/zigzag)** — Embroidery editor with a local MCP server: agents trace logos or import SVG, set stitch objects, render previews, run design checks and export machine files such as PES and DST.<br>
  `Embroidery` `SVG` `MCP` · Apache-2.0 · [Site](https://zigzag.diy) · [Agent notes](https://github.com/simpsoka/zigzag/blob/HEAD/docs/agents.md)

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 09 — Benchmarks & reproducible experiments

Same prompts across models, published outputs and a stated method for judging them.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/aryanvvemuri/cadbench"><img src="https://raw.githubusercontent.com/aryanvvemuri/cadbench/112d5b2402512ae33ed9a898277fd625f360f716/docs/useless_but_passed.png" width="100%" alt="Image from cadbench" /></a><br><sub><b>cadbench</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/dimitrismallis/CADTestBench"><img src="https://raw.githubusercontent.com/dimitrismallis/CADTestBench/a165711e35fc9f4f72e6bf50180b34c2cd2c016d/assets/CADTestBenchViewer.png" width="100%" alt="Image from CADTestBench" /></a><br><sub><b>CADTestBench</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/thesylenus/compute-belief"><img src="https://raw.githubusercontent.com/thesylenus/compute-belief/49987cd50ac00aa21c92db47a0eeea23fb2776e2/media/previews/4_bees.webp" width="100%" alt="Image from Compute Belief" /></a><br><sub><b>Compute Belief</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/DominikKozak/FPS-AnimBench"><img src="https://raw.githubusercontent.com/DominikKozak/FPS-AnimBench/3fd36d64b31c336ed7d02e04cff0363bc7b840e6/demo_viewer/share.png" width="100%" alt="Image from FPS-AnimBench" /></a><br><sub><b>FPS-AnimBench</b></sub></td>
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

- **[cadbench](https://github.com/aryanvvemuri/cadbench)** — Functional CAD tasks whose automatic checker is also put to the test: models first design honest parts, then try to pass with useless ones, and the twelve that got through are published.<br>
  `CAD benchmark` `build123d` `Adversarial evaluation` · MIT · [Demo](https://aryanvvemuri.github.io/cadbench/) · [Task prompts](https://github.com/aryanvvemuri/cadbench/tree/main/tasks) · [Write-up](https://github.com/aryanvvemuri/cadbench/blob/main/PILOT.md) · Built with Claude Opus 5.6, per the repository history

- **[CADTestBench](https://github.com/dimitrismallis/CADTestBench)** — Text-to-CAD benchmark that replaces shape-similarity metrics with executable B-rep tests per prompt, with versioned data, pinned CadQuery and published baseline generations.<br>
  `CadQuery` `B-rep` `Executable tests` · MIT · [Viewer](https://cadtestbench-viewer.vercel.app/) · [Dataset](https://huggingface.co/datasets/dimitrismallis/CADTestBench) · [Paper](https://arxiv.org/abs/2605.07807)

- **[CNC Gym](https://github.com/Helios-One-Oy/cnc-gym)** — Benchmark in which agents write G-code, setup sheets and process plans for 37 public parts on a three-axis mill, without CAM software; programs must clear a simulation before a blind judge grades them against withheld keys.<br>
  `CNC` `G-code` `Simulation gate` · MIT (code), CC BY 4.0 (tasks, data) · [Results](https://helios-one-oy.github.io/cnc-gym/) · [Brief](https://github.com/Helios-One-Oy/cnc-gym/blob/HEAD/prompts/PROGRAMMER.md)

- **[Compute Belief](https://github.com/thesylenus/compute-belief)** — Preregistered study of 300 film plans: naming a stronger graphics card, with the real machine hidden, made one model plan heavier three.js scenes on all twenty briefs; unsupported predictions are reported.<br>
  `Preregistered study` `Three.js` `Prompt effects` · MIT (code), CC BY 4.0 (data, text) · [Report](https://sylenus.com/compute-belief/) · [Protocol](https://github.com/thesylenus/compute-belief/blob/main/docs/PROTOCOL.md) · [Results](https://github.com/thesylenus/compute-belief/blob/main/docs/RESULTS.md) · Built with Claude Opus 5.6, per the repository history

- **[Farpoint](https://github.com/tachyon-beep/farpoint)** — Spaceflight simulator where language models design rockets, plan orbits, dock and rescue crews through tool calls; two of them flew 48 held-out scenarios, and every flight can be replayed from its log.<br>
  `Spaceflight simulation` `MCP` `Reproducible benchmark` · MIT · [Recorded flights](https://tachyon-beep.github.io/farpoint/) · [Results](https://github.com/tachyon-beep/farpoint/blob/HEAD/bench/results.md) · [Protocol](https://github.com/tachyon-beep/farpoint/blob/HEAD/bench/protocol.md) · Built with Claude Opus 5.6, per the author

- **[FPS-AnimBench](https://github.com/DominikKozak/FPS-AnimBench)** — Agents animate a first-person pistol rig in headless Blender over eight tasks, three kept private; an offline grader measures grip, clipping and mechanics in every frame, and blind votes decide 60 percent of the ranking.<br>
  `Blender Python` `Character animation` `Geometric grading` · MIT (code), CC BY 4.0 (rig, scenes, animations) · [Report](https://dominikkozak.github.io/FPS-AnimBench/) · [Methodology](https://github.com/DominikKozak/FPS-AnimBench/blob/HEAD/docs/METHODOLOGY.md) · [Tasks](https://github.com/DominikKozak/FPS-AnimBench/tree/HEAD/tasks)

- **[Frontier3DBench](https://github.com/Einsia/Frontier3D)** — 145 tasks scoring coding agents that script Blender objects and scenes or build interactive Unreal Engine levels, with a generation harness, judge-based evaluation and weighted scoring.<br>
  `Blender` `Unreal Engine` `Agent evaluation` · Apache-2.0 · [Site](https://lab.einsia.ai/frontier3dbench) · [Scoring](https://github.com/Einsia/Frontier3D/blob/HEAD/docs/en/scoring.md) · [Paper](https://arxiv.org/abs/2611.09017)

- **[GameDevBench](https://github.com/waynchi/gamedevbench)** — 333 Godot development tasks drawn from tutorials, covering 2D and 3D graphics, UI and gameplay, measuring agent success with and without image- and video-based visual feedback.<br>
  `Godot` `Agent evaluation` `Visual feedback` · Apache-2.0 · [Site](https://waynechi.com/gamedevbench) · [Paper](https://arxiv.org/abs/2602.11103)

- **[Hide and Seek: three AI models hide a key from each other](https://github.com/cagrikacmaz/opus-5-6-vs-gpt-6-3-astra-vs-gemini-4-neon-hide-and-seek)** — Three models each build a 3D room meant to hide a key from AI agents but not from people, then search each other's rooms; frozen briefs, event logs, reports and a referee's verdict are published.<br>
  `three.js` `Browser agents` `Human baseline` · *No license* · [Play the rooms](https://cagrikacmaz.github.io/opus-5-6-vs-gpt-6-3-astra-vs-gemini-4-neon-hide-and-seek/) · [Briefs](https://github.com/cagrikacmaz/opus-5-6-vs-gpt-6-3-astra-vs-gemini-4-neon-hide-and-seek/tree/HEAD/briefs) · [Run notes](https://github.com/cagrikacmaz/opus-5-6-vs-gpt-6-3-astra-vs-gemini-4-neon-hide-and-seek/blob/HEAD/notes.md) · Model, tool and effort stated per run

- **[How GPS Works (Hvordan GPS virker)](https://github.com/Citaborg/how-does-gps-work)** — Fifteen models build an animated Norwegian explainer about GPS from one verbatim prompt; every output ships with redacted session logs, timings, token costs and analysis.<br>
  `Three.js` `WebGL` `Same-prompt comparison` · MIT (code), CC BY 4.0 (prompt, page text) · [Results](https://www.bredland.no/gps/) · [Prompt](https://github.com/Citaborg/how-does-gps-work/blob/main/USER_PROMPTS.md) · [Session evidence](https://github.com/Citaborg/how-does-gps-work/blob/main/docs/SESSION_EVIDENCE.md)

- **[NAGI Bench](https://github.com/nagi-studio/nagi-bench)** — Fixed creative-coding tasks (voxel world, mechanical watch, shooter, physics explainer film, SVG drawing) run verbatim across model, harness and effort combinations, with blind pairwise voting.<br>
  `Three.js` `SVG` `Blind voting` · MIT · [Site](https://bench.nagi.fun/) · [Cases and prompts](https://github.com/nagi-studio/nagi-bench/blob/main/cases.json)

- **[Vibecode Benchmarks](https://senko.net/vibecode-bench/)** — Running benchmark that gives each model one fixed prompt for five single-file browser games and publishes every playable result with its source gist, harness, effort, cost and build time.<br>
  `Single-file HTML` `WebGL2` `Same-prompt comparison` · *No license* (source gists) · Model and harness labeled per result

- **[VibePrevisBench](https://github.com/vibeprevisbench/vibeprevisbench)** — 242 tasks in which agents turn scripts, photos or videos into executable Blender previs scenes; sandboxed replays are scored against hidden scene facts and by a vision-language judge.<br>
  `Blender Python` `Previs` `Agent evaluation` · Apache-2.0 · [Site](https://vibeprevisbench.github.io/) · [Dataset](https://huggingface.co/datasets/Kling-Keye/vibeprevisbench) · [Paper](https://arxiv.org/abs/2611.15789)

- **[WorldBench](https://github.com/KrishBakshi/worldbench)** — Models turn one long floating-island specification into a single Three.js file, scored on a 280-point rubric through quote-checked code judging, frame review and pixel metrics.<br>
  `Three.js` `Rubric scoring` `LLM-as-judge` · MIT · [Site](https://worldbench.krishbakshi.com) · [Prompt](https://github.com/KrishBakshi/worldbench/blob/main/prompts/prompt.md) · [Paper](https://arxiv.org/abs/2610.10622)

<p align="center"><img src="assets/branding/section-divider.svg" width="100%" alt="" /></p>

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## 10 — Selected learning resources

References that teach these techniques beyond a single model release.

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://github.com/MustBeSimo/browser-3d-lessons"><img src="https://raw.githubusercontent.com/MustBeSimo/browser-3d-lessons/7a2dc8db5a6fe8594e1163bd5f5714f5165a5ca3/demo/safari.jpg" width="100%" alt="Image from Browser 3D lessons" /></a><br><sub><b>Browser 3D lessons</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://tympanus.net/codrops/2026/12/16/3d-chess-game-threejs-webgpu/"><img src="https://raw.githubusercontent.com/banqinghe/little-kingdom-chess/1c500531c895ebdab319dca585aabe7198e53a8f/media/cover.webp" width="100%" alt="Image from Building a 3D Chess Game with Animated Characters in Three.js and WebGPU" /></a><br><sub><b>Building a 3D Chess Game with Animated Characters in Three.js and WebGPU</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/kasperzackgames/chatgpt-pixel-effects"><img src="https://raw.githubusercontent.com/kasperzackgames/chatgpt-pixel-effects/fafc131a74cfe1bdf5e37a1d6332006234424963/effects/lightning/preview.gif" width="100%" alt="Image from ChatGPT GIF to game-ready pixel art effects" /></a><br><sub><b>ChatGPT GIF to game-ready pixel art effects</b></sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://nitzan.games/blog/railway-district"><img src="https://raw.githubusercontent.com/nitzangames/railway-district/a8a9de05212d2774b342d0a1fdc8aebf29d82bcd/release/roofs.jpg" width="100%" alt="Image from Every prompt behind my photorealistic endless runner" /></a><br><sub><b>Every prompt behind my photorealistic endless runner</b></sub></td>
<td width="33%" align="center" valign="top"><a href="https://github.com/ATinyGreenCell/prompt-to-bench"><img src="https://raw.githubusercontent.com/ATinyGreenCell/prompt-to-bench/aebad375d4fe393be4c06f2e33615c9313ae43d4/figures/design_library.png" width="100%" alt="Image from Prompt to Bench" /></a><br><sub><b>Prompt to Bench</b></sub></td>
</tr>
</table>

- **[Agentic XR Development: Workflow Guide](https://educatian.github.io/agentic-xr-workflow/)** — Guide to building XR with coding agents: eleven patterns, from plan files and screenshot loops to checks on the physical headset, plus tool comparisons, case studies, failure modes and advice for reproducible research.<br>
  `WebXR` `Unity` `Workflow patterns` · *No license*

- **[AI-Assisted Vulkan Development](https://github.com/KhronosGroup/Vulkan-Tutorial/tree/main/en/AI_Assisted_Vulkan)** — Official Vulkan tutorial track on working with language models: setup and model choice, MCP servers for specification and registry data, agent-driven RenderDoc and GFXReconstruct analysis, and a capstone.<br>
  `Vulkan` `MCP` `RenderDoc` · CC-BY-SA-4.0 · [Read online](https://docs.vulkan.org/tutorial/latest/AI_Assisted_Vulkan/introduction.html)

- **[Browser 3D lessons](https://github.com/MustBeSimo/browser-3d-lessons)** — Ten failures met while building a city in three.js and WebGPU, such as walls missing only in Safari, each written as symptom, cause and remedy, with small tools, a demo and an agent-readable version.<br>
  `Three.js` `WebGPU` `Debugging` · MIT · Built with Claude and Codex, per the author

- **[Building a 3D Chess Game with Animated Characters in Three.js and WebGPU](https://tympanus.net/codrops/2026/12/16/3d-chess-game-threejs-webgpu/)** — Tutorial on a WebGPU chess game with toon outlines, a TSL grass shader, shared animation clips, choreographed captures and a worker-based opponent, including what the coding agent did, where it failed and how it was corrected.<br>
  `Three.js` `WebGPU` `Case study` · MIT (code) · [Source](https://github.com/banqinghe/little-kingdom-chess) · Built with Claude Opus 5.5 in Claude Code, per the author; characters made with Meshy, the author's employer

- **[Building vgpu, a WebGPU library designed by and for agents](https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents)** — How a WebGPU library was shaped for coding agents: shader output is read back as numbers and asserted in tests, documentation ships inside the package, and small trials measure whether agents find and follow it.<br>
  `WebGPU` `Shader testing` `Agent evaluation` · MIT (library) · [Source](https://github.com/vercel-labs/vgpu)

- **[ChatGPT GIF to game-ready pixel art effects](https://github.com/kasperzackgames/chatgpt-pixel-effects)** — Step-by-step pipeline that turns image-model GIF effects into game-ready pixel-art sprite sheets through keying, grid fitting, palette reduction and anchoring, played back in Godot 4.<br>
  `Godot` `Pixel art` `Python` · MIT · [Prompt](https://github.com/kasperzackgames/chatgpt-pixel-effects/blob/HEAD/PROMPT.md) · [Video](https://www.youtube.com/watch?v=Zu3a0PBJk_s)

- **[Every prompt behind my photorealistic endless runner](https://nitzan.games/blog/railway-district)** — Article that publishes the 24 prompts behind Railway District, an endless runner with no downloaded art, from a 1,600-word specification to single-sentence fixes, each followed by what it changed.<br>
  `Three.js` `Prompt history` `Case study` · MIT (code) · [Source](https://github.com/nitzangames/railway-district) · Built with Claude Opus 5.6 in Claude Code, per the author

- **[gpt-6-astra-blender-pelican-bicycle](https://github.com/simonw/gpt-6-astra-blender-pelican-bicycle)** — A coding agent drives a local Blender install to render a pelican on a bicycle; the full session transcript, bpy scripts, renders and an agent-written skill are published.<br>
  `Blender Python` `Transcript` `Agent Skills` · *No license* · Archived · [Transcript](https://github.com/simonw/gpt-6-astra-blender-pelican-bicycle/blob/HEAD/codex-transcript.md) · [Write-up](https://til.simonwillison.net/llms/blender-coding-agents-macos) · Built with GPT-6 Astra in Codex, per the author

- **[Letters Off an Enamel Sign: Designing the Mittel Grotesk Variable Font with an AI Agent](https://tympanus.net/codrops/2026/12/17/mittel-grotesk-variable-font/)** — Case study of a variable typeface whose key letters were drawn by hand and most of the rest by an agent: metrics kept as named tokens, full-em artboards, twelve proof rounds, and spacing and outline faults corrected.<br>
  `Type design` `Variable fonts` `MCP` · *No license* · Most glyphs drawn with Claude, per the author

- **[Prompt to Bench](https://github.com/ATinyGreenCell/prompt-to-bench)** — Living preprint, student tutorial and sixteen OpenSCAD lab tools on designing 3D-printable parts by prompt, with hidden geometric checks that score hosted models, small open-weight ones and fine-tunes on modest hardware.<br>
  `OpenSCAD` `3D printing` `Open models` · CC BY 4.0 (text), CERN-OHL-P-2.0 (designs), MIT (software) · [Paper](https://doi.org/10.5281/zenodo.23198097) · Most commits co-authored by Claude Opus 5.5, per the repository history

<p align="right"><a href="#contents">Back to contents ↑</a></p>

## Inclusion criteria

A project is listed when it meets all of these:

1. **Clear relationship to AI-assisted creative engineering:** built with AI agents or models, built for them, or evaluating what they produce.
2. **Canonical source:** the original author's repository or page, not a mirror, re-upload or catalog card.
3. **Something to learn from:** source code, prompts, transcripts, a documented workflow or a transparent method. A video alone is not enough.
4. **Honest attribution:** model claims appear only as the author makes them, and are labeled as such.
5. **Stated licensing:** open-source licenses are shown; code without a license is marked as such.
6. **Respect for rights:** nothing listed depends on redistributing someone else's assets, and fan works follow the rule described under [How to read an entry](#how-to-read-an-entry).
7. **Technical substance over reach:** popularity is never a reason to include or exclude a project.

Candidates that are promising but missing evidence are held for a later review instead of being listed. The review record, including held and rejected candidates and the reasons, is in [`research/candidates.jsonl`](research/candidates.jsonl).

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

- the brand assets in [`assets/branding/`](assets/branding/) and the badges, tiles and pictures of the website in [`assets/readme/`](assets/readme/), which remain all rights reserved by the project owner;
- the website at [syntheticcreative.dev](https://syntheticcreative.dev/en/), whose design, code and 3D pieces remain all rights reserved. The descriptions and data it shows are covered by the dedication;
- the short quotations from third-party sources kept as evidence in `research/candidates.jsonl`, which belong to their authors;
- the images of listed projects shown in this README, which are linked from each project rather than stored here and belong to their authors;
- the linked projects, each governed by its own license. Entries marked *No license* are publicly viewable but not open source; reusing them requires the author's permission.
