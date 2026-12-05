<h1 align="center">

[![DataJourney Stats](https://img.shields.io/badge/DataJourney-Visitors-orange)](https://datajourneyhq.github.io/DataJourney/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/11135/badge)](https://www.bestpractices.dev/projects/11135)
[![Code of Conduct](https://img.shields.io/badge/Code_of_Conduct-Contributor%20Covenant-blue)](https://www.contributor-covenant.org/version/2/0/code_of_conduct/)
[![CI](https://github.com/sayantikabanik/DataJourney/actions/workflows/CI.yml/badge.svg)](https://github.com/sayantikabanik/DataJourney/actions/workflows/CI.yml)
[![Lint prose](https://github.com/sayantikabanik/DataJourney/actions/workflows/review.yml/badge.svg)](https://github.com/sayantikabanik/DataJourney/actions/workflows/review.yml)

</h1>

<p align="center">
  <img src="./assets/DataJourney_logo_svg/dj_darkmode.svg" alt="DataJourney logo" width="420">
</p>

<p align="center">
  <b>Design AI-native data products with open-source building blocks.</b><br>
  DataJourney teaches how data, AI and packaging fit together as one usable system.
</p>

<p align="center">
  <b>Recipient: GitHub Secure Open Source Fund</b><br>
  <a href="https://github.com/sponsors/DataJourneyHQ"><b>Sponsor DataJourneyHQ</b></a>
  &nbsp;|&nbsp;
  <a href="https://github.blog/open-source/maintainers/securing-the-supply-chain-at-scale-starting-with-71-important-open-source-projects/"><b>Official announcement</b></a>
</p>

## What Is DataJourney?

DataJourney is a design-first open-source toolkit for learning how to assemble AI-powered data products.

Most data and AI examples teach one tool at a time. DataJourney focuses on the system around the tool: how data is discovered, profiled, retrieved, analysed by models, turned into an interface, evaluated, and packaged so someone else can actually use it.

The project is both:

- a learning environment for understanding AI and data system design
- a practical toolkit for composing open-source workflows into runnable examples

Every workflow is a [Pixi](https://pixi.sh) task, and every task has a plain-language explanation you can read before running it.

## Get Started

### 1. Install the prerequisites

- [Git](https://git-scm.com/downloads)
- [Pixi](https://pixi.sh/latest/#installation): it manages Python and every dependency, so you don't need a separate Python or conda install

### 2. Clone the repository

```shell
git clone https://github.com/DataJourneyHQ/DataJourney.git
cd DataJourney
```

Planning to contribute? [Fork the repository](https://github.com/DataJourneyHQ/DataJourney/fork) first and clone your fork instead.

### 3. Create the environment

```shell
pixi run DJ_package
```

The first run creates the Pixi environment (this takes a few minutes) and installs DataJourney into it.

### 4. Ask DataJourney what it can do

`DJ_explain` tells you what each workflow does, why it matters, what it needs, and what to run next.

```shell
pixi run DJ_explain                              # overview
pixi run DJ_explain --list                       # every documented workflow
pixi run DJ_explain --category RAG               # workflows in one category
pixi run DJ_explain DJ_RAG_without_memory        # full guide for one workflow
pixi run DJ_list                                 # raw task list from pixi.toml
```

<p align="center">
  <img src="./assets/cli/datajourney_explain_overview.png" alt="DataJourney explain overview CLI output" width="900">
</p>

<p align="center">
  <img src="./assets/cli/datajourney_explain.png" alt="DataJourney RAG workflow explanation CLI output" width="900">
</p>

> **Tip:** `pixi run` works from any terminal. If you'd rather type shorter commands, run `pixi shell` once to activate the environment. Then `datajourney explain` is the same as `pixi run DJ_explain`.

### 5. Run your first workflow (no credentials needed)

```shell
pixi run DJ_fasthtml_app
```

This starts a small web app over the cataloged datasets. Open the URL printed in the terminal, then stop it with `Ctrl+C`. Other workflows that need no credentials: `DJ_flask_app`, `DJ_panel_app`, `DJ_dagster`, `DJ_sync_dataset_trees`.

## Run the AI Workflows

The model-backed workflows call hosted models, so they need a token. Export it in the same terminal before running the task:

| Token | Used by | How to get it |
| --- | --- | --- |
| `GITHUB_TOKEN` | `DJ_llm_analysis_gpt_4o`, `DJ_advance_llm_analysis`, `DJ_spanish_eng_translation`, `DJ_hello_world_langchain`, `DJ_RAG_without_memory` | [GitHub personal access token](https://github.com/settings/personal-access-tokens) with **Models: read** permission ([GitHub Models](https://docs.github.com/en/github-models)) |
| `HF_TOKEN` | `DJ_prompt_enhancer` | [Hugging Face access token](https://huggingface.co/settings/tokens) with **Inference Providers** permission |

```shell
export GITHUB_TOKEN="your-token"     # Windows PowerShell: $env:GITHUB_TOKEN="your-token"
pixi run GIT_TOKEN_CHECK             # confirms the token is visible
```

Then follow the AI-first path, which shows the core design idea: **prepare context → retrieve → reason over grounded data → make it explainable**.

```shell
pixi run DJ_chromadb_gen_embedding   # 1–2. prepare and retrieve: semantic search only, no token needed
pixi run DJ_RAG_without_memory       # 1–3. same retrieval, then a model reasons over the results
pixi run DJ_prompt_enhancer          # 4. turn a rough prompt into a reusable one (needs HF_TOKEN)
```

`DJ_RAG_without_memory` asks for two inputs: what to search for, and the instruction to give the model. Each run builds its vector store in memory, so you don't need to run `DJ_chromadb_gen_embedding` first. It's there so you can see the retrieval step on its own.

Run `pixi run DJ_explain <workflow>` before any of these to see its expected output and common errors.

## Contribute

New here? The [sprint contributor walkthrough](usage_guide/sprint_contributor_walkthrough.md) takes you from clone to first pull request in four steps. The short version:

1. **Set up once:** finish [Get Started](#get-started) steps 1–4, then install the git hooks:

   ```shell
   pixi run DJ_pre_commit
   ```

2. **Pick something small.** The easiest first contribution is improving the explanation layer in `analytics_framework/workflows/workflow_catalog.json`:
   - clearer prerequisites or credentials for a workflow
   - common errors and their fixes, especially ones you hit during setup
   - better expected output, so users know what success looks like
   - better next steps between workflows

   Or browse the [good first issues](https://github.com/DataJourneyHQ/DataJourney/issues?q=is%3Aissue%20state%3Aopen%20label%3A%22good%20first%20issue%22).

3. **Check your change** before opening a pull request:

   ```shell
   pixi run DJ_explain --validate              # catalog structure is valid
   pixi run DJ_explain <workflow-you-edited>   # your change reads well in the CLI
   pixi run pre-commit run --all-files         # same checks the git hooks run
   ```

4. **Open a pull request** from a branch on your fork, and say which workflow you changed and which checks you ran.

Please read [CONTRIBUTING.md](CONTRIBUTING.md), the [Code of Conduct](CODE_OF_CONDUCT.md), and the [Security Policy](SECURITY.md) before contributing.

## How DataJourney Is Designed

<p align="center">
  <img src="./assets/design/dj_vision.png" alt="DataJourney design vision" width="900">
</p>

DataJourney follows a LEGO-like design philosophy: small open-source capabilities should be understandable on their own, but more powerful when composed into a coherent system.

The toolkit is built with additive and subtractive layers:

- `P0 Base`: static homes and project anchors that keep the system visible, such as GitHub and documentation
- `P1 Tooling`: open-source building blocks for data, AI, retrieval, apps, and dashboards
- `P2 Maintenance`: environments, automation, quality checks, and monitoring through Pixi and GitHub Actions
- `P3 Abstraction`: user-facing layers such as the CLI, task runner, workflow metadata, and agents

Each layer should communicate clearly with the layer above it. That is the design goal: not just to run tools, but to make the system explainable, extensible, and beautiful to work with.

| Layer | Purpose | DataJourney Examples |
| --- | --- | --- |
| Source | Bring data into a visible catalog | Intake, CSV datasets, source metadata |
| Understanding | Inspect shape, schema, and meaning | profiling, EDA, dataset previews |
| Intelligence | Add AI reasoning and retrieval | LLM analysis, RAG, ChromaDB, prompt enhancement |
| Interface | Give users a surface to interact with | FastHTML, Flask, Panel dashboards, generated apps |
| Orchestration | Make workflows repeatable | Pixi, Dagster, reusable tasks |
| Evaluation | Check whether AI behavior is trustworthy | tracing and LLM evaluation examples |
| Packaging | Make the system installable and explainable | CLI, `setup.py`, workflow metadata |

The important idea: each workflow is not a random demo. It's part of a larger product journey.

### Workflow metadata

The `DJ_explain` CLI is powered by one JSON catalog, `analytics_framework/workflows/workflow_catalog.json`. Each entry records a workflow's summary, benefit, design principle, command, prerequisites, expected output, common errors, next steps, and related files.

So contributors can improve the user experience without touching workflow code.

## Repository Map

```text
cli.py               The DataJourney CLI (DJ_explain, DJ_list, `datajourney`)
pixi.toml            Environment, dependencies, and every DJ_* task
analytics_framework/
  ai_modeling/       LLM-backed analysis examples
  dashboard/         Panel dashboard examples
  evalute_llm/       Tracing and LLM evaluation examples
  gpt_oss/           Prompt enhancement examples
  intake/            Cataloged datasets and the Flask / FastHTML web UIs
  langchain/         LangChain helpers shared by the AI workflows
  pipeline/          Dagster pipeline example
  rag_system/        ChromaDB and RAG examples
  reusable_functions/ Shared helpers
  workflows/         Workflow catalog and explain logic behind the CLI
usage_guide/         Notebooks and the sprint contributor walkthrough
assets/              Images used by docs and demos
```

## License

DataJourney is licensed under the [Apache License 2.0](LICENSE).
