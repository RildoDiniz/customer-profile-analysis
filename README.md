# Customer Profile Analysis

> ⚠️ **Fictitious sample data.** The dataset `data/clientes_exemplo.csv` was
> generated artificially (seed 42, 200 rows) only to demonstrate this analysis.
> **These are not real customers of any company**, and no result here
> describes real customers.

English version of the portfolio project
[Análise de Perfil de Clientes](https://github.com/RildoDiniz/analise-perfil-clientes).
Same dataset, same analysis, same results — only the texts, chart titles
and script are in English.

## Business question

Who are the customers, and does the number of children relate to salary?

## What was done

- Read and described the sample dataset with pandas.
- Age distribution (histogram).
- Relationship between number of children and salary (scatter plot).
- Correlations between age, number of children and salary (heatmap).

## How to run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python customer_profile_analysis.py
```

Charts are saved in `graficos/` as PNG and SVG.

## Data

- File: `data/clientes_exemplo.csv` — 200 rows, fictitious data.
- Columns (names kept as in the original dataset):
  - `idade` — age in years (18 to 70).
  - `numero_filhos` — number of children (0 to 4).
  - `salario` — monthly salary in R$ (1,500.00 to 6,992.21).

## Results (calculated from the sample dataset)

- **Age:** mean 37.7 years and median 37 years, ranging from 18 to 70 years.
- **Salary:** mean R$ 3,695.82 and median R$ 3,747.56, ranging from R$ 1,500.00 to R$ 6,992.21.
- **Number of children:** mean 1.18 and median 1. Distribution: 0 children — 69 people (34.5%); 1 child — 61 (30.5%); 2 children — 42 (21.0%); 3 children — 22 (11.0%); 4 children — 6 (3.0%).
- **Mean salary by number of children:** 0 children — R$ 3,865.93; 1 child — R$ 3,498.08; 2 children — R$ 3,761.20; 3 children — R$ 3,657.66; 4 children — R$ 3,432.11. No rising or falling pattern.
- **Correlation (Pearson) between number of children and salary: -0.058** — practically zero.
- **Correlation between age and salary: 0.197** — weak and positive.
- **Correlation between age and number of children: -0.018** — practically zero.

### Age distribution

![Age distribution](graficos/histogram_age.svg)

### Number of children x salary

![Number of children x salary](graficos/scatter_children_salary.svg)

### Correlation heatmap

![Correlation heatmap](graficos/correlation_heatmap.svg)

## Conclusion

In the sample data, the number of children **has no relevant relationship with salary**:
the correlation is -0.058 and mean salary varies with no pattern across the
0-to-4-children groups. Age has only a weak relationship with salary
(correlation 0.197). As the dataset is fictitious and small (200 rows), this
conclusion applies to this example — with real data, the same analysis
workflow could be applied to check whether the pattern holds.

## Technologies

Python, pandas, matplotlib and seaborn.
