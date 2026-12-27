# Support ticket analysis

Measure resolution times and identify missed service targets.

The example team uses a 60-minute target for P1 and a 240-minute target for P2. Time runs continuously, including weekends. Timestamps must include UTC offsets. A ticket resolved exactly at its target counts as on time. Open tickets are counted separately because this report measures completed work only.

## Run locally

Use Python 3.10 or newer from the repository folder. Only the standard library is required.

```shell
python main.py sample.json
python -m unittest -v
```

Use [sample.json](sample.json) as the input schema. Replace the filename with a local JSON array of the same shape to review your own examples. Results go to standard output. The input stays unchanged.

## Example result

```json
{
  "closed": 3,
  "open": 1,
  "late_ids": [
    "T2"
  ],
  "median_minutes": 75.0,
  "on_time_percent": 66.7
}
```

## Review the implementation

- [Analysis rules](main.py)
- [Boundary and regression tests](test_main.py)
- [Expected output](expected.json)

All examples are synthetic. This independent demonstration uses no employer records or proprietary evaluation criteria.
