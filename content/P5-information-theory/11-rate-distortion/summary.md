---
title: Summary
---

- A distortion function $d$ says how much a wrong answer hurts. $R(D)$ is the least information $I(p, W)$ over all test channels with a mean distortion of at most $D$. It is convex and continuous, and it does not increase (@thm:ratd-function).
- *Two formulas.* A coin with the chance $p \le \frac12$ has $R(D) = h(p) - h(D)$ for $D \le p$ (@thm:ratd-binary). A uniform letter on $m \ge 2$ values has $R(D) = \log m - h(D) - D \log (m - 1)$ for $D \le 1 - \frac1m$ (@prop:ratd-uniform).
- *Converse.* No code with a mean distortion of at most $D$ has a rate below $R(D)$, for any length (@thm:ratd-converse).
- *Rate distortion theorem.* Every rate above $R(D)$ is enough for long words (@thm:ratd-coding). The code is a random table of answers, and one of its rows fits nearly always.
- *Normal source.* For the squared error, $R(D) = \frac12 \log \frac{\sigma^2}D$ for $D \le \sigma^2$. One more bit divides the error by 4 (@thm:ratd-gaussian).
- For any finite table of distortions an iteration finds $R(D)$, one slope after the other, and it gives an upper and a lower bound in each step (@thm:ratd-blahut, @thm:ratd-kkt).
- For a normal source a fine grid with an ideal code loses about 0.2546 bits for each number against $R(D)$ (@prop:ratd-quarter-bit). Lloyd's steps never raise the error, but they can stop too early (@prop:ratd-lloyd).
- *Separation.* A source can go through a channel with a mean distortion near $D$ if $R(D) < C$, and not if $R(D) > C$ (@thm:ratd-separation).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d(x, \hat x)$ | the distortion of the answer $\hat x$ for the letter $x$ | @sec:ratd-function |
| $R(D)$ | the rate distortion function | @sec:ratd-function |
| $D_{\min}$, $D_{\max}$ | the least possible distortion, and the distortion of the best constant answer | @sec:ratd-function |
| $d(p, W)$ | the mean distortion of the test channel $W$ | @sec:ratd-function |
| $T^n$ | the set of the distortion typical pairs of words | @sec:ratd-coding |
| $A(s)$ | the least value of $I(p, W) + s \, d(p, W)$ | @sec:ratd-computing |
| $Z_r(x)$, $F(r)$ | the sum and the function of an answer law $r$ | @sec:ratd-computing |
| $W^r$ | the test channel that belongs to $r$ | @sec:ratd-computing |
| $c_r(\hat x)$ | the factor of the answer $\hat x$ in one step | @sec:ratd-computing |
| $H_\Delta$, $D_\Delta$ | the entropy and the squared error of a grid of the width $\Delta$ | @sec:ratd-quantizers |
| $D^*$ | the least distortion that a channel allows | @sec:ratd-separation |
