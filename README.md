# Kelly Criterion Simulator

## Overview
This project studies growth-optimal betting strategies under repeated risky opportunities. The goal is to compare Kelly-optimal betting against common heuristics and analyze long-term wealth growth, variance, and ruin.

## Problem Setup
- Repeated independent bets
- Win probability p and odds b
- Wealth evolves multiplicatively
- Objective: maximize long-run logarithmic growth of wealth

## Strategies Implemented
- Kelly-optimal fraction
- Half-Kelly
- Fixed fraction
- Conservative underbetting
- All-in betting

## Metrics
- Final wealth
- Average log-wealth growth
- Probability of ruin (implicit via collapse)

## Key Findings
- Kelly maximizes expected log growth asymptotically
- Overbetting (all-in) leads to ruin despite positive expected value
- Underbetting reduces variance but sacrifices growth
- Kelly can underperform on finite paths due to variance, but dominates in expectation

## How to Run
```bash
python src/experiments.py
