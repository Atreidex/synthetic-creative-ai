# Audit and verification summary

Technical audit of the first research round (2026-12-17): how candidates were found and verified, what was decided and what remains open. Every count is measured from this round's files; none is estimated.

## Method

The first research round ran on 2026-12-17 in five steps.

1. **Extraction.** Machine-readable data was preferred to HTML or long Markdown pages. The primary dataset (`flowith-ai/awesome-gpt-6.3-astra`) was parsed from `data/projects.json`: links, related links, tool lists and author notes of 3,307 works and 46 resources. The nine secondary catalogs were parsed from their READMEs and data files (JSON, YAML). GitHub repository and gist URLs were normalized (case, trailing slashes, `.git`, raw and Pages hosts, tracking parameters) and deduplicated.
2. **Metadata verification.** Every extracted repository was resolved through the GitHub GraphQL API: existence, canonical name (renames), archive and fork state, license as detected by GitHub, primary languages, last commit and top-level files.
3. **Triage.** A transparent, internal priority score ranked candidates for manual review. It counted signals of substance (seed list, code links in the primary dataset, presence in several catalogs, prompt or workflow files at the repository root, a detected license, a demo URL, commit history, a description that mentions agents or models). Popularity metrics were not collected. Explicit rules set aside general-purpose libraries, forks, empty repositories and clearly off-topic or promotional repositories, each recorded in the ledger with its reason; catalogs and lists were treated as sources, not candidates.
4. **Static review.** Each shortlisted repository was reviewed from its README and file tree, with at most two extra read-only API calls to confirm that prompt, transcript, skill or source directories exist. Reviewers wrote original descriptions, recorded where any model attribution is stated, and proposed an editorial status. Two separate discovery passes searched beyond the catalogs (graphics, games and simulation; creative-tool agents, code-driven media, benchmarks and learning resources), and every candidate they found was re-resolved through the API.
5. **Editorial curation.** Proposed statuses were reviewed against the selection criteria, duplicates and derivative works were merged, categories were balanced, and the facts shown in the README (license, archive state, canonical URL) were taken from the API rather than from reviewer notes.

No third-party code was cloned, installed or executed. Demo, documentation and paper URLs that appear in the README were checked for HTTP status only; their content was not reviewed unless the page was itself the canonical source.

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

Ledger outcomes: **10 featured, 65 accepted, 132 held, 131 rejected.**

### Published

75 resources: 10 featured and 65 in nine categories.

| Section | Entries |
|---|---:|
| Featured projects | 10 |
| Games & interactive worlds | 8 |
| Rendering, shaders & GPU engineering | 6 |
| Procedural generation & simulations | 6 |
| Blender, 3D modeling & reconstruction | 7 |
| Code-driven film, animation & audio | 9 |
| Creative applications & experimental interfaces | 4 |
| Agent skills, tools & workflows | 12 |
| Benchmarks & reproducible experiments | 10 |
| Selected learning resources | 3 |

- Relationship to AI: 31 agent tooling, 27 built with agents, 10 benchmarks, 6 with partially documented AI involvement, 1 general tool.
- First discovery route: 26 from the secondary catalogs, 23 from the seed list, 23 from the discovery passes, 3 from the primary dataset.
- All 75 were inspected at the source (VERIFIED SOURCE). None has been reproduced.
- Featured entries need a declared license; for that reason Vibecode Benchmarks, whose results are unlicensed gists, is listed under benchmarks.
- Of the 46 seed repositories: 4 featured, 18 accepted, 15 held, 9 rejected. The 3 seed gists were merged into the Vibecode Benchmarks entry.

### Duplicates and derivative work

- 5,326 repository link occurrences across the catalogs collapsed to 656 unique references; 14 renamed repositories were resolved to their canonical names.
- Merged: five gists into Vibecode Benchmarks (the three seed gists and two found through a catalog), and a media-only mirror into its source project (`lemomo-ai/lemo-opuscar-films` into `lemomo-ai/lemo-opuscar`). These six records carry `duplicate_of`.
- Rejected as derivative or superseded: a plugin that only repackages Remotion's listed skills, a full-screen embed of another author's hosted game, two copies of platform-hosted entries without their comparative context, an unofficial Unreal MCP server superseded by Epic's built-in one, Roblox's archived reference server superseded by the MCP server built into Roblox Studio, and a narrower Godot MCP server.
- Same-author or same-publisher clusters were reduced to one or two entries (for example Flowith showcases, StarKnightt's world-taste showcases, gokayfem's tools). GLSL Studies includes the 347 Shader Skills showcases; its entry says so.

### Held and rejected

- **Held (132):** 56 by reviewers for missing evidence (no source, AI involvement not stated in the repository, very early work, rights questions such as redistributed game files or franchise characters), and 76 strong candidates held back by the editorial cut so that the first release stays selective, usually one representative per technique. Every held record states its reason; they are the first queue for the next round.
- **Rejected (131):** 55 after individual review (off-topic, thin one-shot output, promotional funnels, licensing that excludes reuse, superseded tools), 30 references that did not resolve, 19 general-purpose libraries, 11 off-topic or promotional repositories set aside by explicit rules, 8 forks, 2 empty repositories and 6 duplicates.

## Rights and licensing

Published entries by license, as detected by GitHub: MIT 43, Apache-2.0 11, AGPL-3.0 5, GPL-3.0 3, GPL-2.0 1, CC-BY-SA-4.0 1, not classifiable by GitHub (NOASSERTION) 2, none declared 9.

- The two NOASSERTION entries carry standard licenses that GitHub cannot classify, and the README spells them out: vork is `MIT OR Apache-2.0`, and How GPS Works is MIT with third-party notices.
- The nine entries without a declared license are marked *No license* in the README (the Unreal MCP documentation and the Game Studio plugin carry more precise labels). They are publicly viewable, not open source.
- Split or inconsistent licensing noted in the ledger: World of Oldcraft (MIT code, CC BY 4.0 art); LangCore Live2D Studio (AGPL-3.0 code, CC BY-NC-ND character art); Scene2Sim (README badge says Apache-2.0, while its license file and provenance notes say MIT); the Game Studio plugin (MIT declared in its manifest, no repository license detected).
- Copyleft entries (AGPL-3.0, GPL-3.0, GPL-2.0) carry obligations for anyone who reuses their code.
- Fan works set in someone else's fictional world are listed only when they use their own code and assets or follow the rights holder's published fan-work guidelines, and they are labeled *Unofficial fan work*. Two published entries carry the label (Asia One, Gensokyo 3D); a fan game that reuses a franchise's characters without a stated permission is held for a rights review.
- Nothing from third parties is redistributed here: no code, images or videos. The README only links; the ledger keeps short quotations as evidence. The only images in the repository are the owner's brand assets.

### License of this repository

`LICENSE` contains CC0 1.0 Universal, and the README's License section scopes it to the original material: the curated index, the descriptions and the research records.

- **Why CC0:** the content is facts plus short original descriptions; CC0 removes every barrier to reusing the list or the ledger (for example in other datasets or tools), and it matches the primary dataset, which is also CC0.
- **What it does not cover:** the brand assets in `assets/branding/` (all rights reserved by the project owner, stated in the README and in `assets/branding/README.md`), the third-party quotations kept as evidence in the ledger, the project images linked from the README, and the linked projects. CC0 states that it does not affect trademark or patent rights (section 4(a)).
- **Implications:** anyone may copy, adapt and redistribute the original material, commercially and without attribution; the dedication cannot be withdrawn once published. If attribution should be required, CC-BY-4.0 is the alternative.

## Images

- Reviewed on 2026-12-21. For each published project with a declared license, candidate images were taken from what its author published: images in the project README, the repository's custom social preview, or the `og:image` of its project page. One image per project was chosen by eye; the 9 published projects without a declared license get none.
- 48 of the 75 entries show an image (8 of the 10 featured projects). The other 27: 9 have no declared license, 11 publish no suitable image, 2 offer only files over about 8 MB, 4 offer only images whose file path names an AI model or vendor, and 1 sits in a section with fewer than three images, where no gallery is shown.
- Images are linked, never copied into this repository. Repository files are pinned to a commit; social previews, uploaded attachments and project-page images use the author's URL and can change. The ledger records each one in `image_url`.

## Attribution

- In the README, 29 entries carry a build attribution marked *per the author*, 4 cite commit metadata or project documentation (*per the repository history* or *per the repository docs*), 4 record models per run, result or scene, and 1 notes an agent workflow without a named model. 37 entries carry no attribution note, mostly tools and benchmarks.
- In the ledger, 47 published records have an author-reported model attribution. The 10 not shown in the README name models that a tool uses at runtime or that a benchmark evaluates, which are not build claims.
- Attributions found only in third-party catalogs are not repeated in the README; the ledger marks them UNVERIFIED.

## Verification limitations

- Static inspection only. No project was built or run, so no entry is REPRODUCED.
- Model attributions are the authors' statements, or commit metadata, and were not independently confirmed.
- Social-media posts were not fetched; claims that exist only there are treated as unverified.
- Link checks cover HTTP status, not content: all 269 unique README links were checked on 2026-12-17 and every GitHub repository resolved. Three URLs refused the automated check (`adam.new/cadam` 403, `ocean-noniv.vercel.app` 429, `doi.org/10.1145/3757376.3771417` 403); the first two then loaded normally in a browser, and the DOI resolves to the ACM Digital Library, which shows a bot check to automated clients.
- Two canonical sources are web pages rather than repositories (Vibecode Benchmarks, Epic's Unreal MCP documentation) and can change without version history.
- Some non-GitHub pages found during discovery (vendor documentation, papers) were read through search summaries; entries that rely on them cite only what could be confirmed.
- `blender.org` refused automated access, so the official Blender Lab MCP server is held rather than listed.
- The round is a snapshot of 2026-12-17. 342 lower-ranked candidates were not individually reviewed, and good projects may be among them.
- An earlier research document referenced in the project brief was not available for this round.

## Known issues

1. GameCraft-Bench reports two different top scores (README text versus its results table); held.
2. Scene2Sim's license badge contradicts its license file; listed with the license GitHub detects.
3. The official Blender Lab MCP server could not be verified automatically; held.
4. Epic's account of shipping Unreal Engine 5.9 for the web with an agent swarm could not be read in full; held.
5. The ACM DOI link resolves, but the publisher blocks automated clients; confirm the landing page by hand.
6. Next round: the 76 editorially held candidates, the 342 unreviewed candidates and the 43 unmined indexes listed in [`SOURCES.md`](SOURCES.md).
