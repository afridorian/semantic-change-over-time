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

- `baselines.ipynb`: Data exploration, scoring setup, and competition baselines.
- `swedish_subtask1.ipynb`: Swedish sense-clustering experiments and embedding generation.
- `english_subtask1.ipynb`: Synthetic English data sense-clustering experiments and embedding generation.
- `swedish_subtask2.ipynb`: Swedish definition matching experiments with LaBSE and multilingual-E5.
- `sense_analysis.ipynb`: A closer look at word senses over time.
- `final_results.ipynb`: Final selected methods, full corpus evaluation, scores and figures.

Data is stored in `data/`, and generated files are saved in `outputs/`.

## Setup

Install the required packages from the project root:

```bash
python3 -m pip install -r requirements.txt
```

If your system uses `python` instead of `python3`, use `python -m pip install -r requirements.txt`.

Install the packages in the same Python environment selected as the notebook kernel.

Download the entire contents of the data folder: <br>
[Google Drive](https://drive.google.com/drive/folders/17Q9hTcdJ7qAXMnU3QWd34f0138ELdHID?usp=sharing)  
Place them in `data/` at the project root alongside `src/`.

Download and set up the evaluation tools: <br>
▶ [Run baselines.ipynb](src/baselines.ipynb). 

Model weights download automatically when the model-loading cells first run. An internet connection is needed for these initial downloads.

Keep the folder structure unchanged.

## Running the Project

Open the notebooks in VS Code or Jupyter and run the cells from top to bottom, with `src/` as the working directory so the file paths in the notebooks work.

The `final_results.ipynb` requires cached embeddings, LaBSE scores, and saved settings in `outputs/`. 

Run only the evaluation pipeline with pre-generated embeddings:
1. ▶ [Run final results](src/final_results.ipynb)

Run the experimental pipeline to generate embeddings and reproduce entire experiment:
1.  ▶  [Run Subtask 1 - Swedish](src/swedish_subtask1.ipynb)
2.  ▶  [Run Subtask 1 - English](src/english_subtask1.ipynb)
3.  ▶  [Run Subtask 2](src/swedish_subtask2.ipynb)
4.  ▶  [Sense Analysis](src/sense_analysis.ipynb)
5.  ▶  [Run final results](src/final_results.ipynb)

## Evaluation Tools

- [Competition evaluator](https://github.com/ChangeIsKey/semeval2027-task3)
- [BCubed implementation](https://github.com/hhromic/python-bcubed)