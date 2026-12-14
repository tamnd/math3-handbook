---
title: Summary
---

- A sequence is a function on the natural numbers. Its tails decide whether it converges, and finitely many terms do not change its limit.
- $a_n \to L$ means: for every $\varepsilon > 0$ there is an $N$ with $\lvert a_n - L \rvert < \varepsilon$ for all $n \ge N$ (@def:sequence-limit). To show that $a_n \to L$ fails, give one $\varepsilon$ that no $N$ meets.
- A limit is unique (@thm:limit-unique), and a convergent sequence is bounded (@prop:convergent-bounded).
- Limits respect sums, products and quotients with a nonzero limit below (@thm:limit-algebra). The rules need the limits of the parts to exist.
- Limits keep weak inequalities, not strict ones (@prop:limit-preserves-le). A sequence squeezed between two sequences with the same limit has that limit (@thm:squeeze).
- $r^n \to 0$ for $\lvert r \rvert < 1$ (@prop:geometric-sequence-limit), $\sqrt[n]{c} \to 1$, $\sqrt[n]{n} \to 1$, and $n^k/r^n \to 0$ for $r > 1$. Bernoulli's inequality and the binomial theorem give the bounds.
- $a_n \to \infty$ means that each height $M$ is passed for good (@def:tends-to-infinity). An unbounded sequence need not tend to infinity, and $\infty - \infty$ and $0 \cdot \infty$ have no rule.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lim_{n \to \infty} a_n$ | the limit of a convergent sequence | @sec:seq-limit-definition |
| $(a_n) \to L$ | tends to, as a sequence tends to its limit | @sec:seq-limit-definition |
| $\infty$ | infinity, in the limit of a sequence that tends to infinity; not a real number | @sec:seq-infinity |
