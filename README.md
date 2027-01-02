<div align="center">

# Yasser Ameur

**I build systems from the ground up: a photo network, a coding agent, a search engine, an event broker.**<br>
Computer science at EPFL. Living in Lausanne.

[Website](https://yasserameur.me/) · [LinkedIn](https://linkedin.com/in/yasser-ameur) · [Email](mailto:yasserameur.dev@gmail.com)

</div>

## Newest: Instagrust

<a href="https://github.com/Yasser-Ameur/Instagrust"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Instagrust/main/docs/media/hero-dark@2x.webp"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Instagrust/main/docs/media/hero-light@2x.webp"><img src="https://raw.githubusercontent.com/Yasser-Ameur/Instagrust/main/docs/media/hero-dark@2x.webp" alt="Instagrust on a desktop and two phones: the home feed, a reel and the chat inbox" width="100%"></picture></a>

**[Instagrust](https://github.com/Yasser-Ameur/Instagrust)** · Rust, Svelte, PostgreSQL<br>
A photo and video network you host yourself: posts, Reels, stories, notes and disappearing photos, chat that is end to end encrypted with MLS, and a feed you can switch between Ranked and Newest first. One Rust binary serves it, and 2,145 Rust tests pass on Linux in its CI.

## More projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/Omnix"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Omnix/main/assets/readme/hero-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Omnix/main/assets/readme/hero-light.png"><img src="https://raw.githubusercontent.com/Yasser-Ameur/Omnix/main/assets/readme/hero-dark.png" alt="The Omnix desktop app after a finished turn: the prompt, the approvals given and the diffs to two files" width="100%"></picture></a>

**[Omnix](https://github.com/Yasser-Ameur/Omnix)** · Rust<br>
A coding agent you run on your own machine, with your own API keys or local models. A rate limited model hands the turn to the next one in your route, every run can be replayed offline, and commands run in an OS sandbox.

</td>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/Omnix-Bots"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Omnix-Bots/main/assets/readme/hero-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Omnix-Bots/main/assets/readme/hero-light.png"><img src="https://raw.githubusercontent.com/Yasser-Ameur/Omnix-Bots/main/assets/readme/hero-dark.png" alt="Omnix with the Bots tab: a roster of named bots, one bot chat open and its weekday routine" width="100%"></picture></a>

**[Omnix Bots](https://github.com/Yasser-Ameur/Omnix-Bots)** · Rust<br>
Turns Claude Code agent files into named bots with their own chats, group rooms and scheduled routines. Mentions, passes and a budget of rounds decide who speaks next, not a model.

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/minigoogle"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/minigoogle/master/assets/hero-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/minigoogle/master/assets/hero-light.png"><img src="https://raw.githubusercontent.com/Yasser-Ameur/minigoogle/master/assets/hero-dark.png" alt="MiniGoogle results page for the query http caching semantics" width="100%"></picture></a>

**[MiniGoogle](https://github.com/Yasser-Ameur/minigoogle)** · Java<br>
A search engine from crawler to cluster, with no Lucene or Elasticsearch. Hybrid ranking beats its own BM25 by 49.4% NDCG@10 on the full TREC-COVID corpus (171,332 documents, 50 queries).

</td>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/pulse"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/pulse/master/assets/bench-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/pulse/master/assets/bench-light.png"><img src="https://raw.githubusercontent.com/Yasser-Ameur/pulse/master/assets/bench-dark.png" alt="Bar chart of publish throughput, Pulse against NATS JetStream at concurrency 1, 8 and 32" width="100%"></picture></a>

**[Pulse](https://github.com/Yasser-Ameur/pulse)** · Go<br>
A single node event broker with a durable checksummed log. With fsync on every batch it reached 235 to 282 messages per second against 266 to 356 for NATS JetStream, in one run on one machine.

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/flow-os"><img src="https://raw.githubusercontent.com/Yasser-Ameur/flow-os/main/docs/assets/hero-dark.png" alt="The FlowOS workflow editor with a six node order gate graph" width="100%"></a>

**[FlowOS](https://github.com/Yasser-Ameur/flow-os)** · Python<br>
Workflow automation that checkpoints each batch, so a run can be resumed where it stopped. Its tests kill Redis and PostgreSQL mid run: a stock Redis loses about a third of acknowledged jobs, the configured one loses none.

</td>
<td width="50%" valign="top">
<a href="https://github.com/Project-Nexus-YR/XYZZY"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Nexus-YR/XYZZY/main/site/assets/screenshot-hero-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Nexus-YR/XYZZY/main/site/assets/screenshot-hero-light.png"><img src="https://raw.githubusercontent.com/Project-Nexus-YR/XYZZY/main/site/assets/screenshot-hero-dark.png" alt="An XYZZY workspace channel where a team weighs payment providers with two AI agents" width="100%"></picture></a>

**[XYZZY](https://github.com/Project-Nexus-YR/XYZZY)** · [live demo](https://xyzzy.yasserameur-dev.workers.dev/)<br>
A workspace where a team makes a technical decision with AI agents and keeps the record. Reloading a 600 message room went from 610 read cursor requests to fewer than 10.

</td>
</tr>
</table>

Also: [Reach](https://github.com/Yasser-Ameur/reach), which lets an AI agent drive one Windows app at a time under per app grants; [NEXUS](https://github.com/Project-Nexus-YR/NEXUS), [Atlas](https://github.com/Project-Nexus-YR/Atlas), [NotiFly](https://github.com/Yasser-Ameur/notifly) and [myAI](https://github.com/Yasser-Ameur/myAI).

## Open source

I read library code until something does not add up, reproduce it, and send a small fix with a test.

A few of the fixes:

- **[MarkItDown](https://github.com/microsoft/markitdown/pull/2837)**: on Windows, an ExifTool installed in System32 was found and then discarded, so image and audio metadata was silently dropped, because the trusted folder check compared paths by exact letter case.
- **[anyio](https://github.com/agronholm/anyio/pull/1316)**: a temporary directory cleaned up from a cancelled task stayed on disk, because the hand off to a worker thread checked for cancellation first.
- **[Pydantic Logfire](https://github.com/pydantic/logfire/pull/2944)**: two agent conversations running on one event loop lost a tool span or attached it to the other conversation, because their hooks looked up one shared state.
- **[Tortoise ORM](https://github.com/tortoise/tortoise-orm/pull/2423)**: with time zone support on, a datetime built from a Unix timestamp was stored off by the gap between the server's time zone and the configured one.
- **[Pillow](https://github.com/python-pillow/Pillow/pull/10677)**: an animated WebP lost a frame's duration after seeking away and back.
- **[Flame](https://github.com/flame-engine/flame/pull/4254)**: a hitbox removed in the same tick it moved kept colliding, because the QuadTree put it back.

<!-- merged:start -->
**122 pull requests merged into 39 projects**, counted from GitHub every day. The 10 largest:

| Project | Stars | Merged |
|---|--:|--:|
| [microsoft/markitdown](https://github.com/microsoft/markitdown/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 206.1k | 1 |
| [backstage/backstage](https://github.com/backstage/backstage/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 35.2k | 1 |
| [openai/openai-python](https://github.com/openai/openai-python/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 32.5k | 1 |
| [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 19.5k | 1 |
| [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 16.1k | 1 |
| [pyodide/pyodide](https://github.com/pyodide/pyodide/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 15k | 5 |
| [jackc/pgx](https://github.com/jackc/pgx/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 14.6k | 1 |
| [python-pillow/Pillow](https://github.com/python-pillow/Pillow/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 14.2k | 5 |
| [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 13k | 7 |
| [cfug/dio](https://github.com/cfug/dio/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 12.8k | 1 |

<details><summary>29 more projects</summary>

| Project | Stars | Merged |
|---|--:|--:|
| [flame-engine/flame](https://github.com/flame-engine/flame/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 10.9k | 19 |
| [pydantic/logfire](https://github.com/pydantic/logfire/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 4.6k | 12 |
| [msgspec/msgspec](https://github.com/msgspec/msgspec/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 4.3k | 10 |
| [thu-ml/tianshou](https://github.com/thu-ml/tianshou/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 11.2k | 5 |
| [simolus3/drift](https://github.com/simolus3/drift/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 3.3k | 5 |
| [agronholm/anyio](https://github.com/agronholm/anyio/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 2.6k | 4 |
| [BrianPugh/cyclopts](https://github.com/BrianPugh/cyclopts/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 1.3k | 4 |
| [Farama-Foundation/MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 1.2k | 4 |
| [Farama-Foundation/Shimmy](https://github.com/Farama-Foundation/Shimmy/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 883 | 4 |
| [imaNNeo/fl_chart](https://github.com/imaNNeo/fl_chart/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 7.6k | 3 |
| [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 3.6k | 3 |
| [rust-lang/libc](https://github.com/rust-lang/libc/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 2.7k | 3 |
| [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 12.5k | 2 |
| [felangel/bloc](https://github.com/felangel/bloc/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 12.5k | 2 |
| [tortoise/tortoise-orm](https://github.com/tortoise/tortoise-orm/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 5.7k | 2 |
| [Farama-Foundation/Minigrid](https://github.com/Farama-Foundation/Minigrid/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 2.6k | 2 |
| [aio-libs/yarl](https://github.com/aio-libs/yarl/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 1.5k | 2 |
| [statsmodels/statsmodels](https://github.com/statsmodels/statsmodels/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 11.9k | 1 |
| [sktime/sktime](https://github.com/sktime/sktime/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 10.2k | 1 |
| [rrousselGit/riverpod](https://github.com/rrousselGit/riverpod/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 7.4k | 1 |
| [cockroachdb/pebble](https://github.com/cockroachdb/pebble/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 6.2k | 1 |
| [agronholm/typeguard](https://github.com/agronholm/typeguard/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 1.8k | 1 |
| [Farama-Foundation/Minari](https://github.com/Farama-Foundation/Minari/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 1.7k | 1 |
| [python-poetry/poetry-core](https://github.com/python-poetry/poetry-core/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 483 | 1 |
| [sktime/skpro](https://github.com/sktime/skpro/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 351 | 1 |
| [simolus3/sqlite3.dart](https://github.com/simolus3/sqlite3.dart/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 303 | 1 |
| [maplibre/maplibre-style-spec](https://github.com/maplibre/maplibre-style-spec/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 285 | 1 |
| [dart-lang/tools](https://github.com/dart-lang/tools/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 124 | 1 |
| [dart-lang/core](https://github.com/dart-lang/core/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 78 | 1 |

</details>

[All of them](https://github.com/search?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur%20-user%3AYasser-Ameur%20-user%3AProject-Nexus-YR%20-user%3ASwEnt-FestivAR%20-user%3AFlowerYes&type=pullrequests).

Latest:

- 2027-01-01 · [sktime/sktime#12122](https://github.com/sktime/sktime/pull/12122) · [BUG] fix `week_of_quarter` in `DateTimeFeatures`
- 2027-01-01 · [sktime/skpro#1546](https://github.com/sktime/skpro/pull/1546) · [BUG] fix NGBoostSurvival ignoring user-set natural_gradient param
- 2026-12-30 · [python-poetry/poetry-core#1012](https://github.com/python-poetry/poetry-core/pull/1012) · constraints: fix union of a multi constraint with in/not in constraints
- 2026-12-29 · [msgspec/msgspec#1390](https://github.com/msgspec/msgspec/pull/1390) · Sort sets of Enum members by value when order is set
- 2026-12-29 · [Farama-Foundation/PettingZoo#1587](https://github.com/Farama-Foundation/PettingZoo/pull/1587) · Copy the AEC agents list in the parallel wrappers' step
<!-- merged:end -->

## Elsewhere

- **EPFL Rocket Team**, avionics, since 2026: wrote and submitted C++ fixes and host side tests for the Firehorn II flight and propulsion computers.
- **Groupe El Eulj**, intern, 2026: StockFlow, a Flutter app that moved Sage X3 warehouse work from desktop terminals to handhelds.
- **inwi**, intern, 2025: an API governance platform on Spring Boot microservices.

## How I work

I use coding agents and treat what they write as untrusted until a test, a benchmark or an invariant says otherwise. Each system figure comes from a benchmark or test committed in that project's repository; the open source counts come from GitHub's search API.
