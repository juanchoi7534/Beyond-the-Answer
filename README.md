# Beyond the Degree
## The Value of Education and Human Worth in the Age of AI

**Project type:** Beginner-friendly, data-informed capstone  
**Current stage:** Research framing + first descriptive analysis  
**Primary language:** English project files, with Korean research notes

---

## 1. Project origin: the question behind the project

This project began with a broader question:

> **In an age when AI can replace many human capabilities, how should human value be understood, and what purpose will education serve?**

The initial questions were:

- If AI can perform many tasks faster or more efficiently than humans, what is the purpose of human education?
- If AI can access and apply knowledge efficiently, will university education remain valuable?
- What abilities will help people continue to contribute in a changing labor market?
- If AI reduces the need for some forms of human labor, should human worth still be judged mainly through economic productivity?
- What roles might humans continue to play in an AI-driven society?

The project is **not only about predicting which jobs AI may replace**. It explores the relationship between education, employment, economic contribution, and the broader idea of human worth.

## 2. Refined research direction

The project follows three connected themes:

1. **Education:** What does education currently contribute to people's opportunities?
2. **Employment and AI:** How might AI change the skills and roles valued in the labor market?
3. **Human value:** Should a person's value be understood mainly through their productivity or employment?

### Main research question

> **As AI transforms the labor market, how might the value and purpose of education change, and should human value be measured by economic productivity?**

### Supporting questions

1. How is educational attainment associated with employment outcomes?
2. Are employment outcomes different across education levels and countries?
3. Which human skills may remain important as AI changes work?
4. What can labor-market data tell us—and what can it not tell us—about human value?

## 3. Research design

The project separates measurable analysis from broader interpretation.

| Part | Focus | Approach |
|---|---|---|
| 1 | Education and employment | Analyze OECD employment rates by educational attainment |
| 2 | AI and changing skills | Review reports on AI, work, and future skill demand |
| 3 | Human value | Discuss whether economic productivity is an adequate measure of human worth |

**Important distinction:** Employment rates can help describe labor-market outcomes. They do not measure human dignity, personal worth, or the full value of education.

## 4. Dataset currently in use

**Source:** OECD Data Explorer  
**Indicator:** Employment rate by educational attainment  
**Population:** Adults aged 25–64  
**Sex:** Total  
**Frequency:** Annual  
**Unit:** Percentage of population in the same subgroup  
**Education categories:**
- Below upper secondary education
- Upper secondary or post-secondary non-tertiary education
- Tertiary education

**Downloaded file:** `data/raw/oecd_employment_original.csv`  
**Processed file:** `data/processed/oecd_employment_cleaned.csv`

[OECD Data Explorer — dataset page](https://data-explorer.oecd.org/)
[OECD indicator — Employment by education level](https://www.oecd.org/en/data/indicators/employment-by-education-level.html)

The uploaded export contains 144 rows: 47 individual countries plus one OECD aggregate area, with up to three education categories per area. The observation years are not uniform:
- 2022: 3 observations
- 2023: 9 observations
- 2024: 6 observations
- 2025: 123 observations

There is one missing numerical observation in the country-level data. Some records also carry observation-status notes (for example, a time-series break). These flags are retained in the cleaned file.

## 5. First descriptive findings

For the first summary, the OECD aggregate row is excluded so that the calculation averages individual country observations only. Missing numerical observations are omitted. Each country observation receives equal weight; this is **not** an official OECD-wide weighted average.

| Educational attainment | Mean employment rate |
|---|---:|
| Below upper secondary education | 59.68% |
| Upper secondary or post-secondary non-tertiary education | 76.83% |
| Tertiary education | 86.44% |

In this downloaded sample, the mean for tertiary education is about **26.77 percentage points** higher than the mean for below upper secondary education.

### Korea and the United States (2025)

| Education level | Korea | United States |
|---|---:|---:|
| Below upper secondary education | 60.79% | 59.22% |
| Upper secondary or post-secondary non-tertiary education | 72.84% | 71.10% |
| Tertiary education | 80.29% | 82.91% |

The Korea–United States comparison uses 2025 values for both countries in this export.

### Early interpretation

The first descriptive pattern is that employment rates tend to be higher in the groups with higher educational attainment in this dataset. This suggests that education remains associated with labor-market opportunities in the observed data.

It does **not** prove that education alone causes higher employment. Age, field of study, work experience, economic conditions, health, and country-level labor-market differences may also matter.

## 6. What this dataset cannot answer

This OECD dataset does not directly measure:
- The causal effect of AI on employment
- Whether AI makes university education more or less valuable
- Whether an individual has a meaningful or valuable life
- The full contribution of unpaid work, caregiving, creativity, relationships, or civic participation

The next stage must add credible research on AI and changing work/skills. The final discussion can then connect those findings to the philosophical question of human value without pretending that employment statistics measure human worth.

## 7. Limitations to remember

1. **Different observation years:** Most observations in this export are from 2025, but some are from 2022–2024. Cross-country averages are therefore not perfectly synchronized.
2. **Equal-weight average:** The simple mean gives each country observation equal weight. It is not population-weighted and must not be described as the OECD average.
3. **Missing value:** One country-level employment-rate value is missing.
4. **Observation-status flags:** Some rows carry status notes, including time-series breaks or special category notes. Check these before making country-specific claims.
5. **Association is not causation:** The observed relationship does not establish that education itself caused the difference.
6. **Scope:** This is a descriptive first analysis, not a prediction of the future labor market.

## 8. Repository contents

```text
Beyond-the-Degree/
├── README.md
├── PROJECT_LOG.md
├── UPLOAD_TO_GITHUB.md
├── requirements.txt
├── data/
│   ├── raw/
│   │   └── oecd_employment_original.csv
│   └── processed/
│       ├── oecd_employment_cleaned.csv
│       ├── education_level_summary.csv
│       ├── country_year_coverage.csv
│       └── korea_us_comparison.csv
├── notebooks/
│   └── 01_oecd_education_employment.ipynb
├── src/
│   └── analyze_oecd.py
├── results/
│   ├── figures/
│   │   ├── education_employment_average.png
│   │   └── korea_us_comparison.png
│   └── findings.md
└── docs/
    └── research_framework.md
```

## 9. How to run the analysis

Install the libraries:

```bash
pip install -r requirements.txt
```

Run the analysis script from the repository root:

```bash
python src/analyze_oecd.py
```

Or open `notebooks/01_oecd_education_employment.ipynb` in Jupyter Notebook, JupyterLab, or Google Colab. The notebook reads the processed CSV in the `data/processed/` folder.

## 10. Next steps

- [ ] Confirm the OECD data filters and source metadata.
- [x] Download an OECD education/employment dataset.
- [x] Clean the data for a first descriptive analysis.
- [x] Calculate education-level averages and compare Korea with the United States.
- [ ] Investigate AI's effects on work and the skills expected to grow in importance.
- [ ] Decide how to connect the evidence to the purpose of education.
- [ ] Develop the discussion of human value beyond economic productivity.
- [ ] Write the final report and presentation.

---

**Project status:** Preliminary. These findings are an initial exploration, not final conclusions.
