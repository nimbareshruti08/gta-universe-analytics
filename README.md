# GTA Universe Analytics

A Python-based data analysis and visualization project exploring five areas of the Grand Theft Auto (GTA) universe: characters, vehicles, weapons, missions, and locations.

The project uses data cleaning, exploratory data analysis (EDA), statistical analysis, and visualization to identify patterns, distributions, and relationships within the collected datasets.

## Project Overview

GTA Universe Analytics explores structured datasets related to different elements of the GTA franchise.

The analysis covers:

- **Characters:** Character attributes and distribution across the GTA universe.
- **Vehicles:** Vehicle specifications, performance, pricing, and technical characteristics.
- **Weapons:** Weapon characteristics and appearances across GTA games.
- **Missions:** Mission distribution, categories, protagonists, and related attributes.
- **Locations:** Collected locations and their associated metadata.

## Project Objectives

- Explore and understand GTA-related datasets.
- Clean and prepare raw data for analysis.
- Perform exploratory data analysis.
- Identify patterns and relationships between variables.
- Calculate meaningful analytical metrics.
- Create informative visualizations.
- Present findings through reproducible Jupyter Notebooks.

## Datasets

| Dataset | Description | Processed Records |
|---|---|---:|
| Characters | GTA character information and attributes | 364 |
| Vehicles | Vehicle specifications and performance data | 162 |
| Weapons | Weapon characteristics and game appearances | 169 |
| Missions | Mission information and related attributes | 409 |
| Locations | Collected GTA locations and metadata | 126 |

**Dataset note:** These datasets represent collected records, not necessarily the complete inventory of the GTA franchise. In particular, the location dataset contains 126 collected records and should not be treated as a comprehensive list of all GTA locations.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Jupyter Notebook
- OpenPyXL

## Project Structure

```text
CodeAlpha_Data_Visualization/
│
├── data/
│   ├── raw/
│   │   ├── characters/
│   │   ├── vehicles/
│   │   ├── weapons/
│   │   ├── missions/
│   │   └── locations/
│   │
│   └── processed/
│       ├── gta_characters_final.csv
│       ├── gta_characters_final.xlsx
│       ├── gta_vehicles_final.csv
│       ├── gta_vehicles_final.xlsx
│       ├── gta_weapons_final.csv
│       ├── gta_weapons_final.xlsx
│       ├── gta_missions_final.csv
│       ├── gta_missions_final.xlsx
│       ├── gta_locations_final.csv
│       ├── gta_locations_final.xlsx
│       └── weapons_final_reviewed.csv
│
├── notebooks/
│   ├── 01_vehicle_analysis_final.ipynb
│   ├── 02_weapons_final_analysis.ipynb
│   ├── 03_characters_final_analysis.ipynb
│   ├── 04_missions_final_analysis.ipynb
│   ├── 05_locations_final_analysis.ipynb
│   ├── archive/
│   └── .ipynb_checkpoints/
│
├── visualizations/
│   └── [15 interactive vehicle-analysis HTML charts]
│
├── scripts/
│   └── test_libraries.py
│
├── src/
│   ├── analysis/
│   ├── data_cleaning/
│   └── data_collection/
│
├── dashboard/
├── reports/
├── assets/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd CodeAlpha_Data_Visualization
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the `notebooks` directory and select the analysis notebook you want to explore.

## Visualizations

The project currently includes **15 interactive Plotly HTML visualizations** generated from the vehicle dataset.

These visualizations cover:

- Vehicle speed and performance comparisons
- Vehicle price distributions
- Engine and drive-type comparisons
- Vehicle correlation analysis
- Vehicle weight and speed relationships
- Acceleration and braking comparisons

The HTML files are available in the `visualizations/` directory and can be opened directly in a web browser.

## Project Status

### Completed

- Analysis of five GTA-related datasets.
- Data cleaning and preparation.
- Exploratory data analysis.
- Statistical analysis and analytical metrics.
- Five final Jupyter analysis notebooks.
- Five processed CSV exports.
- Five processed Excel exports.
- Fifteen interactive vehicle-analysis visualizations.
- Dependency and environment configuration.

### Future Improvements

- Build an interactive analytics dashboard.
- Create a consolidated project report.
- Add saved visualizations for the remaining datasets.
- Expand and further validate the location dataset.
- Develop reusable Python modules for analysis and data processing.

## Limitations

- Dataset coverage depends on the collected source material.
- The location dataset contains 126 records and is not a complete location inventory.
- Interactive dashboard development is not yet implemented.
- Reusable modules in the `src/` directory are planned but not yet implemented.
- Saved interactive HTML visualizations currently focus on vehicle analysis.

## Acknowledgements

This project uses GTA-related information collected from publicly available sources. Dataset coverage, accuracy, and completeness depend on the source material collected.

---

**GTA Universe Analytics — Data Exploration, Analysis and Visualization.**