# Your SIGNAL profile

An original navy, teal and amber GitHub profile for **01Priyanshu**. The SVG art is written specifically for this profile; no files from the inspiration repository are used.

## Put it on GitHub

Your profile repository already exists at https://github.com/01Priyanshu/01Priyanshu. Its name must stay **01Priyanshu**, and it must be public for GitHub to display the root README on your profile.

1. Review `README.md` and the pictures in `assets/`.
2. Copy the files into your existing profile repository, preserving the directories, including `.github/workflows/`.
3. Commit them to `main`, or use a branch and merge a pull request after reviewing the result.
4. Open your GitHub profile to view the new layout. All artwork is committed, so it displays immediately without waiting for a workflow.
5. In the repository's **Actions** tab, check **Refresh profile artwork**. You can run it with **Run workflow**, and it is scheduled daily at **13:17 UTC (6:17 a.m. Arizona time)**.

If uploading through GitHub's web interface, upload the **contents of the extracted folder**, not the ZIP. Include the `.github` directory. GitHub does not unpack a ZIP into repository files.

## Edit your content

`profile.json` holds your name, links, graduation information, and the featured projects. Edit these values, then run:

```sh
python3 scripts/generate_profile.py
```

The intro, research, analytics table, experience artwork and toolkit text are in `scripts/generate_profile.py`. The README is generated, so edits made directly to it will be replaced by the next refresh. To stop generating it automatically, remove that step from the workflow and manage the README yourself.

The design colors and shared SVG helpers are in `scripts/design.py`. The banner uses a moving amber signal and rotating teal arc; the status strip cycles through three typing lines. The weekly activity chart has a moving marker following real contribution counts. These use native SVG/CSS animation, with visible static defaults and a reduced-motion rule. They do not run JavaScript or load remote fonts. GitHub can cache images; an update may take time to appear.

The contribution snake is generated with [Platane/snk](https://github.com/Platane/snk), pinned to a v3 commit. It uses the real GitHub contribution calendar, with an amber snake and teal squares. A separate job with read-only repository permissions generates the snake; the refresh job adds that image to the committed artwork. Both refresh daily. A PNG preview is a still image and cannot show these animations. Browser or system reduced-motion preferences can limit animations.

## Real GitHub data

```sh
python3 scripts/update_stats.py
```

The scripts need **Python 3.10+** and no third-party packages. The optional `GITHUB_TOKEN` environment variable is used only for GitHub API calls. Locally the script can use the unauthenticated REST API and GitHub's publicly rendered contribution calendar. In Actions, the built-in repository token is provided automatically; you do not need to create or paste a personal access token.

- Public repository count includes public forks.
- Contribution totals cover the last 365 UTC dates.
- Languages count each non-fork repository's primary language; they are **not** percentages of skill or code volume.
- The calendar covers the last 365 UTC dates and uses real GitHub contribution counts. It can include anonymized private activity if you have enabled its display on your profile.
- If the API or calendar cannot be fetched and validated, the job fails and leaves the committed cards unchanged. A displayed date identifies the last successful snapshot.
- A public repository's scheduled workflows can be disabled by GitHub after extended inactivity. Re-enable the workflow in Actions if needed.

The workflow grants `contents: write` so it can commit generated artwork to this repository. Branch protection may require an alternative pull-request workflow; in that case the committed art continues to display, and you can refresh manually. It does not modify your project repositories or send messages.

## Project claims

MA-Rank's `0.80` Precision@10 result is a **team-level, single-job evaluation** against BM25's `0.50`. IndexMaxxer's `29.2%` read-time reduction and `63.7%` cost reduction are from its HypoPG comparison on the tested workload; optimizer costs are not execution times. The project notes preserve those distinctions.

The MMR / MM-RQR card links to the shared team repository. Your contribution focuses on the evidence-anchor guardrail, tests, comparison scripts, and MRMR retrieval evaluation. The full guard preserved the original-query results through fallback; it did not demonstrate a retrieval improvement. MM-BRIGHT was used for training-data deduplication, and the planned MM-BRIGHT evaluation was not completed.
