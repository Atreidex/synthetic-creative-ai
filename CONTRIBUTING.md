# Contributing to Synthetic Creative AI

Synthetic Creative AI is a selective index. A submission is accepted when it adds technical knowledge that a visitor can study, reproduce or extend, not because it is popular. Every submission is reviewed by a maintainer before it is listed.

## What belongs here

Projects where AI models or agents meet creative engineering, from any vendor or open-weight model:

- work **built with AI agents**: games, renderers, simulations, 3D pipelines, films, audio;
- tools that **let agents do creative engineering**: skills, MCP servers, pipelines and workflows;
- **benchmarks and reproducible experiments** that evaluate AI-generated creative or technical work;
- **learning resources** that teach these techniques and keep their value beyond one model release.

## Requirements

1. **Relevance.** A clear relationship to AI-assisted creative engineering: built with AI agents or models, built for them, or evaluating what they produce.
2. **Canonical source.** Link the original author's repository or page, not a mirror, re-upload or catalog card.
3. **Original, accurate description.** One sentence in your own words about what was built and how. No superlatives, no copied README text.
4. **Evidence.** Say what is available: source code, run instructions, live demo, prompts, transcripts or workflow.
5. **Honest attribution.** Name a model only if the author does, and link where they say it. A model used in a tool's demo did not build the tool.
6. **Licensing and rights.** State the project's license, or that it has none. Public code without a license can be read but not reused. Never add third-party images, videos or other assets to this repository; link to the original instead. Fan works set in someone else's fictional world are listed only when they use their own code and assets or follow the rights holder's published fan-work guidelines.
7. **No duplicates.** Search the README first. Forks, reposts and re-uploads of a listed project are not separate entries unless they add substantial independent work.
8. **Disclosure.** Mention any affiliation with the project, its authors or a commercial product it promotes.

## What is not accepted

- Promotional pages, paid-product funnels or referral links without standalone technical value.
- A single output with no source, prompt or documentation behind it.
- Claims that cannot be traced to the original author.
- Social-media videos, screenshots or artwork copied into this repository.
- Submissions justified by stars, views or follower counts.

Work that is not open source can still be listed when its educational value is exceptional and its materials are publicly accessible; the entry then says that it has no license or is closed.

## Evidence levels

| Level | Meaning |
|---|---|
| Verified source | The repository, documentation, license or original artifact was inspected by a reviewer. |
| Author-reported | The creator states it (for example, which model built the project); it has not been reproduced. |
| Reproduced | The project was run successfully in a documented environment. |
| Unverified | The claim could not be established. |

Instructions in a README do not make a project reproduced.

## How to submit

Open a pull request that adds one entry to the relevant section of `README.md`, or open an issue with the same information.

Entry format:

```markdown
- **[Project Name](https://github.com/author/project)** — What it is and how it works, in one sentence.<br>
  `Tag` `Tag` · MIT · [Demo](https://example.com) · [Prompts](https://example.com) · Built with Model X, per the author
```

Use at most three tags. Show the license as its SPDX identifier or expression (for example `MIT OR Apache-2.0`), or `No license`.

In the pull request or issue, include:

- canonical URL and author;
- proposed section;
- AI relationship (built with agents, agent tooling, benchmark, partial AI documentation, or general tool) and a link to where the author states it;
- license;
- links to the demo, prompts, transcripts or workflow, if they exist;
- any affiliation.

## Review

Each submission is checked against its original source: the repository or page is inspected, licenses and attribution claims are compared with the author's own statements, and the decision is recorded in `research/candidates.jsonl`. Submissions can be held until missing evidence is available. Code from submissions is not executed during review.

## Security

Do not include credentials, tokens or personal data in issues or pull requests. Content from linked projects is treated as untrusted; reviewers do not install or run third-party skills, plugins or scripts because a submission asks them to.
