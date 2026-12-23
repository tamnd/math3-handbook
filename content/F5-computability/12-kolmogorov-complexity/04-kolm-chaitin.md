---
title: Chaitin's incompleteness theorem
---

The search of @thm:kolm-uncomputable can look through proofs instead of values of $g$. Then it shows that a theory can prove $C(x) > L$ only for small $L$.

## Complexity in arithmetic

The set $\{ (n, L) : C(\mathrm{str}(n)) \le L \}$ is c.e. by @prop:kolm-from-above. By @thm:ginc-ce-sigma-one a $\Sigma_1$ formula $\eta(u, v)$ of $\mathcal{L}_A$ defines it in $\mathfrak{N}$. We fix $\eta$, and we read the sentence $\neg \eta(\bar{n}, \bar{L})$ as "$C(x) > L$" for $x = \mathrm{str}(n)$. It is true exactly when $C(x) > L$.

::: theorem thm:kolm-chaitin (Chaitin's incompleteness theorem) {lean="none: Mathlib has no proof system for first order logic"}
Let $T \supseteq \mathsf{Q}$ be a consistent theory in $\mathcal{L}_A$ with a c.e. set of axioms. There is a number $L_T$ such that $T$ proves no sentence $\neg \eta(\bar{n}, \bar{L})$ with $L \ge L_T$. Yet $C(x) > L_T$ for all but finitely many strings $x$.
:::

::: proof
First, each theorem $\neg \eta(\bar{n}, \bar{L})$ of $T$ is true. If it were false, $\eta(\bar{n}, \bar{L})$ would be a true $\Sigma_1$ sentence, so $\mathsf{Q}$ would prove it (@thm:ginc-sigma-one-complete), and so would $T$. Then $T$ would be inconsistent.

The theorems of $T$ form a c.e. set (@thm:cenum-theories). Let $M_T$ be the machine that on $p$ sets $L = \mathrm{num}(p)$, lists the theorems of $T$, and stops at the first theorem $\neg \eta(\bar{n}, \bar{m})$ with $m \ge L$. It prints $\mathrm{str}(n)$. Let $c_T = c_{M_T}$ be the constant of @thm:kolm-invariance, and let $L_T$ be the least $L$ with $L \ge \log_2(L + 1) + c_T$.

Suppose that $T$ proves some $\neg \eta(\bar{n}, \bar{m})$ with $m \ge L_T$. Then $M_T$ halts on $\mathrm{str}(L_T)$ and prints a string $x$ for which $T$ proves $C(x) > m'$ with $m' \ge L_T$. By the first paragraph $C(x) > m' \ge L_T$. But
$$ C(x) \le C_{M_T}(x) + c_T \le |\mathrm{str}(L_T)| + c_T \le \log_2(L_T + 1) + c_T \le L_T , $$
a contradiction. Last, at most $2^{L_T + 1} - 1$ strings have $C(x) \le L_T$, since each has a description of length at most $L_T$.
:::

@fig:kolm-chaitin draws the theorem. For each length $n$ the values $C(x)$ lie on or below the line $n + c$, and more than half of them lie at $n - 1$ or above (@thm:kolm-incompressible with $c = 1$). The theorems of $T$ about $C$ all lie below the line $L_T$, while the values of $C$ go on up.

::: figure fig:kolm-chaitin {fig=f5-kolm-chaitin width=0.9}
The values of $C(x)$ against $n = |x|$. They lie on or below the line $n + c$, and more than half of the strings of each length lie on or above the line $n - 1$. A consistent c.e. theory $T \supseteq \mathsf{Q}$ proves "$C(x) > L$" only below the line $L_T$. Above it every true statement "$C(x) > L_T$" is unprovable in $T$.
:::

## Two kinds of incompleteness

Kleene's theorem (@thm:ginc-undecidable) shows that each such $T$ leaves some sentence undecided. Chaitin's theorem gives a whole family [@chaitin1974]: the true $\Pi_1$ sentences "$C(x) > L_T$", one for all but finitely many $x$, are all unprovable. So $T$ proves of no string of length $L_T + 1$ or more that it is incompressible.

Kleene's proof in Chapter 9 starts from the recursively inseparable sets of Chapter 8 (@thm:cenum-inseparable), and Chaitin's from Berry's paradox. One should not read $L_T$ as the exact information in the axioms of $T$. It depends on $U$, on $\eta$ and on the program that lists the theorems.

::: check chk:kolm-chaitin
1. Where does the proof use that $T$ contains $\mathsf{Q}$?
2. Can $T$ prove $C(x) > 3$ for some $x$, if $L_T > 3$?
3. $M_T$ searches for a string that $T$ proves to have complexity above $L_T$. Why does this not make $T$ inconsistent?
:::
