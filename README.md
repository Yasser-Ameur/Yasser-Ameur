# Yasser Ameur

I build a coding agent, a search engine, an event broker and a workflow engine, and fix bugs in open source libraries such as MarkItDown, Pillow, anyio and Logfire. Computer science at EPFL, from Casablanca, living in Lausanne.

[yasserameur.me](https://yasserameur.me/) · [LinkedIn](https://linkedin.com/in/yasser-ameur) · [Email](mailto:yasserameur.dev@gmail.com)

## Omnix

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/Omnix"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Omnix/main/assets/readme/hero-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Omnix/main/assets/readme/hero-light.png"><img src="https://raw.githubusercontent.com/Yasser-Ameur/Omnix/main/assets/readme/hero-dark.png" alt="The Omnix desktop app after a finished turn: the prompt, the approvals given and the diffs to two files" width="100%"></picture></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/Omnix-Bots"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Omnix-Bots/main/assets/readme/hero-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/Omnix-Bots/main/assets/readme/hero-light.png"><img src="https://raw.githubusercontent.com/Yasser-Ameur/Omnix-Bots/main/assets/readme/hero-dark.png" alt="Omnix with the Bots tab: a roster of named bots, one bot chat open and its weekday routine" width="100%"></picture></a>
</td>
</tr>
<tr>
<td valign="top">

**[Omnix](https://github.com/Yasser-Ameur/Omnix)** is a coding agent you run on your own machine, with your own API keys or local models, from a terminal client or a desktop app. It is written in Rust. A rate limited model hands the turn to the next one in your route, every run is a log you can list, resume and replay offline, and commands run inside an OS sandbox that reports how much of its mode your platform enforces.

</td>
<td valign="top">

**[Omnix Bots](https://github.com/Yasser-Ameur/Omnix-Bots)** is a plugin that turns Claude Code agent files into named bots with their own chats, group rooms of 2 to 6 bots and scheduled routines. No model picks who speaks next in a room: mentions, passes and a budget of rounds per message do.

</td>
</tr>
</table>

## Systems I built

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/minigoogle"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/minigoogle/master/assets/hero-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/minigoogle/master/assets/hero-light.png"><img src="https://raw.githubusercontent.com/Yasser-Ameur/minigoogle/master/assets/hero-dark.png" alt="MiniGoogle results page for the query http caching semantics" width="100%"></picture></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/pulse"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/pulse/master/assets/bench-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Yasser-Ameur/pulse/master/assets/bench-light.png"><img src="https://raw.githubusercontent.com/Yasser-Ameur/pulse/master/assets/bench-dark.png" alt="Bar chart of publish throughput, Pulse against NATS JetStream at concurrency 1, 8 and 32" width="100%"></picture></a>
</td>
</tr>
<tr>
<td valign="top">

**[MiniGoogle](https://github.com/Yasser-Ameur/minigoogle)**: a search engine in Java 21, crawler to cluster, with no Lucene or Elasticsearch. Hybrid ranking beats its own BM25 by 49.4% NDCG@10 on the full TREC-COVID corpus (171,332 documents, 50 queries); deferring snippets cut the ranking stage from 1.21 s to 10.42 ms at 5,000 candidates.

</td>
<td valign="top">

**[Pulse](https://github.com/Yasser-Ameur/pulse)**: a single node event broker in Go with a durable checksummed log. One run on one machine, fsync on every batch: 235 to 282 messages per second against 266 to 356 for NATS JetStream, at concurrency 1 to 32.

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yasser-Ameur/flow-os"><img src="https://raw.githubusercontent.com/Yasser-Ameur/flow-os/main/docs/assets/hero-dark.png" alt="The FlowOS workflow editor with a six node order gate graph" width="100%"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Project-Nexus-YR/XYZZY"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Nexus-YR/XYZZY/main/site/assets/screenshot-hero-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Nexus-YR/XYZZY/main/site/assets/screenshot-hero-light.png"><img src="https://raw.githubusercontent.com/Project-Nexus-YR/XYZZY/main/site/assets/screenshot-hero-dark.png" alt="An XYZZY workspace channel where a team weighs payment providers with two AI agents" width="100%"></picture></a>
</td>
</tr>
<tr>
<td valign="top">

**[FlowOS](https://github.com/Yasser-Ameur/flow-os)**: workflow automation that resumes a run after its worker dies. Its fault injection suite kills Redis and PostgreSQL mid run: a stock Redis (snapshots only, no append only file) loses about a third of acknowledged jobs, the configured one loses none.

</td>
<td valign="top">

**[XYZZY](https://github.com/Project-Nexus-YR/XYZZY)**: a workspace where a team makes a technical decision with AI agents and keeps the record ([live demo](https://xyzzy.yasserameur-dev.workers.dev/)). Reloading a 600 message room went from 610 read cursor requests, 514 of them rate limited, to fewer than 10.

</td>
</tr>
</table>

Also: [Reach](https://github.com/Yasser-Ameur/reach), which lets an AI agent drive one Windows app at a time under per app grants; [NEXUS](https://github.com/Project-Nexus-YR/NEXUS), [Atlas](https://github.com/Project-Nexus-YR/Atlas), [NotiFly](https://github.com/Yasser-Ameur/notifly) and [myAI](https://github.com/Yasser-Ameur/myAI).

## Open source

I read library code until something does not add up, reproduce it, and send a small fix with a test.

<!-- merged:start -->
**108 pull requests merged into 32 projects**, counted from GitHub every day.

| Project | Stars | Merged |
|---|--:|--:|
| [flame-engine/flame](https://github.com/flame-engine/flame/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 10.9k | 19 |
| [pydantic/logfire](https://github.com/pydantic/logfire/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 4.6k | 12 |
| [msgspec/msgspec](https://github.com/msgspec/msgspec/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 4.3k | 8 |
| [pyodide/pyodide](https://github.com/pyodide/pyodide/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 15k | 5 |
| [python-pillow/Pillow](https://github.com/python-pillow/Pillow/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 14.1k | 5 |
| [simolus3/drift](https://github.com/simolus3/drift/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 3.3k | 5 |
| [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 12.9k | 4 |
| [thu-ml/tianshou](https://github.com/thu-ml/tianshou/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 11.1k | 4 |
| [agronholm/anyio](https://github.com/agronholm/anyio/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 2.6k | 4 |
| [BrianPugh/cyclopts](https://github.com/BrianPugh/cyclopts/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 1.3k | 4 |
| [Farama-Foundation/MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 1.2k | 4 |
| [Farama-Foundation/Shimmy](https://github.com/Farama-Foundation/Shimmy/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 886 | 4 |
| [imaNNeo/fl_chart](https://github.com/imaNNeo/fl_chart/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 7.6k | 3 |
| [rust-lang/libc](https://github.com/rust-lang/libc/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 2.7k | 3 |
| [felangel/bloc](https://github.com/felangel/bloc/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 12.5k | 2 |
| [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 12.4k | 2 |
| [tortoise/tortoise-orm](https://github.com/tortoise/tortoise-orm/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 5.6k | 2 |
| [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 3.6k | 2 |
| [Farama-Foundation/Minigrid](https://github.com/Farama-Foundation/Minigrid/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 2.6k | 2 |
| [aio-libs/yarl](https://github.com/aio-libs/yarl/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 1.5k | 2 |
| [microsoft/markitdown](https://github.com/microsoft/markitdown/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 203.2k | 1 |
| [backstage/backstage](https://github.com/backstage/backstage/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 35.1k | 1 |
| [openai/openai-python](https://github.com/openai/openai-python/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 32.4k | 1 |
| [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 19.4k | 1 |
| [jackc/pgx](https://github.com/jackc/pgx/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 14.6k | 1 |
| [statsmodels/statsmodels](https://github.com/statsmodels/statsmodels/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 11.8k | 1 |
| [rrousselGit/riverpod](https://github.com/rrousselGit/riverpod/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 7.4k | 1 |
| [cockroachdb/pebble](https://github.com/cockroachdb/pebble/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 6.2k | 1 |
| [simolus3/sqlite3.dart](https://github.com/simolus3/sqlite3.dart/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 303 | 1 |
| [maplibre/maplibre-style-spec](https://github.com/maplibre/maplibre-style-spec/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 282 | 1 |
| [dart-lang/tools](https://github.com/dart-lang/tools/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 123 | 1 |
| [dart-lang/core](https://github.com/dart-lang/core/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 77 | 1 |

[All of them](https://github.com/search?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur%20-user%3AYasser-Ameur%20-user%3AProject-Nexus-YR%20-user%3ASwEnt-FestivAR%20-user%3AFlowerYes&type=pullrequests).

Latest:

- 2026-12-21 · [Farama-Foundation/Minigrid#608](https://github.com/Farama-Foundation/Minigrid/pull/608) · Include the carried object in MiniGridEnv.hash
- 2026-12-21 · [Farama-Foundation/Minigrid#607](https://github.com/Farama-Foundation/Minigrid/pull/607) · Keep the inner observation keys in DictObservationSpaceWrapper's space
- 2026-12-21 · [Farama-Foundation/Shimmy#185](https://github.com/Farama-Foundation/Shimmy/pull/185) · Seed the composer environment inside dm-control wrappers on reset
- 2026-12-21 · [Farama-Foundation/Shimmy#182](https://github.com/Farama-Foundation/Shimmy/pull/182) · Make close a no-op on an already closed dm-control environment
- 2026-12-21 · [Farama-Foundation/Shimmy#181](https://github.com/Farama-Foundation/Shimmy/pull/181) · Fix infinite recursion when copying or pickling the gym compatibility wrappers
<!-- merged:end -->

A few of them:

- **[MarkItDown](https://github.com/microsoft/markitdown/pull/2837)**: on Windows, an ExifTool installed in System32 was found and then discarded, so image and audio metadata was silently dropped, because the trusted folder check compared paths by exact letter case.
- **[anyio](https://github.com/agronholm/anyio/pull/1316)**: a temporary directory cleaned up from a cancelled task stayed on disk, because the hand off to a worker thread checked for cancellation first.
- **[Pydantic Logfire](https://github.com/pydantic/logfire/pull/2944)**: two agent conversations running on one event loop lost a tool span or attached it to the other conversation, because their hooks looked up one shared state.
- **[Tortoise ORM](https://github.com/tortoise/tortoise-orm/pull/2423)**: with time zone support on, a datetime built from a Unix timestamp was stored off by the gap between the server's time zone and the configured one.
- **[Pillow](https://github.com/python-pillow/Pillow/pull/10677)**: an animated WebP lost a frame's duration after seeking away and back.
- **[Flame](https://github.com/flame-engine/flame/pull/4254)**: a hitbox removed in the same tick it moved kept colliding, because the QuadTree put it back.

## Elsewhere

- **EPFL Rocket Team**, avionics, since 2026: wrote and submitted C++ fixes and host side tests for the Firehorn II flight and propulsion computers.
- **Groupe El Eulj**, intern, 2026: StockFlow, a Flutter app that moved Sage X3 warehouse work from desktop terminals to handhelds.
- **inwi**, intern, 2025: an API governance platform on Spring Boot microservices.

## How I work

I use coding agents and treat what they write as untrusted until a test, a benchmark or an invariant says otherwise. Each system figure comes from a benchmark or test committed in that project's repository; the open source counts come from GitHub's search API.
