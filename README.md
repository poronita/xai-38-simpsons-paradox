# When the overall trend points the wrong way

**Question:** Can a model's effect flip once a hidden group is included?

## Result

![result](figure.png)

| model | dose_effect |
|---|---|
| dose only | 1.017 |
| dose + group | -0.9622 |

The dose effect is +1.02 on its own and -0.96 once the group is included.

## Run it

```bash
pip install -r requirements.txt
python -m unittest -v
python experiment.py
```

`notebook.ipynb` is the same thing as a self-contained Kaggle notebook. No downloads needed.

## Keep in mind

A constructed example of confounding. Real confounders are rarely all observed.

This is a small teaching study. The numbers describe this setup only, and an explanation of a
model is not evidence that a feature causes anything.
