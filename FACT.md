# Fact check: greenback-gold-price

```sh
python3 scripts/build.py
sort -t, -k3 -g data/greenback-daily.csv | head -3
grep -E "^1863-07-0|^1869-09-24|^1878-12-1" data/greenback-daily.csv
```

Cross-check against archive/greenback.txt.
