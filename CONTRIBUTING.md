# Contributing to DataJourney

👋🏽 Thanks for helping out! This page has everything you need to make your first pull request.

## 1. Set up

You need [Git](https://git-scm.com/downloads) and [Pixi](https://pixi.sh/latest/#installation). Pixi installs Python and every dependency for you.

```shell
# fork https://github.com/DataJourneyHQ/DataJourney first, then:
git clone https://github.com/<your-username>/DataJourney.git
cd DataJourney

pixi run DJ_package      # creates the environment and installs DataJourney
pixi run DJ_pre_commit   # installs the git hooks (one-time)
pixi run DJ_explain      # confirms the CLI works
```

Only the AI workflows need credentials. Run `pixi run DJ_explain <workflow>` to see what a workflow needs, or check the token table in the [README](README.md#run-the-ai-workflows).

## 2. Pick something to work on

- [Good first issues](https://github.com/DataJourneyHQ/DataJourney/issues?q=is%3Aissue%20state%3Aopen%20label%3A%22good%20first%20issue%22)
- Improve a workflow's explanation in `analytics_framework/workflows/workflow_catalog.json` (clearer prerequisites, common errors and fixes, expected output, next steps). This is the easiest place to start, and it needs no workflow code changes.

For bigger changes, open an issue first so we can agree on the approach.

## 3. Check your change

```shell
pixi run DJ_test                           # run the test suite
pixi run DJ_explain --validate             # if you edited the workflow catalog
pixi run DJ_explain <workflow-you-edited>  # check how it reads in the CLI
pixi run pre-commit run --all-files        # YAML/TOML syntax, whitespace, private-key detection
```

If you added a new Pixi task in `pixi.toml`, add a matching entry to `workflow_catalog.json` so `DJ_explain` can describe it.

## 4. Open a pull request

```shell
git checkout -b docs/improve-workflow-explanation
git add <files-you-changed>
git commit -m "Improve DJ_RAG_without_memory explanation"
git push origin docs/improve-workflow-explanation
```

In the pull request description, say what you changed and which checks you ran. Never commit tokens or `.env` files.

## More guidance

- [Sprint contributor walkthrough](usage_guide/sprint_contributor_walkthrough.md)
- [Contribute to DataJourney (wiki)](https://github.com/DataJourneyHQ/DataJourney/wiki/Contribute-to-DataJourney)
- [Contribution Guidelines, AI-Aware (wiki)](<https://github.com/DataJourneyHQ/DataJourney/wiki/Contribution-Guidelines-(AI%E2%80%90Aware)>)
- [Code of Conduct](CODE_OF_CONDUCT.md) · [Security Policy](SECURITY.md)
