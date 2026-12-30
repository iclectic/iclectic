<div align="center">
<p>
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
<img alt="Ibim Braide: software engineer, open-source contributor and developer community organiser, based in Birmingham, United Kingdom." src="assets/hero-light.svg" width="100%">
</picture>
</p>

<p>
<a href="#now">Now</a> &nbsp;·&nbsp;
<a href="#selected-work">Selected work</a> &nbsp;·&nbsp;
<a href="#open-source">Open source</a> &nbsp;·&nbsp;
<a href="#communities">Communities</a> &nbsp;·&nbsp;
<a href="#speaking-and-writing">Speaking and writing</a> &nbsp;·&nbsp;
<a href="#capabilities-and-education">Capabilities</a> &nbsp;·&nbsp;
<a href="#find-me">Find me</a>
</p>
</div>

I am Ibim, also known as Tubo-Ibim Braide. I build web, mobile and desktop applications, and I make tools that help other developers understand their own code.

The problems that hold my attention are the ones that pass a demonstration and fail on a train. A slow response arrives after a newer one. A button is pressed twice. A screen insists that a payment succeeded when it did not. I like finding the rule that was broken, writing it down, and making it difficult to break again.

> **Published on pub.dev:** [`state_fence`](https://pub.dev/packages/state_fence) is my correctness toolkit for Dart and Flutter. It is easier to feel than to describe, so I turned the idea into a small game. **[Try to break the checkout](play/README.md)**

> **Recent talks:** I spoke at [{dev.talk} in Bournemouth](https://devdottalk.uk/2026-december-location-info.html) on 16 December 2026 and at [Leeds Mobile](https://www.meetup.com/leeds-mobile/events/316430589/) on 22 October 2026, both on managing state in Flutter. **[Read about the talks](#speaking-and-writing)**

## Now

<!-- Update this section when priorities change, then change the date below. -->

- **Building** the StateFence companion packages, and tools that make Flutter behaviour visible.
- **Organising** Flutter Birmingham, Golang Birmingham and Brum.js, with the 2027 programme in preparation.
- **Studying** Go, Rust, systems programming and software performance.
- **Testing** how far artificial intelligence agents can maintain a repository when the boundaries are strict.
- **Preparing** further talks and articles on state and application correctness.

<sub>Last reviewed in December 2026.</sub>

## Selected work

Each project carries its real status. Some are published and some are still finding their shape.

### StateFence

<p>
<a href="https://github.com/iclectic/state-fence">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-state-fence-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-state-fence-light.svg">
<img alt="A valid transition passes through a fence while an invalid one is turned back" src="assets/project-state-fence-light.svg" width="100%">
</picture>
</a>
</p>

**[StateFence](https://github.com/iclectic/state-fence)** catches invalid state changes and late responses before they reach the person using the application. It works beside Provider, Riverpod or Bloc and does not ask a team to replace any of them.

| Detail | Current release |
| --- | --- |
| **Package** | [`state_fence` 0.1.0 on pub.dev](https://pub.dev/packages/state_fence), first published in November 2026 |
| **Quality** | Awarded all 160 pub points, which is the full score for pub.dev's automated package checks |
| **Platforms** | Android, iOS, web, Windows, macOS and Linux |
| **Licence** | MIT |

<details>
<summary><b>See how it handles a slow response</b></summary>

<br>

You declare the transitions that are allowed. Anything else is rejected and reported.

```dart
final fence = StateFence<CheckoutState>(
  name: 'checkout',
  initialState: const Idle(),
  rules: [
    allow<Idle, Submitting>(),
    allow<Submitting, Paid>(),
  ],
);
```

You then choose what happens when requests overlap. With `latestWins`, an older answer that arrives late is discarded, so it cannot replace a newer one.

```dart
final quote = GuardedOperation<String>(
  name: 'quote',
  policy: OperationPolicy.latestWins,
);
```

The core package is published. Companion packages for Flutter, Provider, Riverpod, Bloc and testing are in the repository and have not been published yet.

</details>

### Tools for developers

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/iclectic/flutter-what-if-skill"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-what-if-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-what-if-light.svg">
<img alt="Two variants of the same code compared side by side" src="assets/project-what-if-light.svg" width="100%">
</picture></a>

**[Flutter What-If Engine](https://github.com/iclectic/flutter-what-if-skill)**<br>
<sub>Agent skill, version 0.2.0, experimental</sub>

Tests a refactor before you commit to it. It builds the alternatives in a copy of your project, compares their behaviour and measures what was supposed to improve. Sometimes the answer is that the original code was better.

</td>
<td width="50%" valign="top">
<a href="https://github.com/iclectic/flutter-state-visualiser-skill"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-state-visualiser-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-state-visualiser-light.svg">
<img alt="A widget tree in which only one branch rebuilds" src="assets/project-state-visualiser-light.svg" width="100%">
</picture></a>

**[Flutter State Visualiser](https://github.com/iclectic/flutter-state-visualiser-skill)**<br>
<sub>Agent skill and teaching laboratories</sub>

Replays a Flutter update one step at a time, so you can see which widgets rebuild, which elements survive and why a reordered list can lose its state.

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/iclectic/dart-data-structures-skill"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-data-structures-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-data-structures-light.svg">
<img alt="A pointer scanning an ordered list until it reaches the value it wants" src="assets/project-data-structures-light.svg" width="100%">
</picture></a>

**[Dart Data Structures](https://github.com/iclectic/dart-data-structures-skill)**<br>
<sub>Agent skill, version 0.1.1, early stage</sub>

Helps developers choose, visualise, test and benchmark Dart collections. Every claim carries a label that says whether it was measured, simulated or taken from theory.

</td>
<td width="50%" valign="top">
<a href="https://github.com/iclectic/beautiful-readme-skill"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-beautiful-readme-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-beautiful-readme-light.svg">
<img alt="A document whose statements are checked one by one" src="assets/project-beautiful-readme-light.svg" width="100%">
</picture></a>

**[Beautiful README](https://github.com/iclectic/beautiful-readme-skill)**<br>
<sub>Agent skill, version 1.1.0</sub>

Produces repository documentation from evidence in the code and refuses to invent the rest. Its rules shaped the page you are reading.

</td>
</tr>
</table>

### Applications

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/iclectic/TEXTARA"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-textara-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-textara-light.svg">
<img alt="Highlights in two separate books joined by a thread" src="assets/project-textara-light.svg" width="100%">
</picture></a>

**[Textara](https://github.com/iclectic/TEXTARA)**<br>
<sub>Flutter, pre-release</sub>

A private reader for EPUB and PDF books that keeps everything on the device. Idea Threads connect a highlight in one book to a highlight in another.

</td>
<td width="50%" valign="top">
<a href="https://github.com/iclectic/flashhh-cards"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-flashhh-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-flashhh-light.svg">
<img alt="A flashcard turning over beside review intervals that grow longer" src="assets/project-flashhh-light.svg" width="100%">
</picture></a>

**[Flashhh](https://github.com/iclectic/flashhh-cards)**<br>
<sub>Flutter, pre-release 0.1.0</sub>

Flashcards with spaced repetition, stored locally first. Artificial intelligence can draft a card, but nothing joins a deck until the learner approves it.

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/iclectic/Coleggo"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-coleggo-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-coleggo-light.svg">
<img alt="Four commuters sharing a route, with a backup standing by" src="assets/project-coleggo-light.svg" width="100%">
</picture></a>

**[Coleggo](https://github.com/iclectic/Coleggo)**<br>
<sub>Flutter, Node.js and PostgreSQL, prototype</sub>

Lift sharing for verified colleagues, organised around regular commutes with backup cover. The matching explains its reasoning and understands shifts that run past midnight.

</td>
<td width="50%" valign="top">
<a href="https://github.com/iclectic/verimundi"><picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/project-verimundi-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/project-verimundi-light.svg">
<img alt="A globe with stories surfacing in different regions" src="assets/project-verimundi-light.svg" width="100%">
</picture></a>

**[VeriMundi](https://github.com/iclectic/verimundi)**<br>
<sub>Flutter and ASP.NET Core, in development</sub>

A news discovery application that gives space to underreported and positive stories. Sources stay visible, and so does uncertainty.

</td>
</tr>
</table>

<details>
<summary><b>More projects worth opening</b></summary>

<br>

| Project | What it explores | Status |
| --- | --- | --- |
| [Cuevora](https://github.com/iclectic/Cuevora) | A teleprompter with voice and gesture control, built with React and Capacitor. A native [SwiftUI version](https://github.com/iclectic/Cuevora_iOS) is separate. | In development |
| [ReadTrail](https://github.com/iclectic/readtrail) | An offline reading tracker built with Expo, React Native and SQLite. | Release candidate |
| [Dayweft](https://github.com/iclectic/dayweft) | A day planner that suggests a new plan when the first one slips, and explains why. | In development |
| [VOXCITA](https://github.com/iclectic/VOXCITA) | Voice notes that stay on the device, designed so that each insight points to its source. | Early development |
| [Dry Slots](https://github.com/iclectic/DrySlot) | A weather application that answers one British question: when will it be dry? | Prototype |
| [CausaFrame](https://github.com/iclectic/causaframe) | A compiler that turns notes, tables and code into animated explanations. | Experiment |

</details>

### How I work with artificial intelligence agents

Coding agents write a substantial share of the code in these repositories, and the commit history shows it. My part is to decide what is worth building, set the architecture and the boundaries, and judge whether the result is good enough to keep. I treat this as an engineering practice to be tested, with specifications, automated checks and review, because generated code deserves at least as much scrutiny as any other.

## Open source

Contributing to a project that other people maintain is a useful discipline. The conventions are theirs, the tests are theirs, and the change has to earn its place. These pull requests were reviewed and merged.

| Project | What changed |
| --- | --- |
| **Vitest** | Stack traces in browser mode can use the external source maps that dependencies provide. [#9016](https://github.com/vitest-dev/vitest/pull/9016) |
| **Prefect** | Deployment triggers are validated after their templates are resolved, so that templated Boolean values are no longer rejected too early. [#19414](https://github.com/PrefectHQ/prefect/pull/19414) |
| **Astro** | The Cloudflare adapter uses shared internal helpers in place of its own duplicated copies. [#14777](https://github.com/withastro/astro/pull/14777) |
| **Mapperly** | `[MapperIgnore]` can exclude conversion methods from generated C# mappings. [#1941](https://github.com/riok/mapperly/pull/1941) |
| **pandas-stubs** | More accurate types for `DataFrame.from_records`. [#1335](https://github.com/pandas-dev/pandas-stubs/pull/1335) |

<details>
<summary><b>Further merged contributions</b></summary>

<br>

- **Rudof:** Python signatures show the default values of enumerations. [#386](https://github.com/rudof-project/rudof/pull/386)
- **Meilisearch Python SDK:** search results expose the query vector. [#1417](https://github.com/sanders41/meilisearch-python-sdk/pull/1417)
- **Fairlearn:** a newer minimum version of Matplotlib, which allowed an old warning filter to be removed. [#1618](https://github.com/fairlearn/fairlearn/pull/1618)

</details>

## Communities

<p>
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/communities-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/communities-light.svg">
<img alt="Three overlapping circles for Flutter Birmingham, Golang Birmingham and Brum.js." src="assets/communities-light.svg" width="100%">
</picture>
</p>

I am the main organiser of three developer communities in Birmingham. I set the direction, plan the events, recruit and coordinate the speakers, and build the relationships with sponsors and venues that keep each group going.

**Flutter Birmingham** has grown from about 70 members to more than 200 under my organisation. I lead a team of three organisers, shape the programme and bring in the speakers, sponsors and hosts behind each event.<br>
[Website](https://www.flutterbirmingham.co.uk/) · [Meetup](https://www.meetup.com/flutter-birmingham/) · [LinkedIn](https://www.linkedin.com/company/flutter-brum/)

**Golang Birmingham** brings more than 500 members together around Go and the wider craft of software engineering. I organise its events from the first conversation with a speaker to the evening itself, and I manage its sponsorship and partnerships.<br>
[Website](https://golangbirmingham.org/) · [Meetup](https://www.meetup.com/golang-birmingham/)

**Brum.js** is an established JavaScript community with about 1,600 members on Meetup. I am its organiser and coordinator, responsible for its strategy, venues and sponsors. Its next events are planned for 2027.<br>
[Meetup](https://www.meetup.com/brum_js/)

If you would like to speak, host or sponsor, please get in touch. First-time speakers are especially welcome.

## Speaking and writing

I speak about state in Flutter because it is where many applications quietly become difficult to change.

**State Boundaries in Flutter: A Live Refactor from setState to Maintainable Architecture**<br>
**{dev.talk} Bournemouth**, at Bournemouth University, 16 December 2026 · [Event page](https://devdottalk.uk/2026-december-location-info.html) · [Organisers' write-up](https://www.linkedin.com/posts/dev-talk_just-before-all-the-festivities-kicked-off-activity-7543309769558765568-ZaYi)

Presented with Oluwabukunmi Rufus. A live refactor that shows how choosing the right boundaries for state makes a Flutter application easier to understand and maintain.

**State Without the Headache: Three Boundaries Every Flutter App Needs**<br>
**Leeds Mobile**, 22 October 2026 · [Event page](https://www.meetup.com/leeds-mobile/events/316430589/)

The talk asks three questions of any piece of state. Who owns it? Who can reach it? Who needs to know when it changes? The [demonstration repository](https://github.com/iclectic/state-without-the-headache-demo) answers them across four branches, with a counter on every widget so that the audience can watch the rebuilds happen.

**Avoiding Headaches with State in Flutter**<br>
**Flutter Birmingham**, presented with Oluwabukunmi Rufus · [Slides and demonstration](https://github.com/iclectic/State-Layers-Demo)

**Applying Normative Ethical Theories to AI Decision-Making: Balancing Harms, Benefits, and Designer Responsibilities**<br>
Research paper, 2026 · [Read it on SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6153030)

The paper draws on utilitarianism, deontology and virtue ethics to ask how the people who design automated decisions should weigh harm, benefit and their own responsibility. It is shared on SSRN, which is a repository for research and not a peer-reviewed journal.

I also write shorter pieces for developers on [DEV](https://dev.to/intelgreatnez).

## Capabilities and education

I work across the whole of an application, from the database to the last interaction on the screen. These are the tools I reach for, grouped by the job they do.

| Area | What I work with |
| --- | --- |
| **Languages** | C#, TypeScript, JavaScript, Dart and Python |
| **Applications** | Flutter, React, React Native, Expo, Electron and ASP.NET |
| **Data and infrastructure** | PostgreSQL, SQLite, Microsoft Azure, Application Insights and GitHub Actions |
| **Practices** | Clean Architecture, state management, automated testing, observability, continuous integration and local-first design |
| **Actively learning** | Go, Rust, systems programming and distributed systems |

**Education**<br>
Master of Science in Computer Science, Birmingham City University<br>
Bachelor of Engineering in Computer Engineering, University of Benin

## Find me

I am always happy to talk about application correctness, developer tools, or a community event that needs a speaker.

[Website](https://ibimbraide.com) · [LinkedIn](https://www.linkedin.com/in/ibim-braide/) · [DEV](https://dev.to/intelgreatnez) · [pub.dev](https://pub.dev/packages/state_fence)
