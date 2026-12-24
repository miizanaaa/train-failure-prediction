# Project Report: Train Component Failure Prediction

## Goal
Warn the maintenance team before a component fails. Data is simulated.

## Changes from the first version
| | Before | After |
|---|---|---|
| Failures detected (test) | 101 / 101 | 101 / 101 |
| Alarm precision (test) | 50.6% | 60.5% |
| False alarm days (test) | 2156 | 1446 |
| Macro F1, 3 classes (test) | 0.617 | 0.633 |

The earlier "100% of 160 components" figure included training data and is replaced
by the test-only figure.

## Notes
- Accuracy is not reported as a main result: always predicting "healthy" scores 88.4%.
- Alarm threshold trades false alarms against missed warning days (fig3).
- Permutation importance (fig4): deviation of vibration from the component's own
  baseline ranks first. Correlated features share importance, so small values do not
  mean a feature is useless.

## Next steps
- Require several consecutive alarm days before notifying
- Predict remaining useful life (RUL) as a regression task
- Test on a public benchmark such as NASA C-MAPSS

See README.md for method, results and limitations.
