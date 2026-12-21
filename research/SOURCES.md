# Sources

Sources inspected during the first research round, on 2026-12-17. Repository facts (existence, canonical name, archive state, license, last commit) come from the GitHub API; content was read statically and nothing was executed. The route by which each candidate was found is recorded in the `discovered_via` field of [`candidates.jsonl`](candidates.jsonl).

## Seed research document

An earlier research document referenced in the project brief, and any preliminary README, were not available for this round. Their contents were not reconstructed: the round relied on the repositories named in the brief and on its own discovery passes. If the document becomes available, compare its themes (small prototypes and gists; medium-scale 3D, shaders, WebGPU and Blender rigging; large procedural worlds and native engines; infrastructure, MCP and agent skills; reproducible 3D benchmarks; large collections) against the ledger.

## Primary dataset

| Source | License | Last commit | Read | Extracted |
|---|---|---|---|---|
| [flowith-ai/awesome-gpt-6.3-astra](https://github.com/flowith-ai/awesome-gpt-6.3-astra) | CC0-1.0 | 2026-12-14 | `data/projects.json` (3,307 works, 46 resources, 12 categories), `data/cases.jsonl` (2,896 records), `data/resources.jsonl` (46 records), `INSIGHTS.md`, `RESOURCES.md`, `cases/rebuild.md`, `skills/gpt-6-3-astra-cases/` (a skill and 25 recipes) | 62 unique GitHub repositories (76 link occurrences); no gists |

Most of the catalog's works are social-media posts. By its own count, 364 of 2,896 works come with something to start from and 25 with the author's code. It was used as a discovery index and was not imported.

## Secondary catalogs

| Catalog | License | Last commit | Files read | Repository references extracted |
|---|---|---|---|---:|
| [JackChen-me/awesome-gpt-6.3-astra-blender](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender) | CC0-1.0 | 2026-12-17 | `README.md` | 0 |
| [gdfsdjj145/awesome-gpt-6.3-astra-games](https://github.com/gdfsdjj145/awesome-gpt-6.3-astra-games) | MIT | 2026-12-17 | `CONTRIBUTING.md`, `README.md` | 2 |
| [carpentry-liu/awesome-astra-3d](https://github.com/carpentry-liu/awesome-astra-3d) | NOASSERTION | 2026-12-17 | `AGENTS.md`, `CATALOG.md`, `DESIGN.md`, `README.en.md`, `README.md`, `START_HERE.md`, `UPDATES.md`, `data/cases.json`, `data/catalog-index.json`, `data/demo-audit.json`, `data/link-audit.json`, `data/research.json`, `data/topics.json`, `data/videos.json`, `docs/archive/unlisted-cases-2026-09-25.json`, `public/cases.json`, `scripts/config/oxfmt.json`, `scripts/config/oxlint.json` | 366 |
| [BeatAPI/awesome-3d-prompts](https://github.com/BeatAPI/awesome-3d-prompts) | MIT | 2026-12-17 | `CONTRIBUTING.md`, `README.md`, `RIGHTS.md`, `data/gpt-6-3-astra-3d.json`, `data/interactive-3d.json`, `data/multimodel-3d.json`, `data/prompts.json` | 20 |
| [TripoGrowthLab/awesome-astra-prompts](https://github.com/TripoGrowthLab/awesome-astra-prompts) | NOASSERTION | 2026-12-16 | `CONTRIBUTING.md`, `README.md`, `RIGHTS.md` | 8 |
| [dataelement/awesome-6.3astra](https://github.com/dataelement/awesome-6.3astra) | none declared | 2026-12-16 | `README.md` | 10 |
| [momozi1996/awesome-gpt-6.3-astra-games](https://github.com/momozi1996/awesome-gpt-6.3-astra-games) | MIT | 2026-12-17 | `01-GPT-6.3-Astra-游戏链接.md`, `02-GPT-6.3-Astra-提示词.md`, `CONTRIBUTING.md`, `README-EN.md`, `README-JP.md`, `README-KR.md`, `README.md`, `games.yaml` | 32 (+1 gist) |
| [liyupi/awesome-vibe-coding-websites](https://github.com/liyupi/awesome-vibe-coding-websites) | NOASSERTION | 2026-12-17 | `README.md`, `data/models.json`, `data/templates.json` | 1 |
| [theolundqvist/frontier-games](https://github.com/theolundqvist/frontier-games) | none declared | 2026-12-14 | `README.md`, `api/docker-compose.yml`, `data/catalog.yaml`, `data/games.yaml`, `data/ratings.yaml`, `data/videos.yaml`, `discover/seen.yaml` | 146 (+2 gists) |

## Seed repositories

All seed repositories resolved through the GitHub API on 2026-12-17; none had been renamed or deleted.

| Repository | Seed group | State | License | Outcome |
|---|---|---|---|---|
| [lovisdotio/cloud-lab](https://github.com/lovisdotio/cloud-lab) | rendering | active, last commit 2026-12-14 | MIT | Hold |
| [petergpt/cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) | rendering | active, last commit 2026-12-12 | MIT | Accepted |
| [octopus7/rustlab](https://github.com/octopus7/rustlab) | rendering | active, last commit 2026-12-14 | MIT | Hold |
| [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills) | rendering | active, last commit 2026-12-14 | MIT | Featured |
| [gokayfem/glsl-studies](https://github.com/gokayfem/glsl-studies) | rendering | active, last commit 2026-12-14 | MIT | Accepted |
| [voyager-so/vork](https://github.com/voyager-so/vork) | rendering | active, last commit 2026-12-17 | NOASSERTION | Accepted |
| [az9713/gpt-6-astra-builds](https://github.com/az9713/gpt-6-astra-builds) | rendering | active, last commit 2026-10-01 | none declared | Hold |
| [skibitsky/normal-service](https://github.com/skibitsky/normal-service) | games | active, last commit 2026-12-12 | none declared | Accepted |
| [emollick/mossmere](https://github.com/emollick/mossmere) | games | active, last commit 2026-12-11 | MIT | Hold |
| [NineTigers/quiet-forge-codex-astra](https://github.com/NineTigers/quiet-forge-codex-astra) | games | archived, last commit 2026-11-11 | MIT | Hold |
| [hammadshakeelai/tidal-rush](https://github.com/hammadshakeelai/tidal-rush) | games | active, last commit 2026-09-15 | none declared | Rejected |
| [wustep/instruments](https://github.com/wustep/instruments) | games | active, last commit 2026-12-12 | MIT | Featured |
| [simonw/battledrones](https://github.com/simonw/battledrones) | games | active, last commit 2026-10-24 | Apache-2.0 | Featured |
| [sepehr071/interstellar-tars](https://github.com/sepehr071/interstellar-tars) | games | active, last commit 2026-12-13 | OFL-1.1 | Rejected |
| [Chaotic-Pendulum/Gensokyo-3D](https://github.com/Chaotic-Pendulum/Gensokyo-3D) | games | active, last commit 2026-12-16 | MIT | Accepted |
| [simonw/gpt-6-astra-blender-pelican-bicycle](https://github.com/simonw/gpt-6-astra-blender-pelican-bicycle) | blender | archived, last commit 2026-09-05 | none declared | Accepted |
| [gokayfem/image-to-sculpt](https://github.com/gokayfem/image-to-sculpt) | blender | active, last commit 2026-12-06 | MIT | Hold |
| [CharlieDreemur/Anyone3D](https://github.com/CharlieDreemur/Anyone3D) | blender | active, last commit 2026-12-16 | MIT | Hold |
| [KevinXu02/aha-3d](https://github.com/KevinXu02/aha-3d) | blender | active, last commit 2026-12-17 | Apache-2.0 | Accepted |
| [flowith-ai/OpenShanshui](https://github.com/flowith-ai/OpenShanshui) | blender | active, last commit 2026-12-11 | MIT | Accepted |
| [Ivan666jjj/yuanmingyuan-restoration](https://github.com/Ivan666jjj/yuanmingyuan-restoration) | blender | active, last commit 2026-12-17 | MIT | Accepted |
| [sansynx/elloracaves](https://github.com/sansynx/elloracaves) | blender | active, last commit 2026-12-12 | none declared | Hold |
| [Misakago/langcore-live2d-studio](https://github.com/Misakago/langcore-live2d-studio) | blender | active, last commit 2026-12-17 | AGPL-3.0 | Accepted |
| [simonw/zero-likes](https://github.com/simonw/zero-likes) | film | active, last commit 2026-12-12 | none declared | Accepted |
| [flowith-ai/anno-7777](https://github.com/flowith-ai/anno-7777) | film | active, last commit 2026-12-14 | NOASSERTION | Hold |
| [flowith-ai/product-launch-film](https://github.com/flowith-ai/product-launch-film) | film | active, last commit 2026-12-08 | MIT | Hold |
| [flowith-ai/remake-everything](https://github.com/flowith-ai/remake-everything) | film | active, last commit 2026-12-14 | MIT | Accepted |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | film | active, last commit 2026-12-17 | Apache-2.0 | Accepted |
| [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) | film | active, last commit 2026-12-13 | MIT | Featured |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | film | active, last commit 2026-12-17 | AGPL-3.0 | Accepted |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | agent-tools | active, last commit 2026-12-16 | GPL-3.0 | Accepted |
| [Tripo-Developer/Tripo-Studio-MCP](https://github.com/Tripo-Developer/Tripo-Studio-MCP) | agent-tools | active, last commit 2026-12-17 | none declared | Rejected |
| [gokayfem/reference-to-game](https://github.com/gokayfem/reference-to-game) | agent-tools | active, last commit 2026-11-22 | MIT | Hold |
| [kogekiplay/paseo-team-manager](https://github.com/kogekiplay/paseo-team-manager) | agent-tools | active, last commit 2026-12-16 | MIT | Rejected |
| [jvogan/a-fable-of-codexes](https://github.com/jvogan/a-fable-of-codexes) | agent-tools | active, last commit 2026-12-11 | MIT | Rejected |
| [lbc9168/antigravity-codex-worker](https://github.com/lbc9168/antigravity-codex-worker) | agent-tools | active, last commit 2026-12-13 | MIT | Rejected |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | agent-tools | active, last commit 2026-12-14 | none declared | Accepted |
| [codex-yolo/codex-yolo](https://github.com/codex-yolo/codex-yolo) | agent-tools | active, last commit 2026-12-15 | MIT | Rejected |
| [RezAIT00/agent-demos](https://github.com/RezAIT00/agent-demos) | benchmarks | active, last commit 2026-12-17 | none declared | Accepted |
| [Barty-Bart/gpt-6.3-astra-vs-fable-5.2-vs-gemini-4-neon](https://github.com/Barty-Bart/gpt-6.3-astra-vs-fable-5.2-vs-gemini-4-neon) | benchmarks | active, last commit 2026-12-12 | none declared | Hold |
| [nagi-studio/nagi-bench](https://github.com/nagi-studio/nagi-bench) | benchmarks | active, last commit 2026-12-15 | MIT | Accepted |
| [tanghui315/fable5-game-all](https://github.com/tanghui315/fable5-game-all) | benchmarks | active, last commit 2026-12-17 | none declared | Hold |
| [zhikunqingtao/zhikuncode](https://github.com/zhikunqingtao/zhikuncode) | benchmarks | active, last commit 2026-12-13 | MIT | Rejected |
| [petergpt/3d-prompt-collection](https://github.com/petergpt/3d-prompt-collection) | benchmarks | active, last commit 2026-07-02 | none declared | Hold |
| [eval-forge/threejs-astra-6](https://github.com/eval-forge/threejs-astra-6) | benchmarks | active, last commit 2026-09-30 | MIT | Rejected |
| [adukhan98/aetheria-mac](https://github.com/adukhan98/aetheria-mac) | creative-apps | active, last commit 2026-12-11 | none declared | Hold |

## Seed gists

| Gist | Author's description | Outcome |
|---|---|---|
| [senko/939fd397…](https://gist.github.com/senko/939fd39747ad130dbae32633ef11479b) | Flying simulator by GPT-6.3 Astra | Merged into [Vibecode Benchmarks](https://senko.net/vibecode-bench/) |
| [senko/a5197e42…](https://gist.github.com/senko/a5197e42c5e47d58ddbca824b013139d) | RTS game by GPT-6.3 Astra | Merged into Vibecode Benchmarks |
| [senko/4ff35618…](https://gist.github.com/senko/4ff35618fcd26b84fa1ae656a1b7096d) | Minecraft clone by GPT-6.3 Astra | Merged into Vibecode Benchmarks |

The three gists are dependency-free, single-file results of the same benchmark (the voxel game, for example, is raw WebGL2 with no libraries). The benchmark page publishes the fixed prompts and every model's result, so the index lists it once instead of three isolated outputs. Two more gists by the same author, found through `theolundqvist/frontier-games`, are results of the same benchmark and were merged the same way.

## Discovery beyond the catalogs

Two separate search passes looked for work the catalogs do not cover: one for graphics, games and simulation, one for creative-tool integrations, code-driven media, benchmarks and learning resources. They used web search, GitHub repository search and direct lookups, and recorded 70 candidates (65 GitHub repositories and 5 web pages). Every repository was resolved again through the GitHub API before review, and none was already among the catalog candidates. Outcomes: 1 featured, 22 accepted, 27 held, 20 rejected.

## Renamed repositories

Catalog links that GitHub redirects to a new name. The ledger uses the canonical name.

| Linked as | Canonical name |
|---|---|
| kaomei/explainer-video | [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) |
| nayuengin/nano-banana-parallax-demo-astra | [nayuengin/mosslight](https://github.com/nayuengin/mosslight) |
| nayuengin/astra63-showcase | [nayuengin/playground](https://github.com/nayuengin/playground) |
| Roboparty/gpt-6-astra-real2sim-workflow | [Roboparty/Scene2Sim](https://github.com/Roboparty/Scene2Sim) |
| matthew-kissinger/kiln | [instruktlabs/kiln](https://github.com/instruktlabs/kiln) |
| cheercheung/awesome-gpt-6-2-astra-guide-and-use-cases | [cheercheung/awesome-gpt-6-3-astra-guide-and-use-cases](https://github.com/cheercheung/awesome-gpt-6-3-astra-guide-and-use-cases) |
| eymndev/klein-bottle-gpt6-astra-max | [eymnyld/klein-bottle-gpt6-astra-max](https://github.com/eymnyld/klein-bottle-gpt6-astra-max) |
| EvoLinkAI/awesome-gpt-image-2-prompts | [Evolink-AI/awesome-gpt-image-2-API-Prompts](https://github.com/Evolink-AI/awesome-gpt-image-2-API-Prompts) |
| maxsilvaweb/supercar-threejs-astra-configurator | [maxsilvaweb/supercar-threejs-astro-configurator](https://github.com/maxsilvaweb/supercar-threejs-astro-configurator) |
| Bloody-Regina/f1-race-director | [BloodyReginaa/f1-race-director](https://github.com/BloodyReginaa/f1-race-director) |
| hussnainahmedd/astra-3d-car-game-v2 | [hussnainahmedd/roadshift](https://github.com/hussnainahmedd/roadshift) |
| hussnainahmedd/astra-3d-car-game | [hussnainahmedd/drivehorizon](https://github.com/hussnainahmedd/drivehorizon) |
| helenhshim/runway-apt-sim | [helenhshim/genai-eval](https://github.com/helenhshim/genai-eval) |
| tayttm/race-jimothy | [rayttm/race-jimothy](https://github.com/rayttm/race-jimothy) |

## References that did not resolve

Extracted from catalog links but not resolvable as repositories through the GitHub API on 2026-12-17. Several are GitHub Pages paths rather than repositories. This is not proof that the work is gone.

`AgentsLoop/awesome-gpt-astra-games`, `Fazmin/explorable`, `SquirrelyShane/Living-Galaxy`, `andyyuyc/WorldGen_Unity`, `anteloc/index-samples.html`, `arwinai/cad-eval-set`, `billyhetech/awesome-gpt6-astra-videos`, `blenderworld/data`, `blenderworld/media`, `buicongnguyen/3d_astra`, `cpldcpu/PicoDemos`, `daiwk/3d-architectures`, `hmldns/icrafty`, `itsleon21/historical-flight`, `jargs92/gpt-6-astra-test`, `kamng0222/aircraft-systems-atlas`, `kevinxu02/real2sim-indoor-site`, `lakeczar/subnautica-clone`, `linuskon/earthworks-rts`, `momozi1996/ai-games`, `pedroaugustonyo/gargantua`, `qduoduo-hwh/gptblender_demo`, `real2gym/assets`, `siwo55/dragon-sail-opus`, `surefirev2/ai-blender-workflow`, `vibeprevisbench/assets`, `vibeprevisbench/data`, `yzh119/about`, `yzh119/images`, `yzh119/zh`

## Other indexes found but not mined

The links of the sources above point to 43 further catalogs and lists, for example collections centred on other model releases or on image and video prompts. They were not mined in this round; they are the natural starting point for the next one:

`AI-Terrarium/awesome-gpt-6.2`, `ailingqu/awesome-ai-gif-prompts`, `BeatAPI/awesome-ai-games`, `BeatAPI/awesome-gemini-4-krypton-videos`, `BeatAPI/awesome-gpt-6-3-astra-prompts`, `BeatAPI/awesome-midjourney-v9-prompts`, `BeatAPI/awesome-minimax-h3-prompts`, `BeatAPI/awesome-muse-video-2-prompts`, `BeatAPI/awesome-nano-banana-3-prompts`, `BeatAPI/awesome-opus-5-6-videos`, `BeatAPI/awesome-seedance-2-5-prompts`, `BeatAPI/awesome-seedance-2-6-prompts`, `BubbleBrainBB/awesome-fable-5.2`, `cheercheung/awesome-gpt-6-3-astra-guide-and-use-cases`, `coolbat/awesome-gpt-6-3-astra`, `coolbat/awesome-opus-5.5-usecase`, `dataelement/awesome-gpt-6.3-astra`, `Evolink-AI/awesome-gpt-image-2-6-prompts-and-api`, `Evolink-AI/awesome-gpt-image-2-API-Prompts`, `evorjh/awesome-games-made-with-ai`, `fengyiqicoder/awesome-fable-5.2`, `Frank-ZY-Dou/awesome-ai-3d-modeling-robotics`, `freestylefly/awesome-gpt-image-2`, `gamingnews5/awesome-gpt-astra-games`, `gdfsdjj145/awesome-game-skill`, `GPTProto/awesome-gpt-image-2.6-gif`, `hideewsj-maker/awesome-fable-5-2-videos`, `jiachengliu12345/awesome-code-native-3d`, `liang8989/awesome-fable5-2-videos`, `magiccreator-ai/awesome-gpt-6-astra`, `MartinDelophy/awesome-gpt-6-astra`, `mofa-si/awesome-fable-5-2-videos`, `OpenVGLab/awesome-opus5.5-frontend-showcases`, `rita112025-cpu/gpt6-astra-prompts`, `sandbase-lab/awesome-fable-5-2`, `sandbase-lab/awesome-gpt-6-2-astra`, `sindresorhus/awesome`, `TripoGrowthLab/awesome-3d-prompts`, `TripoGrowthLab/awesome-opus-5-5-prompts`, `VibeClip/awesome-fable-5-2-videos`, `xianyu110/awesome-gpt-images-2.6`, `ygx2378/awesome-fable-5-2-games`, `yihui-dev/awesome-gpt-astra-6-3`
