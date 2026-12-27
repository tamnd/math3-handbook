---
title: Tarski's theorem
---

Now we prove the main theorem of the chapter: the theory of real closed ordered fields eliminates quantifiers. The proof is the test of Chapter 4 together with the real closure of Section 6.5 and the intermediate value property. Completeness and decidability follow, and so does a theorem about projections of sets.

## The theory

Let $\mathcal{L}_{\mathrm{or}} = \{0, 1, +, -, \cdot, <\}$ be the language of ordered rings. The theory $\operatorname{RCF}$ of *real closed ordered fields* has these axioms.

1. The axioms of ordered fields (@def:reals-ordered-field).
2. $\forall a \, \exists x \, (a \leq 0 \vee x^2 = a)$.
3. For each odd $n$: $\forall c_0 \dots \forall c_{n-1} \, \exists x \, (x^n + c_{n-1} x^{n-1} + \dots + c_0 = 0)$.

By condition 2 of @thm:rcfm-equivalents, the models of $\operatorname{RCF}$ are the real closed fields, each with its unique order (@cor:rcfm-intermediate). A program can list the axioms. A substructure of a model is a subring with the order of the model. It is an *ordered domain*: an integral domain with a linear order such that $x < y$ implies $x + z < y + z$, and $0 < x$, $0 < y$ imply $0 < xy$.

::: theorem thm:rcfm-tarski (Tarski)
The theory $\operatorname{RCF}$ eliminates quantifiers in $\mathcal{L}_{\mathrm{or}}$.
:::

::: proof
We check condition 2 of @thm:qelm-test. Let $\mathfrak{M}$ and $\mathfrak{N}$ be real closed fields with a common substructure $A$. Let $\varphi(x, a)$ be a conjunction of literals with parameters $a$ in $A$, and let $b \in M$ be a solution of $\varphi$ in $\mathfrak{M}$. We find a solution in $\mathfrak{N}$.

*Step 1: a common real closed field.* The fraction field $k$ of $A$ embeds into $M$ and into $N$ over $A$ (@thm:idom-fraction-field). An order of $k$ that extends the order of $A$ is unique: since $u/v = uv \cdot (1/v)^2$, the element $u/v$ is positive if and only if $uv > 0$. So $k$ is an ordered subfield of $M$ and of $N$, with the same order. Let $M_0 \subseteq M$ and $N_0 \subseteq N$ be the sets of the elements algebraic over $k$. By @cor:rcfm-algebraic-part both are real closures of $k$. By @thm:rcfm-real-closure there is an isomorphism $M_0 \to N_0$ over $k$ that preserves the order. We rename the elements of $N_0$ by it. Then $R_0 = M_0 = N_0$ is an ordered subfield of both $M$ and $N$.

*Step 2: the literals.* Take an atomic formula $t_1 = t_2$ or $t_1 < t_2$ with the variable $x$ and the parameters $a$. In an ordered ring it is equivalent to $f(x) = 0$ or to $f(x) > 0$, for a polynomial $f$ with coefficients in $A$. The negations are equivalent to $f(x) > 0 \vee -f(x) > 0$ and to $f(x) = 0 \vee -f(x) > 0$. Distribute $\wedge$ over $\vee$. The solution $b$ satisfies one of the conjunctions. So we may assume
$$ \varphi = \bigwedge_{i} f_i(x) = 0 \;\wedge\; \bigwedge_{j} g_j(x) > 0 , \qquad f_i, g_j \in A[x] . $$
We drop each $f_i$ that is the zero polynomial. No $g_j$ is the zero polynomial, since $g_j(b) > 0$.

*Step 3: an equation.* Suppose that there is some $f_i$. Then $b$ is a root of $f_i \neq 0$, so $b$ is algebraic over $k$, and $b \in R_0 \subseteq N$. The values $f_i(b)$ and $g_j(b)$ lie in $R_0$, and their signs are the same in $M$ and in $N$. So $b$ is a solution in $\mathfrak{N}$.

*Step 4: only inequalities.* Let $c_1 < \dots < c_s$ be the roots in $M$ of all the $g_j$. They are algebraic over $k$, so they lie in $R_0$. If $b$ is one of them, then $b \in R_0$ and we finish as in Step 3. Otherwise $b$ lies in one of the intervals $(-\infty, c_1)$, $(c_l, c_{l+1})$, $(c_s, \infty)$ of $M$, or $s = 0$. On this interval no $g_j$ has a root, so each $g_j$ is positive on all of it, by part 3 of @cor:rcfm-intermediate. Choose $d \in R_0$ in the same interval: $c_1 - 1$, or $(c_l + c_{l+1})/2$, or $c_s + 1$, or $0$ if $s = 0$. Then $g_j(d) > 0$ in $M$ for each $j$. These values lie in $R_0$, so $g_j(d) > 0$ also in $N$, and $d$ is a solution in $\mathfrak{N}$.
:::

The proof found the solution in $\mathfrak{N}$ itself, so we did not need an elementary extension. Chapter 5 proves the theorem for algebraically closed fields with the same test. There an inequality $\neq$ excludes finitely many points. Here an inequality $>$ excludes whole intervals, and the intermediate value property tells us which ones.

## Completeness and decision

::: corollary cor:rcfm-decidable (Complete, model complete and decidable)

1. The theory $\operatorname{RCF}$ is complete. So a sentence of $\mathcal{L}_{\mathrm{or}}$ holds in the ordered field $\mathbb{R}$ if and only if it holds in each real closed field.
2. If $R \subseteq S$ are real closed fields, then $R \preccurlyeq S$.
3. There is an algorithm that decides for each sentence of $\mathcal{L}_{\mathrm{or}}$ if it holds in $\mathbb{R}$.
:::

::: proof
1. In an ordered field $n \cdot 1 > 0$ for each integer $n \geq 1$. So the map $n \mapsto n \cdot 1$ embeds the ordered ring $\mathbb{Z}$ into each model of $\operatorname{RCF}$. By @thm:rcfm-tarski and part 1 of @prop:qelm-complete, the theory is complete. The field $\mathbb{R}$ is a model, so its theory is $\operatorname{RCF}$.

2. This is part 2 of @prop:qelm-elementary.

3. A quantifier-free sentence of $\mathcal{L}_{\mathrm{or}}$ compares two integers built from $0$ and $1$, and a program can compute them. Section 6.9 gives an algorithm that eliminates the quantifiers. By @rem:qelm-decision the two together decide $\operatorname{RCF} \models \sigma$, and by part 1 this is the truth of $\sigma$ in $\mathbb{R}$.
:::

This keeps the promise of @ex:qelm-real-field. There the theory of the field $\mathbb{R}$, without a symbol for the order, was shown to be model complete if the ordered field $\mathbb{R}$ eliminates quantifiers. Now it does. Since $\mathbb{R}$ is a model, part 1 also proves the condition of Section 6.1 for the quartic in each real closed field: the equivalence of the two parts is a sentence of $\mathcal{L}_{\mathrm{or}}$.

## Projections

A **semialgebraic set** of $R^n$, for a real closed field $R$, is a finite union of sets
$$ \{x \in R^n : f(x) = 0, \; g_1(x) > 0, \dots, g_m(x) > 0\} $$
with polynomials $f, g_1, \dots, g_m \in R[x_1, \dots, x_n]$.

::: corollary cor:rcfm-tarski-seidenberg (Tarski and Seidenberg)
Let $R$ be a real closed field.

1. A subset of $R^n$ is semialgebraic if and only if it is definable with parameters in the ordered field $R$.
2. The image of a semialgebraic subset of $R^{n+1}$ under the projection $R^{n+1} \to R^n$ that forgets the last coordinate is semialgebraic.
:::

::: proof
1. A semialgebraic set is defined by a formula with its coefficients as parameters. Conversely, let a formula $\psi(x, c)$ with parameters $c$ define the set. By @thm:rcfm-tarski it is equivalent in $R$ to a formula without quantifiers, with the same parameters. Its atomic formulas are equivalent to $f > 0$ or $f = 0$ with polynomials $f$ over $R$. Negations become $f < 0 \vee f > 0$ and $f = 0 \vee f < 0$, as in Step 2 above. A disjunctive normal form gives a finite union of sets defined by conjunctions. In a conjunction we replace $f_1 = 0 \wedge \dots \wedge f_r = 0$ by $f_1^2 + \dots + f_r^2 = 0$, which is the same set in a formally real field.

2. If $S$ is defined by $\psi(x, y, c)$, then its image is defined by $\exists y \, \psi(x, y, c)$. Use part 1.
:::

This is the **Tarski-Seidenberg theorem** in its geometric form. Over $\mathbb{R}$ we can watch it in pictures.

::: example ex:rcfm-shadows (Two shadows)
1. The shadow of the closed disc $x^2 + y^2 \leq 1$ on the axis of $x$ is the set $x^2 \leq 1$. If $x^2 + y^2 \leq 1$, then $x^2 \leq 1$, and if $x^2 \leq 1$, then $y = 0$ works.
2. Let $B$ be the closed ball $x^2 + y^2 + z^2 \leq 1$ without the point $(1, 0, 0)$. If $x^2 + y^2 < 1$, then $(x, y, 0) \in B$. If $x^2 + y^2 = 1$, the only point of the ball above $(x, y)$ is $(x, y, 0)$, and it is in $B$ unless $(x, y) = (1, 0)$. So the shadow of $B$ is the closed disc without the point $(1, 0)$, the set defined by $x^2 + y^2 \leq 1 \wedge (x \neq 1 \vee y \neq 0)$.
:::

The shadow in part 2 is neither open nor closed. It is semialgebraic, as part 2 of the corollary promises, but its description uses $\neq$ as well as $\leq$. @fig:rcfm-shadow shows it. The same computation holds in each real closed field.

::: figure fig:rcfm-shadow {fig=f8-rcfm-shadow width=0.72}
The ball $x^2 + y^2 + z^2 \leq 1$ without the point $(1, 0, 0)$, drawn as its outline, and its shadow on the plane $z = 0$. The shadow is the closed disc without the point $(1, 0)$, shown as a hollow point on the boundary circle. The dashed line joins a point of the ball to its shadow. The shadow of the top point $(0, 0, 1)$ is the center of the disc. The picture leaves out the inner points of the ball.
:::

::: check chk:rcfm-tarski

1. Eliminate the quantifier from $\exists x \, (x^2 + bx + c < 0)$ over a real closed field. Which step of the proof of @thm:rcfm-tarski handles this formula?
2. Why does Step 1 of the proof need the real closure, and not only the field $k$? Look at $\exists x \, (x^2 = 2)$ with $A = \mathbb{Z}$.
3. Let $F : R^n \to R^m$ be a map whose coordinates are polynomials. Show that the image of a semialgebraic set under $F$ is semialgebraic.
:::
