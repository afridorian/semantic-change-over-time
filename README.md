# Semantic Change Across Multiple Time Periods

## DSCI 550 Final Project — Fall 2026  
### Andrea Hsu, John Tran, Keana Monroy-Gill, and Ty Goodrich

This project looks at how word meanings change over time through the SemEval-2027 competition, Semantic Change Across Multiple Time Periods. We compare different models and clustering methods to group examples of a word by meaning, then look at how often each meaning appears over time. We also test whether models can identify usages that match a given definition. By comparing results with simple baselines and examining mistakes, we explore which approaches work best and where they struggle, especially when a word has several meanings or one meaning dominates the data.

Competition: [Semantic Change Across Multiple Time Periods](https://www.codabench.org/competitions/17510/)

## Folder Structure

```text
semantic-change-over-time/
├── data/
│   ├── example-submission-format/
│   ├── processed/
│   ├── raw/
│   └── data-and-submission-format.md
├── outputs/
├── src/
│   ├── evaluation/
│   ├── baselines.ipynb
│   ├── english_subtask1.ipynb
│   ├── final_results.ipynb
│   ├── sense_analysis.ipynb
│   ├── swedish_subtask1.ipynb
│   └── swedish_subtask2.ipynb
├── README.md
└── requirements.txt
```

## Project Files

All jupyter notebooks are in `src/`.

- `baselines.ipynb`: Data exploration, scoring setup, and baselines.
- `swedish_subtask1.ipynb`: Swedish sense-clustering experiments.
- `english_subtask1.ipynb`: Model comparisons on synthetic English data.
- `swedish_subtask2.ipynb`: Definition matching with LaBSE and multilingual-E5.
- `sense_analysis.ipynb`: A closer look at word senses over time.
- `final_results.ipynb`: Final scores and figures.

Data is stored in `data/`, and generated files are saved in `outputs/`.

## Setup

Install the required packages from the project root:

```bash
python3 -m pip install -r requirements.txt
```

If your system uses `python` instead of `python3`, use `python -m pip install -r requirements.txt`.

Install the packages in the same Python environment selected as the notebook kernel.

The raw datasets are included in `data/`, no separate data download is needed. Keep the folder structure unchanged.

## Running the Project

Open the notebooks in VS Code or Jupyter and run the cells from top to bottom, with `src/` as the working directory so the file paths int he notebooks work.

Start with `baselines.ipynb` to download and set up the evaluation tools. Model weights download automatically when the model-loading cells first run. An internet connection is needed for these initial downloads.

Run the notebooks in this order:

1. `baselines.ipynb`
2. `swedish_subtask1.ipynb`
3. `english_subtask1.ipynb`
4. `swedish_subtask2.ipynb`
5. `sense_analysis.ipynb`
6. `final_results.ipynb`

## Evaluation Tools

- [Competition evaluator](https://github.com/ChangeIsKey/semeval2027-task3)
- [BCubed implementation](https://github.com/hhromic/python-bcubed)