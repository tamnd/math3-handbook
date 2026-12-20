---
title: Complexity is not computable
---

Berry's paradox asks for "the least number that cannot be named in fewer than twenty words". That phrase names it in fewer than twenty words. Russell printed the paradox in 1906 and credited it to G. G. Berry, a librarian at Oxford. "Named" is too vague for a proof, but "printed by a program of length $\ell$" is not, and the paradox becomes a theorem.

::: theorem thm:kolm-uncomputable ($C$ is not computable)
Let $g$ be a total computable function from strings to $\mathbb{N}$ with $g(x) \le C(x)$ for every $x$. Then $g$ is bounded. In particular, $C$ is not computable.
:::

::: proof
Suppose that $g$ is unbounded. Let $B$ be the machine that on $p$ sets $L = \mathrm{num}(p)$, runs through the strings $x$ in order, and prints the first $x$ with $g(x) > L$. Since $g$ is total and unbounded, $B$ is total. Let $x_L = B(\mathrm{str}(L))$. Then
$$ L < g(x_L) \le C(x_L) \le C_B(x_L) + c_B \le |\mathrm{str}(L)| + c_B \le \log_2(L + 1) + c_B $$
by @thm:kolm-invariance. This fails once $L \ge \log_2(L + 1) + c_B$, which holds for all large $L$. So $g$ is bounded. $C$ itself is unbounded by @thm:kolm-incompressible, so it is not computable.
:::

The machine $B$ is the paradox: it prints a string of complexity above $L$, and its program has about $\log_2 L$ bits. @fig:kolm-berry plots the two sides of the inequality.

::: figure fig:kolm-berry {fig=f5-kolm-berry width=0.9}
Left: the program that searches for the first string $x$ with $g(x) > L$, made of the code of $B$ and the number $L$ in binary. Right: the line $L$ and the curve $\log_2(L + 1) + c_B$ for one value of $c_B$. Past their meeting point $L_B$ the string found would have $C(x) > L$ and a description shorter than $L$.
:::

So no program computes a lower bound of $C$ that grows. Upper bounds are another matter. Run $U$ on all short programs at once; whenever one halts with output $x$, its length is an upper bound for $C(x)$.

::: proposition prop:kolm-from-above ($C$ is computable from above)
Let $c$ be the constant of @prop:kolm-upper, and let $C_s(x)$ be the least $|p|$ over the $p$ with $|p| \le |x| + c$ on which $U$ halts with output $x$ within $s$ steps, or $|x| + c$ if there is none. Then $C_s(x)$ is computable in $s$ and $x$, it does not increase with $s$, and $C(x) = \lim_{s \to \infty} C_s(x)$. Hence:

1. $C$ is limit computable (@def:ahier-limit-computable);
2. the set $\{ (x, L) : C(x) \le L \}$ is c.e., as a set of pairs $(\mathrm{num}(x), L)$ via the pairing function (@alg:rgm-pair), and so is the set of the strings $x$ with $C(x) < |x|$;
3. $C \le_T K$: to find $C(x)$, ask for $L = 0, 1, 2, \dots$ whether $(x, L)$ lies in the set of part 2.
:::

::: proof
There are finitely many $p$ with $|p| \le |x| + c$, and a run of $U$ for $s$ steps is a computation. More steps give more halting programs, so $C_s(x)$ does not increase. A shortest description of $x$ has length at most $|x| + c$, and its run halts within some number $s_0$ of steps, so $C_s(x) = C(x)$ for $s \ge s_0$. For part 2, $C(x) \le L$ exactly when $C_s(x) \le L$ for some $s$, which is form 4 of @thm:cenum-equivalent-forms. The strings with $C(x) < |x|$ are the $x$ with $(x, |x| - 1)$ in this set. For part 3, every c.e. set is $1$-reducible to $K$ (@exr:rice-k-complete), so each question is a question to $K$, and the first $L$ with the answer yes is $C(x)$.
:::

Each guess $C_s(x)$ can only move down, but no program knows when it has reached its limit. If it did, $C$ would be computable. The incompressible strings form an infinite set, one or more of each length, whose complement is c.e. by part 2. @exr:kolm-immune shows that this set has no infinite c.e. subset. So the strings $x$ with $C(x) < |x|$ form a natural simple set in the sense of @def:tdeg-simple.

::: check chk:kolm-uncomputable
1. In the proof of @thm:kolm-uncomputable, where is it used that $g$ is total?
2. Is $x \mapsto \min(C(x), 5)$ computable? Does your answer contradict @thm:kolm-uncomputable?
3. Is $\{ x : C(x) \ge |x| \}$ decidable? Is it c.e.?
:::
