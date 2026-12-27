---
title: Summary
---

- A guess with the error $e$ among $k$ letters leaves at most $h(e) + e \log (k - 1)$ bits of uncertainty (@thm:cnvs-fano). For $M$ equally likely values the error is at least $1 - \frac{I + 1}{\log M}$ (@cor:cnvs-uniform-guess).
- Two laws on $k$ letters with the distance $t$ have entropies that differ by at most $h(t) + t \log (k - 1)$ (@thm:cnvs-continuity). The proof uses a best coupling (@lem:cnvs-best-coupling).
- For a fixed encoder and equally likely messages the best decoder takes a message that gives the output the largest chance (@prop:cnvs-ml).
- *Weak converse.* Each code of the rate $R$ and the length $n$ has an average error of at least $1 - \frac CR - \frac1{nR}$ (@thm:cnvs-weak-converse). The bits have an error $b$ with $R (1 - h(b)) \le C$ (@prop:cnvs-bit-error).
- With feedback the same bound holds (@thm:cnvs-feedback). Feedback makes codes simpler, and for channels with memory it can raise the capacity.
- *Strong converse.* Above capacity the best chance of success goes to 0 as $n$ grows (@thm:cnvs-strong-converse). The proof counts disjoint sets of output words.
- An estimator that is always close would identify one of $M$ separated laws. So its worst mean error is at least $s \, (1 - \frac{I + 1}{\log M})$ (@thm:cnvs-minimax). For $d \ge 23$ coins with $n$ tosses each the error is of the order $\frac d{\sqrt n}$ (@ex:cnvs-coins).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi_k(e)$ | Fano's bound $h(e) + e \log (k - 1)$ | @sec:cnvs-inequality |
| $D_m$ | the set of the output words that the decoder turns into $m$ | @sec:cnvs-codes |
| $\lambda_m$ | the error of the message $m$ | @sec:cnvs-codes |
| $i(x; y)$ | the logarithm of $W(y \mid x) / q^*(y)$ | @sec:cnvs-strong-converse |
| $V$ | the largest variance of $i(x; Y)$ over the inputs $x$ | @sec:cnvs-strong-converse |
