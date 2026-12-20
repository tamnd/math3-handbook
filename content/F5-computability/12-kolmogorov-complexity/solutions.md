---
title: Solutions
---

## Check yourself

::: answer chk:kolm-descriptions
1. $11$ is $1011$ in binary, so $\mathrm{str}(10) = 011$. $\mathrm{num}(110) = 1110_2 - 1 = 13$. The code is $\hat{s} = 111 \, 0 \, 110$.
2. In $0 \, 100 \, 1$ the code $100$ gives $s = 0$ and $\mathrm{num}(s) = 1$, so $D$ prints $1$ once. In $0 \, 10$ the code announces one bit of $s$ and the program ends first, so $D$ has no output.
3. A machine $M$ that prints a fixed string $x$ with $C(x) > 0$ on the empty program has $C_M(x) = 0 < C(x)$.
:::

::: answer chk:kolm-incompressible
1. At most $2^{15} - 1 = 32767$, the number of descriptions of length less than $15$.
2. For each $n$ some string has $C(x) \ge n$.
3. A program $0 \, \hat{s} \, u$ with $k = \mathrm{num}(s)$ copies has length $2 + 2 \lfloor \log_2(k + 1) \rfloor + n/k$, which is $4 + n/2$ for $k = 2$ and at least $6 + n/k$ for $k \ge 3$. For each $n \le 9$ and each divisor $k$ of $n$ this is at least $n$.
:::

::: answer chk:kolm-uncomputable
1. In the claim that $B$ is total: an undefined $g(x)$ would stop the search forever.
2. Yes. At most $31$ strings have $C(x) < 5$, so a finite table computes it. It is bounded, so there is no contradiction.
3. Neither. Its complement is c.e. by @prop:kolm-from-above, so if it were c.e. it would be decidable (@thm:cenum-complement). If it were decidable, it would be an infinite c.e. set of incompressible strings, against @exr:kolm-immune.
:::

::: answer chk:kolm-chaitin
1. In the first paragraph: $T$ proves what $\mathsf{Q}$ proves.
2. It may. The theorem says nothing about $L < L_T$.
3. The proof shows that $M_T$ runs forever on $\mathrm{str}(L_T)$: there is no theorem for it to find.
:::

::: answer chk:kolm-prefix
1. Yes. The sum is $\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{8} = 1$.
2. If $M_e(p) = p$ for all $p$, then $U$ halts on $\hat{e} \, 0$ and on $\hat{e} \, 00$.
3. Part 1 needs $r = a < \Omega_M$. If $\Omega_M = a$, the stages might stay below $a$ forever.
:::

::: answer chk:kolm-uses
1. Then every $n$ has a description of about $2k \log_2 \log_2 n$ bits, far shorter than $\mathrm{str}(n)$.
2. Then the cut falls in the block of $0$s, so the pasted word is $x \, 0^{2n} \, y^R$, which is not a palindrome when $y \ne x$.
3. No. The digits of $\pi$ defeat `compress/flate` but have small $C$.
:::

## Exercises

::: solution exr:kolm-zeros
The machine $M(p) = 0^{\mathrm{num}(p)}$ prints $0^n$ on $\mathrm{str}(n)$, so $C_M(0^n) = \lfloor \log_2(n + 1) \rfloor$. Apply @thm:kolm-invariance. `DescribeD` gives $C_D(0^{16}) = 10$, with the program $0 \, 1110001 \, 00$: eight copies of $00$.
:::

::: solution exr:kolm-count-short
There are $2^k$ strings of length $k$, so $1 + 2 + \dots + 2^{n - 1} = 2^n - 1$ have length less than $n$, and $2^{n + 1} - 1$ have length at most $n$.
:::

::: solution exr:kolm-go-program
```go
package main

import (
	"fmt"
	"strings"
)

func main() { fmt.Print(strings.Repeat("01", 4096)) }
```

This file has $98$ bytes, or $784$ bits, against $C_D = 28$ and $8 \cdot 14 = 112$ bits from `compress/flate`. The Go toolchain, $D$ and the decompressor are machines, so @thm:kolm-invariance turns each length into a bound on $C$, with its own constant.
:::

::: solution exr:kolm-reverse
Apply part 2 of @prop:kolm-upper to $f(x) = x^R$. Since $(x^R)^R = x$, the same bound holds the other way.
:::

::: solution exr:kolm-double
Apply part 2 of @prop:kolm-upper to $f(x) = xx$.
:::

::: solution exr:kolm-half
For $n \ge 1$ take $c = 1$ in @thm:kolm-incompressible: at least $2^n - 2^{n - 1} + 1 = 2^{n - 1} + 1$ strings have $C(x) \ge n - 1$. For $n = 0$ the one string $\varepsilon$ qualifies.
:::

::: solution exr:kolm-not-monotone
Let $x$ be incompressible of length $m$ and $y = 0^{m + 1}$. Then $C(y) \le \log_2(m + 2) + c$ by @exr:kolm-zeros, and this is less than $m \le C(x)$ for large $m$.
:::

::: solution exr:kolm-prefix-code
A reader decodes $\widehat{\ell}$, which ends at a place it can find, and then reads $\ell$ bits. If $d(n)$ is a prefix of $d(n')$, the two codes of lengths agree, since codes are prefix-free, so $\ell = \ell'$ and $\mathrm{str}(n) = \mathrm{str}(n')$. The length is $2 \lfloor \log_2(\ell + 1) \rfloor + 1 + \ell$ with $\ell \le \log_2(n + 1)$.
:::

::: solution exr:kolm-pair
Let $M$ read $\widehat{m}$, then $m$ bits $p$, and take the rest as $q$. It prints $U(p) \, U(q)$. With $p$ and $q$ shortest descriptions of $x$ and $y$, the program has length $C(x) + C(y) + 2 \lfloor \log_2(C(x) + 1) \rfloor + 1$. Apply @thm:kolm-invariance.
:::

::: solution exr:kolm-k-upper
Let $M$ read $\widehat{\ell}$ and then $\ell$ bits $u$, print $u$, and have no output on any other string. By @exr:kolm-prefix-code its domain is prefix-free, and $K_M(x) = |x| + 2 \lfloor \log_2(|x| + 1) \rfloor + 1$. Apply the invariance of $K$ in @sec:kolm-prefix.
:::

::: solution exr:kolm-immune
Suppose an infinite c.e. set $A$ of incompressible strings exists. Let $B$ on $p$ set $L = \mathrm{num}(p)$, list $A$, and print the first member $x$ with $|x| > L$. Only finitely many strings have length at most $L$, so $B$ is total. Then $L < |x| \le C(x) \le \log_2(L + 1) + c_B$, which fails for large $L$. The set $\{ x : C(x) < |x| \}$ is c.e. by @prop:kolm-from-above, via $\mathrm{num}$. Its complement is infinite by @thm:kolm-incompressible and contains no infinite c.e. set, so it is simple.
:::

::: solution exr:kolm-partial
Suppose that $g$ is unbounded on its domain. Let $B$ on $p$ set $L = \mathrm{num}(p)$, run $g$ on all strings by dovetailing (@alg:halt-dovetail), and print the first $x$ found with $g(x) > L$. Then $B$ is total, and the proof of @thm:kolm-uncomputable gives a contradiction.
:::

::: solution exr:kolm-kraft-converse
Let $c_i = \sum_{j < i} 2^{-\ell_j}$, a rational computable from $i$, and let $p_i$ be the first $\ell_i$ binary digits of $c_i$. As in @prop:grd-kraft, $c_i$ is a multiple of $2^{-\ell_i}$, the intervals $[c_i, c_i + 2^{-\ell_i})$ are disjoint, and no $p_i$ is a prefix of another. The $\ell_i$ grow without bound, since the sum is finite. So $M$ on $p$ can compute $p_0, p_1, \dots$ until $\ell_i > |p|$, print $\mathrm{str}(i)$ if $p = p_i$, and run forever otherwise.
:::

::: solution exr:kolm-omega-degree
$K \le_T A$: with the $g$ of @sec:kolm-prefix, $e \in K$ exactly when $V$ halts on $\widehat{g(e)}$. Ask $A$ for the first $|\widehat{g(e)}|$ bits of $\Omega$ and use part 3 of @thm:kolm-omega-halting. $A \le_T K$: let $a$ be the first $i$ bits of $\Omega$ as a binary fraction. Since $\Omega$ is irrational, $a < \Omega < a + 2^{-i}$, so the first $i$ bits of $\Omega_{V, s}$ equal those of $\Omega$ for all large $s$. So $A$ is limit computable, and $A \le_T \emptyset'$ by @thm:ahier-limit. Last, $\emptyset' \equiv_T K$ by @prop:ahier-empty-jump.
:::

::: solution exr:kolm-kolmogorov1965
Combinatorial: an element of a finite set $A$ carries $\log_2 |A|$ bits. Probabilistic: Shannon's entropy of a random variable. Algorithmic: the length of a shortest program for the object, for an optimal method. Kolmogorov prefers the third because it measures one object and needs no probability distribution.
:::

::: solution exr:kolm-chaitin1974
Chaitin measures a formal system by the size of a program that lists its theorems. A system of size $n$ proves "$C(x) > L$" only for $L < n + c$, with $c$ independent of the system. In the text $L_T$ exceeds $c_T = |\hat{e}|$, for an index $e$ of $M_T$, by about $\log_2 c_T$.
:::

::: solution exr:kolm-compute
1. The pairs $(C_D, 8 \cdot \text{flate})$ for the pattern, $\pi$ and the flips are $(14, 72)$, $(65, 120)$, $(65, 112)$ for $n = 64$, and $(28, 112)$, $(8193, 8272)$, $(8193, 8272)$ for $n = 8192$. $D$ wins every time: its literal costs one extra bit, while `compress/flate` adds headers.
2. Every count lies below its bound. `Count(n, 0)` is zero for $n \le 9$, by @chk:kolm-incompressible.
3. $\Omega_{H, s}$ first reaches $3/4$ at $s = 3$ and $7/8$ at $s = 8$.
:::

::: solution exr:kolm-lean
```lean
example (n : ℕ) : ∑ k ∈ Finset.range n, 2 ^ k < 2 ^ n := by
  rw [Nat.geomSum_eq (le_refl 2) n]
  have h : 1 ≤ 2 ^ n := Nat.one_le_two_pow
  omega
```

`Nat.geomSum_eq` turns the sum into $(2^n - 1)/(2 - 1)$, and `omega` finishes with $1 \le 2^n$. This is the count at the start of @sec:kolm-incompressible: fewer programs are shorter than $n$ than there are strings of length $n$.
:::
