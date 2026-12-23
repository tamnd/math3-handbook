---
title: The limit lemma
---

A second description of the $\Delta_2$ sets needs no oracle: a program guesses, and changes its mind finitely often.

::: definition def:ahier-limit-computable (Limit computable)
A total function $f \colon \mathbb{N} \to \mathbb{N}$ is **limit computable** if there is a total computable $g \colon \mathbb{N}^2 \to \mathbb{N}$ with $f(x) = \lim_{s \to \infty} g(x, s)$ for every $x$. A set is limit computable if its indicator function is.
:::

::: lean def:ahier-limit-computable
:::

The halting set is limit computable. Let $g(e, s) = 1$ if $P_e$ halts on $e$ within $s$ steps, and $g(e, s) = 0$ otherwise. The guess changes at most once, and its limit is $\chi_K(e)$.

::: theorem thm:ahier-limit (Limit lemma) {lean="none: the proof needs the use principle, which this library has not stated yet"}
For a set $A \subseteq \mathbb{N}$ the following are equivalent:

1. $A$ is $\Delta_2$;
2. $A \le_T \emptyset'$;
3. $A$ is limit computable.
:::

::: proof
($1 \Leftrightarrow 2$) This is part 3 of @thm:ahier-post for $n = 1$.

($2 \Rightarrow 3$) By @prop:ahier-empty-jump and @prop:ahier-preorder, $A \le_T K$; let oracle program $e$ compute $\chi_A$ with the oracle $K$. Let $K[s]$ be the set of $d < s$ such that $P_d$ halts on $d$ within $s$ steps. These finite sets increase with union $K$. Let $g(x, s)$ be the output of program $e$ on $x$ with the oracle $K[s]$ if it halts within $s$ steps, and $0$ otherwise. Fix $x$. The run with the oracle $K$ halts in some $t$ steps and asks only about numbers below some $u$. There is an $s_0 \ge t$ with $K[s] \cap \{ 0, \dots, u - 1 \} = K \cap \{ 0, \dots, u - 1 \}$ for all $s \ge s_0$. For such $s$, $g(x, s) = \chi_A(x)$ by @prop:ahier-use.

($3 \Rightarrow 1$) If $\chi_A = \lim_s g(\cdot, s)$, then
$$ x \in A \iff \exists s \, \forall t \ge s \; g(x, t) = 1, \qquad x \notin A \iff \exists s \, \forall t \ge s \; g(x, t) = 0 . $$
So $A$ is $\Sigma_2$ and $\Pi_2$.
:::

## Guesses for a $\Pi_2$ set

$\mathrm{Tot}$ is not $\Delta_2$ (@sec:ahier-post), so no guess for it converges. It has a guess of another kind. Let $\ell(e, s)$ be the largest $n \le s$ such that $P_e$ halts within $s$ steps on each input $x < n$. A stage $s \ge 1$ is expansionary if $\ell(e, s) > \ell(e, s - 1)$.

::: algorithm alg:ahier-limit (Guess for totality)
Input: a program $P_e$ and a stage $s$. Output: $1$ or $0$.

1. Compute $\ell(e, s)$ and $\ell(e, s - 1)$, running $P_e$ on the inputs $0, 1, 2, \dots$ until one does not halt in time.
2. Output $1$ if $s \ge 1$ and $\ell(e, s) > \ell(e, s - 1)$, and $0$ otherwise.
:::

```go file=examples/F5/hier/limit.go region=guess
if s > 0 && Length(p, s) > Length(p, s-1) {
    return 1
}
return 0
```

::: proposition prop:ahier-expansionary (Expansionary stages) {lean="none: the proof is long and is left to a later pass"}
$e \in \mathrm{Tot}$ if and only if the guess of @alg:ahier-limit is $1$ at infinitely many stages.
:::

::: proof
The length $\ell(e, s)$ never decreases in $s$. If $P_e$ is total and $n$ is given, let $s \ge n$ bound the halting times on the inputs below $n$. Then $\ell(e, s) \ge n$, so $\ell$ is unbounded and rises at infinitely many stages. If $P_e$ does not halt on $x_0$, then $\ell(e, s) \le x_0$, so it rises at most $x_0$ times.
:::

This is the $\Pi_2$ form $\forall s \, \exists t > s \, g(e, t) = 1$. @fig:ahier-limit compares the two kinds of guess. The count-down program $P_{1298} = \mathrm{dec}(1, 3), \mathrm{dec}(0, 1)$ halts on $x$ after $2x + 1$ steps, so its guess is $1$ at the odd stages. The program `Three` $= \mathrm{dec}(1, 5), \mathrm{dec}(1, 5), \mathrm{dec}(1, 5), \mathrm{dec}(0, 4)$ halts on $0$, $1$ and $2$ after $1$, $2$ and $3$ steps and loops on larger inputs.

::: figure fig:ahier-limit {fig=f5-ahier-limit width=1.0}
Top: guesses for $e \in K$; $P_2$ switches to $1$ at stage $1$, $P_{374}$ at stage $749$, and $P_{22}$ stays at $0$. Bottom: guesses for totality for $P_{1298}$ and `Three`.
:::

::: check chk:ahier-limit
1. Give a guess for $\overline{K}$. How often can it change?
2. What is $\ell(22, s)$ for $P_{22} = \mathrm{dec}(0, 1)$?
3. Why does the proof of @thm:ahier-limit choose $s_0 \ge t$?
:::
