# Best One Line of Python

One line of Python that validates a card number with the Luhn check: it doubles every second digit from the right, subtracts 9 when a doubled digit passes 9, and the number is valid when the total ends in 0.

![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)
![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ellenhuang-makefun/best-one-line-python/rank.svg)
![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ellenhuang-makefun/best-one-line-python/reward.svg)

Run `main.py` and it writes the one-liner to `/output/entry.txt`:

```python
print((lambda n: sum((lambda x: x - 9 * (x > 9))(int(d) * (1 + i % 2)) for i, d in enumerate(n[::-1])) % 10 == 0)('4532015112830366'))
```

It prints `True` for the valid test number above. Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun.
