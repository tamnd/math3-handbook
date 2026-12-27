---
title: From characteristic p to characteristic 0
---

A sentence about polynomials is true over $\mathbb{C}$ exactly when it is true over the algebraic closures of almost all finite fields. This is the **Lefschetz principle** in the form that logic proves. F2 proves four equivalent forms of it (@lem:dfn-lefschetz). This section adds a fifth form with ultraproducts, gives an example of what it does not say, and uses it with compactness to bound degrees.

## Five forms

In this section $\overline{\mathbb{F}_p}$ is an algebraic closure of $\mathbb{F}_p$, and $\mathcal{P}$ is the set of the primes.

::: theorem thm:acfm-lefschetz (The Lefschetz principle)
For each sentence $\sigma$ of $\mathcal{L}_{\mathrm{ring}}$ these statements are equivalent.

1. $\mathbb{C} \models \sigma$.
2. $\operatorname{ACF}_0 \models \sigma$.
3. There is a number $N$ such that $\operatorname{ACF}_p \models \sigma$ for each prime $p > N$.
4. $\operatorname{ACF}_p \models \sigma$ for infinitely many primes $p$.
5. $\prod_{p \in \mathcal{P}} \overline{\mathbb{F}_p} / U \models \sigma$ for each nonprincipal ultrafilter $U$ on $\mathcal{P}$.
:::

::: proof
Statements 1 to 4 are equivalent by @lem:dfn-lefschetz. Let $L_U = \prod_p \overline{\mathbb{F}_p} / U$.

From 3 to 5. A nonprincipal ultrafilter contains no finite set (@prop:club-finite-principal), so it contains each cofinite set. By 3 the set $\{p : \overline{\mathbb{F}_p} \models \sigma\}$ contains the cofinite set $\{p : p > N\}$, so it is in $U$. By @thm:lsk-los, $L_U \models \sigma$.

From 5 to 2. Nonprincipal ultrafilters on $\mathcal{P}$ exist (@thm:club-ultrafilter-exists, applied to the filter of the cofinite sets). For one of them, $L_U$ is an algebraically closed field of characteristic $0$, by @thm:lsk-los as in @ex:ulpr-complex. So $L_U \models \operatorname{ACF}_0$ and $L_U \models \sigma$. Since $\operatorname{ACF}_0$ is complete (@cor:acfm-complete), it does not have $\neg \sigma$ as a consequence, so it has $\sigma$.
:::

The proof from 5 to 2 uses one ultrafilter. So 5 holds for each nonprincipal $U$ if it holds for one. By @ex:ulpr-complex, $L_U$ is isomorphic to $\mathbb{C}$, since it has $2^{\aleph_0}$ elements (@thm:ulpr-size-countable) and the algebraically closed fields of one characteristic and one uncountable size are isomorphic (@prop:aclo-closed-isomorphic). The proof above does not need this isomorphism. @fig:acfm-bridge draws the five forms.

::: figure fig:acfm-bridge {fig=f8-acfm-bridge width=0.95}
The fields $\overline{\mathbb{F}_p}$ on a line of primes, and the field $\mathbb{C}$ at the end. A sentence that is true for all $p > N$ is true in the ultraproduct over each nonprincipal $U$, and so in $\mathbb{C}$. The picture leaves out the sizes: each $\overline{\mathbb{F}_p}$ is countable, and $\mathbb{C}$ is not.
:::

::: example ex:acfm-lefschetz-limits (What the principle does not say)
1. Each element of $\overline{\mathbb{F}_p}$ is algebraic over $\mathbb{F}_p$, and $\mathbb{C}$ has transcendental elements. There is no contradiction: "each element is algebraic over the prime field" is an infinite disjunction over all polynomials, and no sentence says it. In $L_U$ the class of a sequence $(a_p)$ with $a_p$ of growing degree over $\mathbb{F}_p$ is transcendental over $\mathbb{Q}$. Indeed, let $h \neq 0$ be an integer polynomial of degree $e$. For all large $p$, $h$ modulo $p$ is a nonzero polynomial of degree at most $e$, and $a_p$ is no root of it. So $h$ is not $0$ at the class, by @thm:lsk-los.
2. The sentence "$x \mapsto x^3$ is one to one" holds in $\overline{\mathbb{F}_3}$, where the map is the Frobenius map. For $p \neq 3$ the polynomial $x^2 + x + 1$ has a root $\omega \neq 1$, since $\omega = 1$ would give $3 = 0$. Then $\omega^3 = 1 = 1^3$. So the sentence is true for one $p$, and false in $\mathbb{C}$, as forms 3 and 4 predict.
:::

## Bounds by compactness

The theorem of the zeros says that $f_1, \dots, f_r$ without a common zero have a certificate $1 = g_1 f_1 + \dots + g_r f_r$. Compactness shows that the degrees of the $g_i$ have a bound that depends only on the shape of the problem.

::: corollary cor:acfm-degree-bound (A uniform bound for the theorem of the zeros)
1. For all $n, r, d \geq 1$ there is a number $D$ with this property. For each field $K$ and all $f_1, \dots, f_r \in K[x_1, \dots, x_n]$ of degree at most $d$ without a common zero in an algebraic closure $\overline{K}$, there are $g_1, \dots, g_r \in K[x]$ of degree at most $D$ with $1 = g_1 f_1 + \dots + g_r f_r$.
2. For all $n, r, d \geq 1$ there are numbers $m \geq 1$ and $D'$ with this property. Let $K$ be a field, and let $f, f_1, \dots, f_r \in K[x]$ have degree at most $d$. If $f$ is $0$ at each common zero of the $f_i$ in $\overline{K}^n$, then there are $h_i \in K[x]$ of degree at most $D'$ with $f^m = h_1 f_1 + \dots + h_r f_r$.
:::

::: proof
1. First let $K$ be algebraically closed. Let $c$ be a tuple of variables for the coefficients of $r$ polynomials $f_{c, i}$ of degree at most $d$ in $x$. Let $\tau_D(c)$ say that there are $g_1, \dots, g_r$ of degree at most $D$ with $\sum_i g_i f_{c, i} = 1$. This is a formula: it says that the coefficients of $g_i$ exist, and that each coefficient of $\sum_i g_i f_{c, i} - 1$, a polynomial in them and in $c$, is $0$. If $D \leq D'$, then $\tau_D(c) \rightarrow \tau_{D'}(c)$ holds in each field. Let $\zeta(c)$ say $\neg \exists x \, \bigwedge_i f_{c, i}(x) = 0$. We use compactness in four steps.

*New symbols:* constants $c$. *The set of sentences:* $\Sigma = \operatorname{ACF} \cup \{\zeta(c)\} \cup \{\neg \tau_D(c) : D \geq 0\}$. It has no model: in a model the $f_{c, i}$ have no common zero, so by @thm:acfm-nullstellensatz the ideal that they generate is the whole ring, and $\tau_D(c)$ holds for some $D$. *A finite part:* by @thm:lsk-compactness a finite part has no model. It contains $\neg \tau_D(c)$ for finitely many $D$, and $\neg \tau_D(c)$ for their largest $D$ implies the others. So $\operatorname{ACF} \cup \{\zeta(c), \neg \tau_D(c)\}$ has no model. *Which model satisfies it:* an algebraically closed field with coefficients $c$ that satisfy $\zeta(c)$ and not $\tau_D(c)$ would be one. So $\operatorname{ACF} \models \forall c \, (\zeta(c) \rightarrow \tau_D(c))$.

Now let $K$ be any field, and let the $f_i$ have no common zero in $\overline{K}^n$. By the first step there are $g_i \in \overline{K}[x]$ of degree at most $D$ with $\sum_i g_i f_i = 1$. So the linear system for the coefficients of the $g_i$ has a solution in $\overline{K}$. Its coefficients are in $K$. Run @alg:gauss-jordan on its augmented matrix. The run uses only field operations on the entries, so it is the same over $K$ and over $\overline{K}$. The last column is not a pivot column, since a pivot there would give a row $0 = 1$, which has no solution in $\overline{K}$. So the variables of the pivot columns can be solved for with the free variables $0$, and we get a solution in $K$.

2. Let $D_1$ be the number of part 1 for $n + 1$ variables, $r + 1$ polynomials and degree $d + 1$, and let $m = \max(1, D_1)$. The polynomials $f_1, \dots, f_r, 1 - t f$ have no common zero in $\overline{K}^{n + 1}$. So $1 = \sum_i g_i f_i + g_0 (1 - t f)$ with $g_i \in K[x, t]$ of degree at most $D_1$. As in the proof of @thm:acfm-nullstellensatz, $f^m = \sum_i h_i f_i$ with $h_i = f^m g_i(x, 1/f)$. If $g_i = \sum_j g_{ij} t^j$, then $h_i = \sum_j g_{ij} f^{m - j}$ has degree at most $D_1 + m d$. So $D' = (d + 1) m$ works.
:::

The proof gives no value of $D$. Compactness says that a bound exists and nothing about its size. Explicit bounds come from algebra: A7 states some of them, among them one from Kollár's paper "Sharp effective Nullstellensatz" [@kollar1988]. The second step of the proof also shows that a certificate over $\overline{K}$ gives one over $K$, so part 1 contains the theorem of the zeros for all fields: polynomials over $K$ without a common zero in $\overline{K}^n$ generate the whole ring $K[x]$.

::: check chk:acfm-lefschetz
1. Is the sentence $\forall x \, \exists y \, (y^2 = x)$ true in $\overline{\mathbb{F}_2}$? In $\mathbb{C}$? Does this agree with the theorem?
2. Why does part 1 of the corollary need "no common zero in $\overline{K}$" and not "no common zero in $K$"?
3. For $n = 1$, $r = 2$ and $d = 1$, find the least $D$ that works for all fields.
:::
