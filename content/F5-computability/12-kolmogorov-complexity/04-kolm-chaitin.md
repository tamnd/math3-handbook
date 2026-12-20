---
title: Chaitin's incompleteness theorem
---

The search of @thm:kolm-uncomputable can look through proofs instead of values of $g$. Then it shows that a theory can prove $C(x) > L$ only for small $L$.

## Complexity in arithmetic

The set $\{ (n, L) : C(\mathrm{str}(n)) \le L \}$ is c.e. by @prop:kolm-from-above. By @thm:ginc-ce-sigma-one a $\Sigma_1$ formula $\kappa(u, v)$ of $\mathcal{L}_A$ defines it in $\mathfrak{N}$. We fix $\kappa$, and we read the sentence $\neg \kappa(\bar{n}, \bar{L})$ as "$C(x) > L$" for $x = \mathrm{str}(n)$. It is true exactly when $C(x) > L$.

::: theorem thm:kolm-chaitin (Chaitin's incompleteness theorem)
Let $T \supseteq \mathsf{Q}$ be a consistent theory in $\mathcal{L}_A$ with a c.e. set of axioms. There is a number $L_T$ such that $T$ proves no sentence $\neg \kappa(\bar{n}, \bar{L})$ with $L \ge L_T$. Yet $C(x) > L_T$ for all but finitely many strings $x$.
:::

::: proof
First, each theorem $\neg \kappa(\bar{n}, \bar{L})$ of $T$ is true. If it were false, $\kappa(\bar{n}, \bar{L})$ would be a true $\Sigma_1$ sentence, so $\mathsf{Q}$ would prove it (@thm:ginc-sigma-one-complete), and so would $T$. Then $T$ would be inconsistent.

The theorems of $T$ form a c.e. set (@thm:cenum-theories). Let $M_T$ be the machine that on $p$ sets $L = \mathrm{num}(p)$, lists the theorems of $T$, and stops at the first theorem $\neg \kappa(\bar{n}, \bar{m})$ with $m \ge L$. It prints $\mathrm{str}(n)$. Let $c_T = c_{M_T}$ be the constant of @thm:kolm-invariance, and let $L_T$ be the least $L$ with $L \ge \log_2(L + 1) + c_T$.

Suppose that $T$ proves some $\neg \kappa(\bar{n}, \bar{m})$ with $m \ge L_T$. Then $M_T$ halts on $\mathrm{str}(L_T)$ and prints a string $x$ for which $T$ proves $C(x) > m'$ with $m' \ge L_T$. By the first paragraph $C(x) > m' \ge L_T$. But
$$ C(x) \le C_{M_T}(x) + c_T \le |\mathrm{str}(L_T)| + c_T \le \log_2(L_T + 1) + c_T \le L_T , $$
a contradiction. Last, at most $2^{L_T + 1} - 1$ strings have $C(x) \le L_T$, since each has a description of length at most $L_T$.
:::

@fig:kolm-chaitin draws the theorem. For each length $n$ the values $C(x)$ lie below $n + c$, and more than half of them lie at $n - 1$ or above (@thm:kolm-incompressible with $c = 1$). The theorems of $T$ about $C$ all lie below the line $L_T$, while the values of $C$ go on up.

::: figure fig:kolm-chaitin {fig=f5-kolm-chaitin width=0.9}
The values of $C(x)$ against $n = |x|$. They lie below the line $n + c$, and at least half of the strings of each length lie above the line $n - 1$. A consistent c.e. theory $T \supseteq \mathsf{Q}$ proves "$C(x) > L$" only below the line $L_T$. Above it every true statement "$C(x) > L_T$" is unprovable in $T$.
:::

## Two kinds of incompleteness

Kleene's form of Gödel's theorem (@thm:ginc-undecidable) gives, for each such $T$, a sentence that $T$ neither proves nor refutes. Chaitin's theorem names a whole family [@chaitin1974]. For every string $x$ with $C(x) > L_T$, and all but finitely many strings are such, the true $\Pi_1$ sentence "$C(x) > L_T$" is unprovable. In particular $T$ proves of no string of length $L_T$ or more that it is incompressible.

The proofs differ in their paradox. Chapter 9 turns the liar, "this sentence is not provable", into a sentence about programs. Chaitin turns Berry's paradox into a bound on what $T$ can certify. One should not read $L_T$ as the exact amount of information in the axioms of $T$. The constant depends on $U$, on $\kappa$ and on the program that lists the theorems, and a weaker theory can have a larger $L_T$ than a stronger one.

::: check chk:kolm-chaitin
1. Where does the proof use that $T$ contains $\mathsf{Q}$?
2. Can $T$ prove $C(x) > 3$ for some $x$, if $L_T > 3$?
3. Why can we not compute $L_T$ from $T$ and then list the strings with $C(x) > L_T$?
:::
