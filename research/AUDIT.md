# Audit and verification summary

Technical audit of the two research rounds (2026-12-17 and 2026-12-22), the updates of 2026-12-26 and 2026-12-30 and two additions between them: how candidates were found and verified, what was decided and what remains open. Every count is measured from the files of each pass; none is estimated.

## Method

### First round

The first research round ran on 2026-12-17 in five steps.

1. **Extraction.** Machine-readable data was preferred to HTML or long Markdown pages. The primary dataset (`flowith-ai/awesome-gpt-6.3-astra`) was parsed from `data/projects.json`: links, related links, tool lists and author notes of 3,307 works and 46 resources. The nine secondary catalogs were parsed from their READMEs and data files (JSON, YAML). GitHub repository and gist URLs were normalized (case, trailing slashes, `.git`, raw and Pages hosts, tracking parameters) and deduplicated.
2. **Metadata verification.** Every extracted repository was resolved through the GitHub GraphQL API: existence, canonical name (renames), archive and fork state, license as detected by GitHub, primary languages, last commit and top-level files.
3. **Triage.** A transparent, internal priority score ranked candidates for manual review. It counted signals of substance (seed list, code links in the primary dataset, presence in several catalogs, prompt or workflow files at the repository root, a detected license, a demo URL, commit history, a description that mentions agents or models). Popularity metrics were not collected. Explicit rules set aside general-purpose libraries, forks, empty repositories and clearly off-topic or promotional repositories, each recorded in the ledger with its reason; catalogs and lists were treated as sources, not candidates.
4. **Static review.** Each shortlisted repository was reviewed from its README and file tree, with at most two extra read-only API calls to confirm that prompt, transcript, skill or source directories exist. Reviewers wrote original descriptions, recorded where any model attribution is stated, and proposed an editorial status. Two separate discovery passes searched beyond the catalogs (graphics, games and simulation; creative-tool agents, code-driven media, benchmarks and learning resources), and every candidate they found was re-resolved through the API.
5. **Editorial curation.** Proposed statuses were reviewed against the selection criteria, duplicates and derivative works were merged, categories were balanced, and the facts shown in the README (license, archive state, canonical URL) were taken from the API rather than from reviewer notes.

No third-party code was cloned, installed or executed. Demo, documentation and paper URLs that appear in the README were checked for HTTP status only; their content was not reviewed unless the page was itself the canonical source.

### Second round

The second round ran on 2026-12-22 and looked for work published since the first one, most of it part of the wave that followed a model release on 2026-12-21.

1. **Discovery.** GitHub repository search (2,667 unique repositories that name the models released that day), commit search (743 repositories; a sample of 28 creative terms, not a census), 21 catalogs dedicated to that release and 33 earlier ones. 5,476 unique repositories were resolved through the GitHub API; 126 references did not resolve.
2. **Triage.** 661 candidates were neither in the ledger nor catalogs, and 600 passed a threshold of substance signals. Popularity metrics were not collected. Two recall checks added 29 and 66 repositories that the filter, built around English keywords, had dropped.
3. **Static review.** 799 unique projects were reviewed from their README, file tree and, for the serious ones, source and documentation. Nothing was cloned, installed or executed.
4. **Editorial cut.** Reviewers proposed 130 additions; the 25 published on 2026-12-22 are recorded in the ledger. Four more were published on 2026-12-28, as described below. The other records of this round (held, rejected and pending) have not been merged into it yet.
5. **Verification.** License files, canonical names, links, figures quoted in the descriptions and wording overlap with the original texts were checked by script against the sources.

### Update of 2026-12-26

A smaller pass looked only at work published since the second round.

1. **Discovery.** GitHub repository search by creation day, from 2026-12-23 to 2026-12-26 (3,611 unique repositories that name the same models), and the repositories cited by six catalogs of that release. 4,245 unique repositories were resolved through the GitHub API; 18 references did not resolve.
2. **Filter.** A script set aside repositories already reviewed, off-topic, promotional, older without a mention of the release, forked or nearly empty, and ranked the remaining 836 by signals of substance. Popularity metrics were not collected.
3. **Static review.** 48 projects were read, chosen for how much they differ from the listed entries: README, file tree, license and, for the serious ones, design and test documents. Nothing was cloned, installed or executed.
4. **Editorial cut.** 17 met the criteria and the 11 published on 2026-12-26 are recorded in the ledger. The other records of this update have not been merged into it yet.
5. **Re-check.** The 96 GitHub repositories already listed were resolved again: none had been renamed, removed or newly archived. Three entries were corrected: ffmpeg-skill had been rewritten, which broke a link and its image; FPS-AnimBench had changed its method and the license of its assets; and How GPS Works had grown from thirteen to fifteen models.

### Addition of 2026-12-27

One project, Agent Sprite Forge, was suggested by the maintainer and reviewed on its own: README, file tree, license, tool reference, prompts, known limitations, third-party notices and commit history. Nothing was cloned, installed or executed.

### Addition of 2026-12-28

Three projects from a list of eight supplied by the maintainer: Ludra, Bang Motion and ForgeAX Engine. Two of the eight were already listed (vork and HyperFrames), and the other three were not added: Remotion and Motion Canvas are general-purpose libraries, and OpenMotion was read only in part. The three were reviewed from their README, file tree, license, skill files, commit history and selected source files or asset notices. Nothing was cloned, installed or executed.

The same day, four projects chosen as featured in the second round were published: Bike Lisbon, The Antikythera mechanism, Cab 9 Chase and Ye Olde Transformer. They had been read on 2026-12-22, when three of them were a day old or less, and were kept back to see whether they lasted. Before publishing, their existence, license, links and the figures in each description were checked again.

One more project, Bloodshot, was suggested by the maintainer and reviewed on its own that day: README, file tree, license, third-party notices, agent rules, changelogs, recent commits, the list of example films and part of its skill file. Nothing was cloned, installed or executed.

Humanoit, also suggested by the maintainer that day, was reviewed from its README, file tree, license and asset notices, agent rules, setup and MCP guides, recent commits and part of its MCP skill file. Nothing was cloned, installed or built; its hosted editor was opened once in a browser, as described below.

The last one suggested that day, awesome-gamedev-agent-skills, was reviewed from its README, file tree, license and notice, changelog, contribution rules, version page, published test results, recent commits and part of its main skill. Nothing was cloned, installed or executed.

### Demos opened in a browser

Of the 171 published entries, 122 record a demo address. They were sorted by reading link labels and descriptions, and the 27 added on 2026-12-30 also by opening them: 65 lead to something to play or operate in the page, 9 to a video, 8 to a download and 40 to another web page, such as a gallery, a report or a project site. With the maintainer's permission, the 65 were each opened, without signing in or playing through: 41 on 2026-12-27; on 2026-12-28, those of Bike Lisbon, The Antikythera mechanism, Ye Olde Transformer and Humanoit, where a new project was also created to see the character load; and 20 on 2026-12-30. The browser was a desktop Chromium running on integrated graphics; its version was not recorded on the first two days and was 156 on the third. Of the 65, 62 loaded. Three could not be confirmed: the page of Atlantis opened, but its city lost the graphics device twice on integrated graphics; LAAS (ExpoRush) showed its menu behind an error caused by the test browser, which blocks service workers; and Jetpack City opened, but its city did not load, with a message that the free map service might be busy, and a second attempt was stopped because the page overloaded the computer.

Four of the 20 opened on 2026-12-30 need a note. For Farpoint and How the Bay Works, whose pages are lists, one recorded flight and one of the six games were opened. For Daedala, a toolkit, the demo opened was Gather, a finished work made with it. SnowBench reached its start screen, where a button asks visitors to follow its author on X before playing; that was not done.

The 65: AI Rally Cars in CadQuery; ANA; Atlantis; Babbage's Difference Engine No. 2; Backroad Rally; Barro; Battle Drones; Bike Lisbon; By Taking Away; CADAM; cadbench; Calibre 5.6; CityMaker; Daedala; Driftwing; Echo Beam; Every Color Overboard; Every prompt behind my photorealistic endless runner; Exhibit; Farpoint; garment-workshop; Hide and Seek; Hit Me; How the Bay Works; Human Lab; Humanoit; Imago; INSTAR; Instruments; Interleaved Interfaces; Jetpack City; Kinoform; La Tour Eiffel (IFC); LAAS (ExpoRush); Lamplit; LangCore Live2D Studio; Last Light Arcade; llm-knight-test; long-exposure; Murmuration Simulator; Nobody; Normal Service; Nothing but NAND; Off at Ten; OpenEngineering; OpenShanshui; Pangea Radio; Quake-SRP; rreusser.github.io notebooks; Sedon; SnowBench; Somnium; Stand Further Back; SUPRA; The Antikythera mechanism; The County; The Desert on a Drum; The Rain Knows; TreeGen Studio; Unrung; Web Ocean; World Orogen; Ye Olde Transformer; YouTube to Guitar Tabs; 天宫 · The Celestial Palace.

Of the 40 other web pages, the 35 recorded before 2026-12-30 were not opened, and some may also be interactive, such as those of ForgeAX Engine, AHA-3D, Codex and Blender, Scene2Sim and CADTestBench. That of Vibecode Benchmarks publishes playable browser games, as its entry says.

This says that a demo starts, not that its author's claims hold. Nothing was installed or built, and no entry is marked REPRODUCED.

### Correction of 2026-12-29

Sculta moved from GPL-3.0-or-later to MIT on 2026-12-28, with version 0.6.0; releases published before that stay under the GPL. Its description, links and image were checked again and did not need changes.

### Update of 2026-12-30

The largest pass since the first round. It also closed a gap: the second round and the update of 2026-12-26 had searched only for work that names the models released on 2026-12-21.

1. **Discovery.** Four GitHub searches: repositories created from 2026-12-27 to 2026-12-30 that name those models; repositories created from 2026-12-17 to 2026-12-30 that name other models or coding agents together with a creative term; agent tools for 94 creative programs and media, updated since September; and prompt collections, read as sources. 15,481 unique repositories were resolved through the GitHub API.
2. **Filter.** A script set aside what had been reviewed before, forks, copies of another repository, off-topic and promotional work, and ranked the rest by signals of substance: 1,507 projects and 5,379 tools. Popularity metrics were not collected.
3. **Static review.** 220 projects and learning resources and 74 tools were read in part, mostly their README, license, file tree and commit history, and compared with the listed entries. Nothing was cloned, installed or executed. The demos of the entries that were published were opened later that day, as described above.
4. **Editorial cut.** 71 met the criteria. The 44 with the highest priority were published, plus six that had been waiting since 2026-12-26. One of the 44, Three-Live, had been held in the first round. The other records of this update have not been merged into the ledger yet.
5. **Verification.** Before publishing, the 50 were checked again by script: existence, canonical name, license, links, figures quoted in each description and wording shared with the original texts. Attributions that rest on commit metadata were counted over the last 100 commits of each repository.
6. **Re-check.** The 118 GitHub repositories already listed were resolved again: none had been renamed, removed or archived. One entry was corrected: Remotion Agent Skills, listed without a license, added the Remotion License on 2026-12-30.

## Evidence levels

| Level | Use in this repository |
|---|---|
| VERIFIED SOURCE | The repository or page was inspected (README, file tree, license). Used for every reviewed record. |
| AUTHOR-REPORTED | A claim made by the creator, typically which model or agent built the project. Shown in the README as "per the author". |
| REPRODUCED | The project was run in a documented environment. **No record has this level yet.** |
| UNVERIFIED | The claim or the resource could not be established (for example, a model attribution found only in a third-party catalog, or a link that did not resolve). |

The ledger keeps these separate: `verification_status` describes the inspection of the source, `attribution_level` describes the model claim, and `reproduction_status` is `NOT REPRODUCED` for every record.

## Ledger schema

`research/candidates.jsonl` holds one JSON object per line with these keys, in this order: `id`, `name`, `canonical_url`, `author`, `category`, `technologies`, `description`, `ai_relationship`, `model_attribution`, `attribution_evidence`, `attribution_level`, `source_available`, `license`, `archived`, `demo_url`, `image_url`, `prompt_url`, `workflow_url`, `original_post_url`, `discovered_via`, `verification_status`, `reproduction_status`, `editorial_status`, `editorial_notes`, `duplicate_of`, `verified_at`.

- `category`: `games-worlds`, `rendering-gpu`, `procedural-simulation`, `blender-3d`, `film-animation-audio`, `creative-apps`, `agent-tools`, `benchmarks`, `learning` (null for records rejected at triage).
- `ai_relationship`: `built-with-agents`, `agent-tooling`, `partial-ai-documentation`, `benchmark`, `general-tool`.
- `editorial_status`: `FEATURED`, `ACCEPTED`, `HOLD`, `REJECTED`. FEATURED records appear only in the Featured section of the README, and their `description` is the longer featured text.
- `license`: the SPDX identifier detected by GitHub, `NOASSERTION` (a license file GitHub could not classify), or null (none declared). The README may spell out a license that GitHub cannot classify, such as a dual license.
- Unknown values are `null`. The file was validated for required keys, allowed values, unique ids and URLs, HTTPS links without tracking parameters, and description length (about 30 words; up to 60 for featured entries).

## Results

First round:

| Stage | Count |
|---|---:|
| Repository references in the primary dataset | 62 unique (76 link occurrences) |
| Repository references in the nine secondary catalogs | 572 unique (5,250 link occurrences) |
| Seeds named in the brief | 46 repositories and 3 gists, plus 10 catalogs |
| Unique repository references after normalization and deduplication | 656 |
| Not resolvable through the GitHub API | 30 |
| Resolved through the GitHub API | 626 (14 of them renamed, 4 archived) |
| … catalogs named in the brief (sources) | 10 |
| … further catalogs and lists among the references (sources, not mined) | 43 |
| … set aside at triage by explicit rules | 40: 11 off-topic or promotional, 19 general-purpose libraries, 8 forks, 2 empty |
| … shortlisted and reviewed individually | 191 |
| … below the triage threshold, not individually reviewed | 342 |
| Found by the discovery passes beyond the catalogs | 70 (65 repositories, 5 web pages) |
| Added during review (benchmark page behind the seed gists, related gists) | 7 |
| **Records in the ledger** | **338** |

The 626 resolved repositories add up as 10 + 43 + 40 + 191 + 342. The ledger holds every individually reviewed candidate (191 + 70 + 7), every rule-based rejection (40) and every reference that did not resolve (30).

Ledger outcomes after the first round: 10 featured, 65 accepted, 132 held, 131 rejected.

After the second round, with 25 additions, one entry delisted and one submission held: 364 records, of which 10 featured, 89 accepted, 134 held and 131 rejected.

After the update of 2026-12-26, with 11 additions: 375 records, of which 10 featured, 100 accepted, 134 held and 131 rejected.

After the addition of 2026-12-27: 376 records, of which 10 featured, 101 accepted, 134 held and 131 rejected.

After the additions of 2026-12-28, with 6 projects and 4 featured ones: 386 records, of which 14 featured, 107 accepted, 134 held and 131 rejected.

After the update of 2026-12-30, with 50 projects, one of them already in the ledger: **435 records: 14 featured, 157 accepted, 133 held, 131 rejected.**

### Published

171 resources: 14 featured and 157 in nine categories.

| Section | Entries |
|---|---:|
| Featured projects | 14 |
| Games & interactive worlds | 19 |
| Rendering, shaders & GPU engineering | 17 |
| Procedural generation & simulations | 14 |
| Blender, 3D modeling & reconstruction | 17 |
| Code-driven film, animation & audio | 22 |
| Creative applications & experimental interfaces | 12 |
| Agent skills, tools & workflows | 30 |
| Benchmarks & reproducible experiments | 16 |
| Selected learning resources | 10 |

- Relationship to AI: 81 built with agents, 65 agent tooling, 17 benchmarks, 6 with partially documented AI involvement, 2 general tools.
- First discovery route: 25 from the secondary catalogs, 23 from the seed list, 23 from the discovery passes and 3 from the primary dataset of the first round; 20 from GitHub search, 5 from catalogs and 4 from web search or links in other candidates in the second; 11 from GitHub search in the update of 2026-12-26; 45 from GitHub search, 3 from web search and 1 linked from another candidate in the update of 2026-12-30, which also published 1 held since the first round; and 7 suggested by the maintainer.
- All 171 were inspected at the source (VERIFIED SOURCE). None has been reproduced.
- Featured entries need a declared license; for that reason Vibecode Benchmarks, whose results are unlicensed gists, is listed under benchmarks.
- Of the 46 seed repositories: 4 featured, 18 accepted, 15 held, 9 rejected. The 3 seed gists were merged into the Vibecode Benchmarks entry.

### Duplicates and derivative work

First round:

- 5,326 repository link occurrences across the catalogs collapsed to 656 unique references; 14 renamed repositories were resolved to their canonical names.
- Merged: five gists into Vibecode Benchmarks (the three seed gists and two found through a catalog), and a media-only mirror into its source project (`lemomo-ai/lemo-opuscar-films` into `lemomo-ai/lemo-opuscar`). These six records carry `duplicate_of`.
- Rejected as derivative or superseded: a plugin that only repackages Remotion's listed skills, a full-screen embed of another author's hosted game, two copies of platform-hosted entries without their comparative context, an unofficial Unreal MCP server superseded by Epic's built-in one, Roblox's archived reference server superseded by the MCP server built into Roblox Studio, and a narrower Godot MCP server.
- Same-author or same-publisher clusters were reduced to one or two entries (for example Flowith showcases, StarKnightt's world-taste showcases, gokayfem's tools). GLSL Studies includes the 347 Shader Skills showcases; its entry says so.

### Held and rejected

- **Held (133):** 56 by reviewers for missing evidence (no source, AI involvement not stated in the repository, very early work, rights questions such as redistributed game files or franchise characters), and 75 strong candidates held back by the editorial cut so that the first release stays selective, usually one representative per technique. One more, Ebru, was published in the first round and delisted on 2026-12-22 because its repository, demo and prompt file return HTTP 404. Another, OrkasVideoStudio, was submitted in issue 1 and overlaps with three listed entries. Every held record states its reason; they are the first queue for the next round.
- **Rejected (131):** 55 after individual review (off-topic, thin one-shot output, promotional funnels, licensing that excludes reuse, superseded tools), 30 references that did not resolve, 19 general-purpose libraries, 11 off-topic or promotional repositories set aside by explicit rules, 8 forks, 2 empty repositories and 6 duplicates.

## Rights and licensing

Published entries by license, as detected by GitHub: MIT 111, Apache-2.0 24, AGPL-3.0 6, GPL-3.0 4, Unlicense 4, GPL-2.0 2, MPL-2.0 1, CC-BY-SA-4.0 1, not classifiable by GitHub (NOASSERTION) 6, none declared 12. The Codrops chess tutorial, the Railway District article and the vgpu article are counted by the license of their code repositories.

- Five of the six NOASSERTION entries carry standard licenses that GitHub cannot classify, and the README spells them out: vork is `MIT OR Apache-2.0`, How GPS Works is MIT with a CC BY 4.0 prompt and page text, SuperForge GT is Zlib with CC0-1.0 documentation, Comfy MCP offers AGPL-3.0-or-later or a commercial license, and Prompt to Bench combines CC BY 4.0 text, CERN-OHL-P-2.0 designs and MIT software. The sixth, Remotion Agent Skills, has its own license: free for individuals and small companies, paid for larger ones, so it is source-available rather than open source.
- The 12 entries without a declared license are marked *No license* in the README (the Unreal MCP documentation and the Game Studio plugin carry more precise labels). They are publicly viewable, not open source.
- Split or inconsistent licensing noted in the ledger: World of Oldcraft (MIT code, CC BY 4.0 art); Bike Lisbon (MIT code, ODbL-1.0 map tables, CC BY 4.0 heights); The Antikythera mechanism (MIT code, CC BY 4.0 film, CAD files, pictures and text); LangCore Live2D Studio (AGPL-3.0 code, CC BY-NC-ND character art); Scene2Sim (README badge says Apache-2.0, while its license file and provenance notes say MIT); the Game Studio plugin (MIT declared in its manifest, no repository license detected); SUPRA (MIT code, generated assets under the terms of the models that made them); By Taking Away (Apache-2.0 code, tools and shapes, with the essay text and title picture all rights reserved); 天宫 (Apache-2.0, with CC BY 4.0 samples in its score); the Codrops chess tutorial (MIT code, article without an open license); Lamplit (GPL-3.0 chip and finished scenes, MIT scene maker and kit); Babbage's Difference Engine No. 2 (MIT code, CC BY-NC-SA 4.0 models, traced shapes and notes); Imago (MIT code, CC BY-NC 4.0 assets); ForgeAX Engine (Apache-2.0 code, with sample assets under other terms: cloud textures that its notice keeps under the Unreal Engine EULA, a character model marked for personal use only, and water images whose redistribution permission its attribution file calls unverified; the npm package 0.7.2 lists none of them); Humanoit (MIT code and three skin maps, with MetaHuman data under the publisher's terms and other models, data, artwork and media outside the license); Compute Belief (MIT code, CC BY 4.0 data and text); Nobody designed this animal (MIT code and genomes; film, images and sound outside the license); FPS-AnimBench (MIT code, CC BY 4.0 rig, scenes and animations since its version 0.2, CC0-1.0 before); SnowBench (MIT code, CC BY 4.0 content); CNC Gym (MIT code, CC BY 4.0 tasks and data); ESPgotchi (Apache-2.0 code, CC BY-NC-SA 4.0 dog, films and sounds); Every Color Overboard (MIT code, CC BY 4.0 media); Citywerk (MIT code, ODbL-1.0 map data); maquette (MIT kit, with its sample characters, drawings and films excluded); How the Bay Works (MIT, with separate licenses for the art of each game).
- Copyleft entries (AGPL-3.0, GPL-3.0, GPL-2.0, and MPL-2.0 file by file) carry obligations for anyone who reuses their code.
- Fan works set in someone else's fictional world are listed only when they use their own code and assets or follow the rights holder's published fan-work guidelines, and they are labeled *Unofficial fan work*. Two published entries carry the label (Asia One, Gensokyo 3D); a fan game that reuses a franchise's characters without a stated permission is held for a rights review.
- Nothing from third parties is redistributed here: no code, images or videos. The README only links; the ledger keeps short quotations as evidence. The only images in the repository are the owner's: the brand assets, and the badges, tiles and captures of the website that the README shows, which leave out the images of listed projects.

### License of this repository

`LICENSE` contains CC0 1.0 Universal, and the README's License section scopes it to the original material: the curated index, the descriptions and the research records.

- **Why CC0:** the content is facts plus short original descriptions; CC0 removes every barrier to reusing the list or the ledger (for example in other datasets or tools), and it matches the primary dataset, which is also CC0.
- **What it does not cover:** the brand assets in `assets/branding/` (all rights reserved by the project owner, stated in the README and in `assets/branding/README.md`), the badges, tiles and captures in `assets/readme/` (all rights reserved, stated in the README), the design, code and 3D pieces of the website at syntheticcreative.dev (all rights reserved; the descriptions and data it shows are covered), the third-party quotations kept as evidence in the ledger, the project images linked from the README, and the linked projects. CC0 states that it does not affect trademark or patent rights (section 4(a)).
- **Implications:** anyone may copy, adapt and redistribute the original material, commercially and without attribution; the dedication cannot be withdrawn once published. If attribution should be required, CC-BY-4.0 is the alternative.

## Images

- Reviewed on 2026-12-21, on 2026-12-22 for the second round, on 2026-12-26 and 2026-12-30 for the updates and on 2026-12-27 and 2026-12-28 for the additions between them. For each published project with a declared license, candidate images were taken from what its author published: images in the project README, the repository's custom social preview, or the `og:image` of its project page. One image per project was chosen by eye; the 12 published projects without a declared license get none.
- 123 of the 171 entries show an image (12 of the 14 featured projects). The other 48: 12 have no declared license, 22 publish no suitable image, 2 offer only files over about 8 MB, 5 offer only images whose file path names an AI model or vendor, 4 offer only images that display a model name, and 3 leave their images outside their license. The learning section reached three images on 2026-12-30 and shows a gallery since then.
- Images are linked, never copied into this repository. Repository files are pinned to a commit; social previews, uploaded attachments and project-page images use the author's URL and can change. The ledger records each one in `image_url`.

## Attribution

- In the README, 81 entries carry an attribution marked *per the author*, 29 cite only commit metadata or project documentation (*per the repository history* or *per the repository docs*), 5 record models per run, result or scene, and 1 notes an agent workflow without a named model. 55 entries carry no attribution note, mostly tools and benchmarks.
- In the ledger, 127 published records have an author-reported model attribution. Of the 12 not shown in the README, 11 name models that a tool uses at runtime or that a benchmark evaluates, which are not build claims, and one (Inkscape MCP) has a co-author trailer on only a tenth of its last 100 commits.
- Attributions found only in third-party catalogs are not repeated in the README; the ledger marks them UNVERIFIED.
- When a project was published before the release of the model version it names, the entry follows the author's own statement and never the commit trailers, which can show another version. Where two statements disagree (天宫: README against commit trailers; Ye Olde Transformer: the author's article against early commit trailers; bide: README against the author's launch post), the ledger records the conflict. The entry follows the README, except for Ye Olde Transformer, whose README names no version: there it follows the article.

## Verification limitations

- Static inspection, plus opening 65 interactive demos in a browser. No project was built or run from its source, so no entry is REPRODUCED.
- Model attributions are the authors' statements, or commit metadata, and were not independently confirmed.
- Social-media posts were not fetched; claims that exist only there are treated as unverified.
- Link checks cover HTTP status, not content: all 269 unique README links were checked on 2026-12-17 and every GitHub repository resolved. All 93 links of the entries added in the second round returned HTTP 200 on 2026-12-22, and so did the 52 links of the 11 entries added on 2026-12-26, the 4 links of the entry added on 2026-12-27, the 47 links of the 10 entries added on 2026-12-28 and the 166 links and images of the 50 entries added on 2026-12-30. In the first round, three URLs refused the automated check (`adam.new/cadam` 403, `ocean-noniv.vercel.app` 429, `doi.org/10.1145/3757376.3771417` 403); the first two then loaded normally in a browser, and the DOI resolves to the ACM Digital Library, which shows a bot check to automated clients.
- Seven canonical sources are web pages rather than repositories (Vibecode Benchmarks, Epic's Unreal MCP documentation, two Codrops articles, the Railway District article, the vgpu article and the guide to agentic XR development) and can change without version history. The four added on 2026-12-30 were read through an automated text extract.
- Some non-GitHub pages found during discovery (vendor documentation, papers) were read through search summaries; entries that rely on them cite only what could be confirmed.
- `blender.org` refused automated access, so the official Blender Lab MCP server is held rather than listed.
- 789 candidates that passed the filter of the update of 2026-12-26 were not individually reviewed. Of those that passed the filter of 2026-12-30, 1,319 projects and most of the 5,379 tools were not opened.
- The first round is a snapshot of 2026-12-17. 342 lower-ranked candidates were not individually reviewed, and good projects may be among them.
- The second round is a snapshot of 2026-12-22: 17 of its 25 entries point to repositories created on or after 2026-12-21, so licenses, links and names should be checked again soon. Ebru, verified on 2026-12-17, stopped resolving within five days. The 11 repositories added on 2026-12-26 were less than a week old, and 31 of the 50 entries added on 2026-12-30 point to repositories created on or after 2026-12-17.
- An earlier research document referenced in the project brief was not available for this round.

## Known issues

1. GameCraft-Bench reports two different top scores (README text versus its results table); held.
2. Scene2Sim's license badge contradicts its license file; listed with the license GitHub detects.
3. The official Blender Lab MCP server could not be verified automatically; held.
4. Epic's account of shipping Unreal Engine 5.9 for the web with an agent swarm could not be read in full; held.
5. The ACM DOI link resolves, but the publisher blocks automated clients; confirm the landing page by hand.
6. Still open from the first round: the 75 editorially held candidates, the 342 unreviewed candidates and the indexes listed in [`SOURCES.md`](SOURCES.md), which the second round read only to find new repositories.
7. The records still held, rejected or pending from the second round and from the updates of 2026-12-26 and 2026-12-30 are not in the ledger yet.
