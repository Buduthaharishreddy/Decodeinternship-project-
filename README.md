<!-- PROJECT HEADER -->
<h1 align="center">Decode Internship — Titanic: End-to-End Data Science Project</h1>

<p align="center">
	<a href="#overview"><strong>Overview</strong></a>
	· <a href="#features">Features</a>
	· <a href="#run">Run</a>
	· <a href="#screenshots">Screenshots</a>
	· <a href="#license">License</a>
</p>

![Hero image](assets/hero_pairplot.png)

## Overview

This repository contains a compact, well-documented implementation of the five Decodelabs data-science tasks using the Titanic dataset. It is designed as a learning-first project you can run locally, convert into a Jupyter notebook, or extend for your portfolio.

## Features

- Task-based, step-by-step script: data loading, cleaning, EDA, visualization, and a simple predictive model (RandomForest).
- Clean, reproducible code and example outputs (images in `/assets`).
- Quick to run: uses the built-in Titanic dataset from `seaborn`.

## Run (Quick start)

1. Install dependencies:
```bash
python -m pip install -r requirements.txt
```
2. Run the script:
```bash
python titanic_project.py
```

Output images are saved to `plots/` at runtime; example images are provided in `assets/` for the README.

## Screenshots

Survival counts:

![Survival counts](assets/survival_counts.png)

Age distribution:

![Age distribution](assets/age_distribution.png)

Feature importances:

![Feature importances](assets/feature_importances.png)

## Project Structure

- `titanic_project.py` — step-by-step script implementing Tasks 1–5.
- `requirements.txt` — Python dependencies.
- `assets/` — example images for the README.

## Convert to Notebook (optional)

Install `jupytext` and convert:
```bash
pip install jupytext
jupytext --to notebook titanic_project.py
```

## How to upload to GitHub (step-by-step)

1. Create a new repository on GitHub named `Decodeinternship-project` (do not initialize with a README).
2. Push your local repo (PowerShell):
```powershell
cd "D:/Decodelabs Internships/decodelabs_titanic_project"
git remote remove origin 2>$null || $null
git remote add origin https://github.com/Buduthaharishreddy/Decodeinternship-project.git
git branch -M main
git push -u origin main
```

Authentication:
- HTTPS: use a Personal Access Token (PAT) as the password when prompted.
- SSH: add an SSH key to GitHub and use the SSH remote URL.

## Next steps / Ideas

- Add cross-validation and hyperparameter tuning (GridSearchCV).
- Expand feature engineering and create an interactive notebook with widgets.
- Add GitHub Actions to run a simple lint or tests on push.

## License

This project is MIT licensed — see `LICENSE`.

---

If you want, I can now create the `Decodeinternship-project` repository on GitHub and push these changes for you (I will need a PAT or `gh` authentication). Otherwise run the push commands above and tell me when it's done so I can verify and add CI.
