# Audit & Expert Analysis: TND/EUR Notebook Project

## Project Overview
Analysis of the development process for the TND/EUR exchange rate prediction model in `Risque change-Data2025.ipynb`.

## Strengths
1. **Indicator Selection**: Correct use of TMM, Inflation, and GDP as fundamental drivers.
2. **Model Diversity**: Logical use of Ensemble (ARIMA, LSTM, Prophet).
3. **Data Pipeline**: Successful integration of web scraping and market APIs.

## Critical Mistakes identified
1. **Scaling Inconsistency**: Scaler bounds do not match production data values (e.g., TMM scale mismatch).
2. **Stationarity**: Lack of ADF testing and differencing for the ARIMA model.
3. **Data Leakage**: Possible fitting of scalers on the entire dataset including test samples.
4. **Validation**: Lack of baseline comparison and reliance on MSE without MAPE.

## Expert Roadmap for Improvement
1. **Retrain with Local Scaling**: Fit scalers only on training data and preserve bounds.
2. **Stationary Transform**: Predict daily returns instead of absolute prices.
3. **Backtesting**: Implement Walk-Forward validation instead of a single split.
4. **Meta-Model**: Implement stacking logic to weigh ARIMA and LSTM outputs.
