# Systemic risk in Portugal

Code for my Master's dissertation, *Systemic Risk Indicators – The Case of Portugal*
(Monetary and Financial Economics, ISEG, January 2020).

Sina Fazlollahzadeh Eilaghi

I use CoVaR and ΔCoVaR (Adrian and Brunnermeier, 2016), estimated with 5% quantile regressions, to
see how distress spreads between PSI-20 companies, Portuguese banks and international banks.

A company's own risk turned out to say little about its systemic impact. Pharol (PHR) had the
highest VaR in the PSI-20 but a low ΔCoVaR, while REN (RENE) had the lowest VaR but a high one.

![Value at Risk and ΔCoVaR of PSI-20 companies](figures/psi20_delta_covar.png)

Value at Risk and ΔCoVaR of the PSI-20 companies, December 2013 to September 2019.

## Notebooks

1. `01_psi20_companies`: each company's effect on the index (section 3.1)
2. `02_portuguese_banks`: BCP, BES and BPI on each other (Tables I, IV, V)
3. `03_international_banks_to_portuguese_system` (Table VI)
4. `04_portuguese_system_to_international_banks` (Table VII)
5. `05_bes_to_international_banks` (Table VIII)
6. `06_international_banks_to_bes` (Table IX)
7. `07_bes_to_banks_by_quarter` and `08_banks_to_bes_by_quarter`: extra checks, not in the
   dissertation

The results saved from the original runs are in `results_csv/`.

## Data

The market data came from a Bloomberg terminal, so it is not included. To run the code, put these
in `data_raw/`:

- `bloomberg_international_banks_raw.xlsx`: `Sheet3` with `PX_LAST`, `BS_TOT_ASSET` and
  `PX_TO_BOOK_RATIO` for each bank
- `bloomberg_portugal_clean.xlsx`: PSI-20 returns in % (`Sheet1`), company prices (`Sheet4`) and
  bank prices (`Sheet6`)

## Running it

Python 3.9.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python prepare_data.py
```

Then open the notebooks and run them. New tables and charts go to `results_rerun/`.

## About this version

I updated the code in 2026 so that it runs with current libraries, tidied it up, and fixed the date
order in the time charts of notebooks 07 and 08. Data for BNP Paribas, Toronto-Dominion and the Euro
Stoxx 50 is no longer available, so those parts are left out. Where the data still exists, the new
runs are very close to the original results.
