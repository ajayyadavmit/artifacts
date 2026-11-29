# GitHub Actions Artifacts: Beginner's Practical Demo

This small project teaches you what GitHub Actions artifacts are, how to create them, how to download them, and when they are useful.

You do not need to install Python on your computer to run the workflow. GitHub Actions installs Python on its hosted runner.

## 1. What you will learn

When you run this workflow, GitHub Actions will:

1. Download the files in your repository.
2. Set up Python 3.12 on a temporary GitHub-hosted runner.
3. Run `generate_report.py`.
4. Generate four files in an `output/` folder.
5. Upload that folder as an artifact named `student-reports`.

You can then download the artifact ZIP from the workflow run page.

## 2. Project structure

Create this exact structure in your GitHub repository:

```text
github-artifact-demo/
├── .github/
│   └── workflows/
│       └── artifact-demo.yml
├── generate_report.py
└── README.md
```

The `output/` folder is created automatically when the Python program runs. You do not need to create or commit it beforehand.

## 3. Files in this project

### `generate_report.py`

A Python program that creates four files:

| Generated file | What it contains |
|---|---|
| `report.txt` | A human-readable student score summary |
| `report.json` | The report data in JSON format |
| `report.csv` | Student records that can be opened in Excel or Sheets |
| `execution.log` | A short record of the program's execution |

The sample data is fictional and is included only for learning.

### `.github/workflows/artifact-demo.yml`

This workflow runs only when you manually start it using the **Run workflow** button. It uploads the complete `output/` folder.

Important settings:

| YAML setting | Meaning |
|---|---|
| `workflow_dispatch` | Enables manual workflow runs |
| `actions/checkout@v4` | Checks out your repository |
| `actions/setup-python@v5` | Sets up Python 3.12 |
| `python generate_report.py` | Runs the Python program |
| `actions/upload-artifact@v4` | Uploads generated files |
| `name: student-reports` | Sets the artifact's display name |
| `path: output/` | Selects the folder to upload |
| `if-no-files-found: error` | Fails the upload step if the folder has no files |
| `retention-days: 7` | Keeps the artifact for seven days |

## 4. Set up the GitHub repository

1. Sign in to GitHub.
2. Create a new repository, for example `github-artifact-demo`.
3. You can make it public or private.
4. Add `generate_report.py` to the repository root.
5. Create the folder `.github/workflows/`.
6. Add `artifact-demo.yml` inside that folder.
7. Add this `README.md` to the repository root.
8. Commit the files to the default branch.

**Important:** GitHub only discovers workflow YAML files placed inside `.github/workflows/`. A YAML file in the repository root will not be treated as a workflow.

## 5. Run the workflow

1. Open your repository on GitHub.
2. Select the **Actions** tab.
3. In the left sidebar, select **Learn GitHub Actions Artifacts**.
4. Select **Run workflow**.
5. Keep the default branch selected.
6. Click the green **Run workflow** button.
7. Wait for the workflow to finish. A successful run displays a green check mark.

If the workflow does not appear, check that the YAML file is committed to `.github/workflows/` on the default branch.

## 6. Download the artifact

1. Open the completed workflow run.
2. Go to its summary page.
3. Scroll to the **Artifacts** section.
4. Select `student-reports`.
5. GitHub downloads a ZIP file.
6. Extract the ZIP file on your computer.

You should find:

```text
student-reports.zip
└── output/
    ├── execution.log
    ├── report.csv
    ├── report.json
    └── report.txt
```

The downloaded artifact is a ZIP archive. It is not a new commit and does not add these generated files to your repository.

## 7. Understand the difference: artifacts, logs, and commits

| Feature | Purpose | Example |
|---|---|---|
| Workflow logs | Show what happened while a job ran | Python `print()` output and error messages |
| Artifacts | Preserve files produced by a workflow run for later download | PDF, CSV, JSON, test reports |
| Git commits | Store versioned files in your repository | Updating `leaderboard.json` |

An artifact is useful when you want to retrieve a generated file without adding it to your Git repository.

You do not need an artifact just to see the output of `print()`. That output is already available in the workflow logs.

## 8. What does `retention-days: 7` mean?

```yaml
retention-days: 7
```

This asks GitHub to retain the artifact for seven days. After the retention period, GitHub automatically deletes it.

The allowed retention period is also subject to your repository or organization's GitHub Actions retention settings and plan limits.

Artifacts are not a permanent backup or database. For long-term storage, use a repository commit, release, or suitable external storage service.

## 9. Experiment with the workflow

After your first successful run, try these small changes.

### Experiment A: Change the artifact name

Change:

```yaml
name: student-reports
```

to:

```yaml
name: my-first-artifact
```

Run the workflow again. The artifact will have the new name.

### Experiment B: Change the retention period

Change:

```yaml
retention-days: 7
```

to:

```yaml
retention-days: 1
```

The artifact will be retained for one day, subject to GitHub's repository and organization limits.

### Experiment C: Upload only one file

Change:

```yaml
path: output/
```

to:

```yaml
path: output/report.csv
```

Now the artifact will contain only the CSV report.

### Experiment D: Stop uploading artifacts

Remove the entire `Upload reports as an artifact` step from the workflow.

Run the workflow again. The Python program will still generate all four files on the runner, but GitHub will not preserve them as a downloadable artifact. You can still inspect the workflow logs.

### Experiment E: Upload multiple selected files

You can use multiple paths:

```yaml
path: |
  output/report.csv
  output/report.json
```

This uploads only those two files.

## 10. Common questions

### Does an artifact change my GitHub repository?

No. Uploading an artifact does not commit the generated files to your repository.

### Can I download an artifact after the workflow finishes?

Yes. Open the workflow run summary and select the artifact while it is retained.

### Does every GitHub Actions workflow need artifacts?

No. Use artifacts when you need to keep or download generated files. Simple automation that updates repository files, runs checks, or prints results may not need them.

### Are workflow logs the same as artifacts?

No. Logs show execution details. Artifacts are files uploaded from the runner.

### Does the runner keep generated files forever?

No. The hosted runner is temporary. Files that are not committed or uploaded elsewhere are not available as persistent files after the job ends.

### Can I upload PDF, Excel, image, HTML, or ZIP files?

Yes. Artifacts can contain many file types. The `path` setting determines which files are uploaded.

## 11. Troubleshooting

| Problem | What to check |
|---|---|
| Workflow is not visible | Confirm the YAML file is in `.github/workflows/` and committed to the default branch |
| Python file not found | Confirm `generate_report.py` is in the repository root |
| Artifact upload fails | Check that the Python step completed and created the `output/` folder |
| No artifact appears | Confirm the upload step ran successfully and inspect its logs |
| Artifact expired | Check `retention-days` and repository retention limits |
| Python step fails | Open the workflow run, expand the **Generate reports** step, and read the error |

## 12. Final learning checklist

After completing the experiment, check whether you can:

- [ ] Create a GitHub Actions workflow.
- [ ] Run a Python script in GitHub Actions.
- [ ] Generate files in a workflow runner.
- [ ] Upload a folder using `actions/upload-artifact@v4`.
- [ ] Find and download an artifact from a workflow run.
- [ ] Change the artifact name and retention period.
- [ ] Upload only selected files.
- [ ] Explain the difference between artifacts, workflow logs, and Git commits.

## 13. Official GitHub documentation

- [Store and share data with workflow artifacts](https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts)
- [actions/upload-artifact on GitHub](https://github.com/actions/upload-artifact)
- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions)
- [Manually running a workflow](https://docs.github.com/en/actions/managing-workflow-runs/manually-running-a-workflow)

---

**Learning objective:** Understand that an artifact is a downloadable package of files generated during a workflow run. It is separate from both the repository's committed files and the workflow's execution logs.
