# Judge Summary – Fraud Detector

## Problem
Account fraud and risky transactions harm users and businesses. Manual reviews are slow; rules alone miss patterns.

## Solution
Train a simple model on key signals (amount, device/IP changes, time, country mismatch, merchant risk) and serve risk scores via API + web UI.

## Tech
FastAPI, scikit-learn logistic regression, synthetic data generator, HTML/JS UI.

## Impact
Fast triage of risky transactions; clear allow/challenge decisions; easy to extend to real data.

## Demo
Simulate → train → API → UI scoring: single transaction and batch latest K.
