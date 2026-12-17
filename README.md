# Healthcare Insurance Cost Analysis

## Project Overview
This project analyses healthcare insurance charges to understand how costs vary across different personal characteristics and geographical regions.

The aim is to identify patterns in insurance charges and provide useful insights to support healthcare insurance planning and decision-making.

## Business Problem
Healthcare insurance organisations need to understand which factors are associated with differences in insurance charges. This project explores how age, BMI, smoking status, number of children and region relate to insurance costs.

## Project Objectives
- Analyse differences in insurance charges between customer groups.
- Explore relationships between personal characteristics and insurance charges.
- Compare insurance charges across geographical regions.
- Create visualisations to communicate findings.
- Explore how data analytics and AI could support future cost estimation.

## Dataset
The project uses the Healthcare Insurance dataset from Kaggle.

- Number of records: 1,338
- Number of columns: 7
- Missing values: None found during initial inspection.
- Duplicate rows: 1 exact duplicate identified for further investigation.

## Tools and Technologies
- Python
- Jupyter Notebook in Visual Studio Code
- Pandas and NumPy
- Matplotlib and Seaborn
- Git and GitHub

## Project Structure
- `Task_1_Business_Problem.ipynb`: Business problem and analytics applications.
- `Task_2_Data_Analysis.ipynb`: Data preparation, analysis and visualisations.
- `app.py`: Interactive dashboard.

## Project Status
Task 1: Business problem definition  
Task 2: Data preparation and analysis  
Task 3: AI usage and evaluation  
Task 4: Data management and governance


## Code Review and Evaluation (Criterion 2.2)

A manual code review was conducted to improve accuracy,
readability, reliability and reproducibility.

### Code Improvements

| Original issue | Improvement | Validation |
|---|---|---|
| Incorrect BMI category boundaries | Added `right=False` to `pd.cut()` | Boundary-value and record-count tests |
| Repeated correlation calculations and variable overwriting | Removed duplicated code and introduced descriptive variable names | Correlation matrix comparison and assertions |
| Dataset path depended on the working directory | Improved relative path handling | Dataset loading test |

### Version Control

Git and GitHub were used to manage incremental project
development and maintain a history of changes.

Examples of meaningful commits include:

- `d64f0f6` — Data exploration and cleaning.
- `659cf33` — Addition of the 3D scatter plot.
- `c818085` — Management decisions and references.
- `0ca486d` — Code quality, validation and reproducibility.

The commit history demonstrates progressive development
and provides traceability for project changes.

The `git status` command confirmed that the working
tree was clean following the latest commit.

Future improvements include using more consistent and
specific commit messages.


## Installation and Setup

### Development Environment

- Python 3.10.4
- Visual Studio Code
- Jupyter Notebook
- Python virtual environment (.venv)
- Git and GitHub

### Clone the Repository

```bash
git clone https://github.com/Zainab-Gandomi/Healthcare_insurance_project.git
cd Healthcare_insurance_project
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Verify Dependencies

```bash
python -m pip check
```

### Run the Jupyter Notebooks

```bash
jupyter notebook
```

Open the project_notebooks folder and run the notebooks
in task order. Restart the kernel and run all cells to
reproduce the analysis and verify the outputs.


## Interactive Streamlit Dashboard

The interactive dashboard allows users to explore recorded
medical insurance charges using age, smoking status and
geographical region filters.

### Live Dashboard

[Healthcare Insurance Cost Analysis Dashboard](https://healthcare-insurance-cost-analysis.streamlit.app/)

### GitHub Repository

https://github.com/Zainab-Gandomi/Healthcare_insurance_project

### Run the Dashboard Locally

```bash
python -m streamlit run app.py
```

### Deployment Environment

- Hosting platform: Streamlit Community Cloud
- Python version: 3.12
- Data source: insurance_cleaned_data.csv
- Dependencies: requirements.txt

The dashboard was deployed using Python 3.12 to address
compatibility concerns with NumPy under Python 3.14.


### Dashboard Testing and Validation

| Test | Expected result | Status |
|---|---|---|
| Online deployment | Dashboard opens successfully | Pass |
| Dataset loading | 1,337 records loaded | Pass |
| Statistical accuracy | Results agree with the notebook | Pass |
| Age filter | Records and charts update | Pass |
| Smoking status filter | Selected smoking groups displayed | Pass |
| Region filter | Selected regions displayed | Pass |
| Visualisations | All five charts render correctly | Pass |
| Empty selections | Warning displayed without crashing | Pass |
| Restore filters | Original results restored | Pass |
| Management narrative | Findings and limitations displayed | Pass |
| Public accessibility | Dashboard accessible without login | Pass |

### Deployment Issue and Resolution

The initial deployment used Python 3.14, which introduced
compatibility concerns with NumPy 2.2.6 and resulted in
an unusually long dependency installation process.

The application was redeployed using Python 3.12.
Following redeployment, the dashboard launched successfully.
