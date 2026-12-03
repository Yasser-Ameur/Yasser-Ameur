# Yasser Ameur

I build search, messaging and workflow systems, and fix bugs in open source libraries such as Pillow, anyio and Logfire. Computer science at EPFL, from Casablanca, living in Lausanne.

[yasserameur.me](https://yasserameur.me/) · [LinkedIn](https://linkedin.com/in/yasser-ameur) · [Email](mailto:yasserameur.dev@gmail.com)

## Open source

I read library code until something does not add up, reproduce it, and send a small fix with a test.

<!-- merged:start -->
**71 pull requests merged into 21 projects**, counted from GitHub every day.

| Project | Merged |
|---|---|
| [flame-engine/flame](https://github.com/flame-engine/flame/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 13 |
| [pydantic/logfire](https://github.com/pydantic/logfire/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 12 |
| [msgspec/msgspec](https://github.com/msgspec/msgspec/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 7 |
| [python-pillow/Pillow](https://github.com/python-pillow/Pillow/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 5 |
| [simolus3/drift](https://github.com/simolus3/drift/pulls?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur) | 5 |

[All of them](https://github.com/search?q=is%3Apr%20is%3Amerged%20author%3AYasser-Ameur%20-user%3AYasser-Ameur%20-user%3AProject-Nexus-YR%20-user%3ASwEnt-FestivAR%20-user%3AFlowerYes&type=pullrequests).

Latest:

- 2026-12-03 · [BrianPugh/cyclopts#1118](https://github.com/BrianPugh/cyclopts/pull/1118) · fix: keep the function default when a count flag is absent
- 2026-12-03 · [BrianPugh/cyclopts#1115](https://github.com/BrianPugh/cyclopts/pull/1115) · fix: keep the value of pydantic fields declared with an alias
- 2026-12-02 · [aio-libs/yarl#2035](https://github.com/aio-libs/yarl/pull/2035) · Order URLs with an empty path the way they compare equal
- 2026-12-01 · [simolus3/drift#3922](https://github.com/simolus3/drift/pull/3922) · Parse CASE operands that are not a single term in sqlparser
- 2026-12-01 · [simolus3/drift#3919](https://github.com/simolus3/drift/pull/3919) · Infer COLLATE expressions from their operand in sqlparser
<!-- merged:end -->

A few of them:

- **[anyio](https://github.com/agronholm/anyio/pull/1316)**: a temporary directory cleaned up from a cancelled task stayed on disk, because the hand off to a worker thread checked for cancellation first.
- **[Pydantic Logfire](https://github.com/pydantic/logfire/pull/2944)**: two agent conversations running on one event loop lost a tool span or attached it to the other conversation, because their hooks looked up one shared state.
- **[Tortoise ORM](https://github.com/tortoise/tortoise-orm/pull/2423)**: with time zone support on, a datetime built from a Unix timestamp was stored off by the gap between the server's time zone and the configured one.
- **[Pillow](https://github.com/python-pillow/Pillow/pull/10677)**: an animated WebP lost a frame's duration after seeking away and back.
- **[Flame](https://github.com/flame-engine/flame/pull/4254)**: a hitbox removed in the same tick it moved kept colliding, because the QuadTree put it back.

## Systems I built

- **[MiniGoogle](https://github.com/Yasser-Ameur/minigoogle)**: a search engine in Java 21, crawler to cluster, with no Lucene or Elasticsearch. Hybrid ranking beats its own BM25 by 49.4% NDCG@10 on the full TREC-COVID corpus (171,332 documents, 50 queries); deferring snippets cut the ranking stage from 1.21 s to 10.42 ms at 5,000 candidates.
- **[Pulse](https://github.com/Yasser-Ameur/pulse)**: a single node event broker in Go with a durable checksummed log. One run on one machine, fsync on every batch: 235 to 282 messages per second against 266 to 356 for NATS JetStream, at concurrency 1 to 32.
- **[FlowOS](https://github.com/Yasser-Ameur/flow-os)**: workflow automation that resumes a run after its worker dies. Its fault injection suite kills Redis and PostgreSQL mid run: a stock Redis (snapshots only, no append only file) loses about a third of acknowledged jobs, the configured one loses none.
- **[XYZZY](https://github.com/Project-Nexus-YR/XYZZY)**: a workspace where a team makes a technical decision with AI agents and keeps the record ([live demo](https://xyzzy.yasserameur-dev.workers.dev/)). Reloading a 600 message room went from 610 read cursor requests, 514 of them rate limited, to fewer than 10.

Also: [Reach](https://github.com/Yasser-Ameur/reach), which lets an AI agent drive one Windows app at a time under per app grants; [NEXUS](https://github.com/Project-Nexus-YR/NEXUS), [Atlas](https://github.com/Project-Nexus-YR/Atlas), [NotiFly](https://github.com/Yasser-Ameur/notifly) and [myAI](https://github.com/Yasser-Ameur/myAI).

## Elsewhere

- **EPFL Rocket Team**, avionics, since 2026: wrote and submitted C++ fixes and host side tests for the Firehorn II flight and propulsion computers.
- **Groupe El Eulj**, intern, 2026: StockFlow, a Flutter app that moved Sage X3 warehouse work from desktop terminals to handhelds.
- **inwi**, intern, 2025: an API governance platform on Spring Boot microservices.

## How I work

I use coding agents and treat what they write as untrusted until a test, a benchmark or an invariant says otherwise. Each system figure comes from a benchmark or test committed in that project's repository; the open source counts come from GitHub's search API.
