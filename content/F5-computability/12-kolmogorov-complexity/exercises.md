---
title: Exercises
---

::: exercise exr:kolm-zeros {level=1}
Show that $C(0^n) \le \log_2(n + 1) + c$ for a constant $c$ and all $n$. Compute $C_D(0^{16})$.
:::

::: exercise exr:kolm-count-short {level=1}
How many strings have length less than $n$? How many have length at most $n$?
:::

::: exercise exr:kolm-go-program {level=1}
Write a short Go program that prints $(01)^{4096}$, the pattern of length $8192$. Compare its length in bits with $C_D$ and with the bound from `compress/flate` of @sec:kolm-uses. Why are all three upper bounds on $C$, up to constants?
:::

::: exercise exr:kolm-reverse {level=1}
Show that $C(x^R) \le C(x) + c$, where $x^R$ is $x$ reversed. Deduce that $|C(x^R) - C(x)| \le c$.
:::

::: exercise exr:kolm-double {level=2}
Show that $C(xx) \le C(x) + c$ for a constant $c$ and all $x$.
:::

::: exercise exr:kolm-half {level=2}
Show that more than half of the strings of length $n$ satisfy $C(x) \ge n - 1$.
:::

::: exercise exr:kolm-not-monotone {level=2}
Show that $C$ does not grow with the length: there are strings $x, y$ with $|x| < |y|$ and $C(x) > C(y)$.
:::

::: exercise exr:kolm-prefix-code {level=2}
For a number $n$ let $d(n) = \widehat{\ell} \, \mathrm{str}(n)$, where $\ell = |\mathrm{str}(n)|$ and $\widehat{\ell}$ is the code of $\mathrm{str}(\ell)$. Show that these strings form a prefix-free set, and that $|d(n)| \le \log_2(n + 1) + 2 \log_2(\log_2(n + 1) + 1) + 1$.
:::

::: exercise exr:kolm-pair {level=2}
Show that $C(xy) \le C(x) + C(y) + 2 \log_2(C(x) + 1) + c$.
:::

::: exercise exr:kolm-k-upper {level=2}
Show that $K(x) \le |x| + 2 \log_2(|x| + 1) + c$.
:::

::: exercise exr:kolm-immune {level=3}
Show that no infinite c.e. set of strings consists of incompressible strings. Deduce that $\{ x : C(x) < |x| \}$ is simple (@def:tdeg-simple).
:::

::: exercise exr:kolm-partial {level=3}
Let $g$ be a partial computable function from strings to $\mathbb{N}$ with $g(x) \le C(x)$ wherever $g(x)$ is defined. Show that $g$ is bounded on its domain.
:::

::: exercise exr:kolm-kraft-converse {level=3}
Let $\ell_0 \le \ell_1 \le \cdots$ be a computable sequence of positive integers with $\sum_i 2^{-\ell_i} \le 1$. Build a prefix-free machine $M$ with $K_M(\mathrm{str}(i)) \le \ell_i$ for every $i$. Use the construction of @prop:grd-kraft.
:::

::: exercise exr:kolm-omega-degree {level=3}
Let $A = \{ i : \omega_i = 1 \}$ be the set of the positions of the bits $1$ of $\Omega$. Show that $A \equiv_T K$ (@def:ahier-turing-reducible).
:::

::: exercise exr:kolm-kolmogorov1965 {level=4 source=kolmogorov1965}
Read Kolmogorov's paper. He compares three ways to define the quantity of information: combinatorial, probabilistic and algorithmic. State each, and explain why he prefers the third.
:::

::: exercise exr:kolm-chaitin1974 {level=4 source=chaitin1974}
Read Chaitin's paper. How does he measure the information in a formal system, and which form of @thm:kolm-chaitin does he prove? Compare his bound with the constant $L_T$ of the text.
:::

::: exercise exr:kolm-compute {level=2 compute=true}
Use the Go package `examples/F5/kolm`.

1. Run `Upper` on `Pattern(n)`, `PiBits(n)` and `Flips(n)` for $n = 64$ and $n = 8192$. Which bound is better for which string, and why?
2. Run `Count(n, c)` for $n \le 16$ and $c \le 4$, and check each count against the bound $2^{n - c} - 1$. For which $n$ is `Count(n, 0)` zero, and why?
3. Run `OmegaStages(1024)`. At which stages does $\Omega_{H, s}$ first reach $3/4$ and $7/8$?
:::

::: exercise exr:kolm-lean {level=2 lean=true}
In Lean with Mathlib, prove `∑ k ∈ Finset.range n, 2 ^ k < 2 ^ n` for every natural number `n`, using `Nat.geomSum_eq`. Which step of @thm:kolm-incompressible does this check?
:::

::: lean exr:kolm-lean
:::
