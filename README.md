# GTA Universe Analytics

A Python-based data analysis and visualization project exploring five areas of the Grand Theft Auto (GTA) universe: characters, vehicles, weapons, missions, and locations.

The project applies data cleaning, exploratory data analysis (EDA), statistical analysis, and visualization to identify patterns, distributions, and relationships across the collected datasets.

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

**Dataset note:** These counts represent collected records, not necessarily the complete inventory of the GTA franchise. The location dataset contains 126 collected records and should not be treated as a comprehensive list of all GTA locations.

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
GTA-Universe-Analytics/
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
│       └── gta_locations_final.xlsx
│
├── notebooks/
│   ├── 01_vehicle_analysis_final.ipynb
│   ├── 02_weapons_final_analysis.ipynb
│   ├── 03_characters_final_analysis.ipynb
│   ├── 04_missions_final_analysis.ipynb
│   └── 05_locations_final_analysis.ipynb
│
├── visualizations/
│   └── 62 interactive HTML charts across vehicles, weapons, characters, missions, and locations
│
├── scripts/
│   ├── export_insight_charts.py
│   └── test_libraries.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

The weapons analysis reads `data/processed/gta_weapons_final.csv`, which is tracked in the repository. The separate `weapons_final_reviewed.csv` file is not required to run the notebook.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nimbareshhruti08/gta-universe-analytics.git
cd gta-universe-analytics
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

Open any notebook in `notebooks/`. The analysis notebooks resolve project data paths whether the Jupyter server is started from the repository root or the `notebooks/` directory.

## Visualizations

The project includes **62 interactive Plotly HTML visualizations** across vehicles, characters, weapons, missions, and locations: 15 vehicle charts, 10 character charts, 12 weapon charts, 13 mission charts, and 12 location charts.

These visualizations cover:

- Vehicle speed and performance comparisons.
- Vehicle price distributions.
- Engine and drive-type comparisons.
- Vehicle correlation analysis.
- Vehicle weight and speed relationships.
- Acceleration and braking comparisons.
- Character role, recurrence, appearance consistency, description coverage, and metadata patterns.
- Weapon categories, recurrence, appearance type, year labels, description availability, and review status.
- Mission distribution by game and type, description and reward coverage, protagonists, givers, and chapters.
- Location coverage by game, listing type, category, name patterns, profile links, and source metadata.

The HTML files are available in the `visualizations/` directory and can be opened directly in a web browser. Run each analysis notebook to refresh its charts.

## Project Status

### Completed

- Analysis of five GTA-related datasets.
- Data cleaning and preparation.
- Exploratory data analysis.
- Statistical analysis and analytical metrics.
- Five final Jupyter analysis notebooks.
- Five processed CSV exports.
- Five processed Excel exports.
- Sixty-two interactive visualizations across all five datasets.
- Dependency and environment configuration.

### Future Improvements

- Create a consolidated project report.
- Expand and further validate the location dataset.
- Develop reusable Python modules for analysis and data processing.

## Limitations

- Dataset coverage depends on the collected source material.
- The location dataset contains 126 records and is not a complete location inventory.
- Reusable Python modules are planned but not yet implemented.
- Saved interactive HTML visualizations currently focus on vehicle analysis.

## Acknowledgements

This project uses GTA-related information collected from publicly available sources. Dataset coverage, accuracy, and completeness depend on the source material collected.

---

**GTA Universe Analytics — Data Exploration, Analysis and Visualization.**
