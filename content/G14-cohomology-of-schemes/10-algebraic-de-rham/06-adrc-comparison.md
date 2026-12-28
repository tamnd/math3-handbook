---
title: Comparison with topology
---

## Two theorems that we state

Let $X$ be smooth over $\mathbb{C}$, as always separated and of finite type. Its complex points form a complex manifold $X^{\mathrm{an}}$ with the usual topology. An algebraic form is also a holomorphic form. So for a coherent sheaf $\mathcal{F}$ on $X$ there is a coherent analytic sheaf $\mathcal{F}^{\mathrm{an}}$ on $X^{\mathrm{an}}$, and there are natural maps
$$ H^q(X, \mathcal{F}) \to H^q(X^{\mathrm{an}}, \mathcal{F}^{\mathrm{an}}) . $$ {#eq:adrc-analytic}
For $\mathcal{F} = \Omega^p_X$ the sheaf $\mathcal{F}^{\mathrm{an}}$ is the sheaf $\Omega^p_{X^{\mathrm{an}}}$ of holomorphic forms.

::: theorem thm:adrc-gaga (Serre's comparison theorem) {lean="none: Mathlib does not have the analytic space of a scheme over the complex numbers"}
Let $X$ be a smooth projective scheme over $\mathbb{C}$ and $\mathcal{F}$ a coherent sheaf on $X$. Then the maps @eq:adrc-analytic are isomorphisms for all $q \geq 0$.
:::

This theorem is stated and not proved here. Serre proved it for all projective varieties over $\mathbb{C}$ [@serre1956, Section 12, Théorème 1]. For $X = \mathbb{A}^1$ it is false: the function $e^z$ is holomorphic and not a polynomial.

::: theorem thm:adrc-grothendieck (Grothendieck's comparison theorem) {lean="none: Mathlib does not have the analytic space of a scheme over the complex numbers"}
Let $X$ be a smooth scheme over $\mathbb{C}$. There are natural isomorphisms
$$ H^n_{\mathrm{dR}}(X/\mathbb{C}) \cong H^n(X^{\mathrm{an}}, \mathbb{C}) \qquad \text{for all } n \geq 0 . $$ {#eq:adrc-grothendieck}
:::

This theorem too is stated and not proved here. It is Theorem 1' of Grothendieck's paper [@grothendieck1966a, p. 96]. The proof there uses Hironaka's resolution of singularities. For affine $X$ it says that the closed algebraic forms modulo the exact ones give the whole cohomology of the manifold.

So the question of Section 10.1 has its answer. The left side of @eq:adrc-grothendieck makes sense over every field, and over $\mathbb{C}$ it is the topological cohomology. By @ex:adrc-surfaces a smooth quartic surface over $\mathbb{C}$ has the second Betti number $22$.

## The projective case

For projective $X$ we can deduce the second theorem from the first one, as Grothendieck remarks on the same page. We need one fact from analysis, the *holomorphic Poincaré lemma*. The sequence
$$ 0 \to \mathbb{C} \to \mathcal{O}_{X^{\mathrm{an}}} \xrightarrow{\ d\ } \Omega^1_{X^{\mathrm{an}}} \xrightarrow{\ d\ } \Omega^2_{X^{\mathrm{an}}} \to \cdots $$ {#eq:adrc-poincare-lemma}
of sheaves on $X^{\mathrm{an}}$ is exact. It has the same proof as @prop:adrc-homotopy. Near a point a holomorphic form is given by convergent power series, and we integrate one variable after the other by @eq:adrc-homotopy. The new series converge again [@hartshorne1975, Chapter II, Proposition 7.1 and the remark after it].

*The deduction.* Let $X$ be smooth and projective over $\mathbb{C}$.

- By @eq:adrc-poincare-lemma the map from $\mathbb{C}$ to the complex $\Omega^\bullet_{X^{\mathrm{an}}}$ is a quasi-isomorphism. So $H^n(X^{\mathrm{an}}, \mathbb{C}) \cong H^n(X^{\mathrm{an}}, \Omega^\bullet_{X^{\mathrm{an}}})$.
- The maps from algebraic to holomorphic forms commute with $d$. So they give maps $H^n(X, \Omega^{\geq p}_X) \to H^n(X^{\mathrm{an}}, \Omega^{\geq p}_{X^{\mathrm{an}}})$ for all $p$, and maps between the long exact sequences of @eq:adrc-truncation.
- On the third terms these are the maps $H^{n-p}(X, \Omega^p_X) \to H^{n-p}(X^{\mathrm{an}}, \Omega^p_{X^{\mathrm{an}}})$. They are isomorphisms by @thm:adrc-gaga, which we use for one sheaf $\Omega^p_X$ at a time. The complex itself is not a complex of coherent sheaves with $\mathcal{O}_X$-linear maps, so the theorem does not apply to it at once.
- By descending induction on $p$ and the five lemma (@thm:chcx-five) all maps for $\Omega^{\geq p}_X$ are isomorphisms. For $p = 0$ this is @eq:adrc-grothendieck.

This argument says nothing about open $X$. There the groups $H^q(X, \Omega^p_X)$ and their analytic partners differ, and yet the total cohomology agrees.

## Periods

::: example ex:adrc-period (The punctured plane)
Let $X = \mathbb{G}_m$ over $\mathbb{C}$, so that $X^{\mathrm{an}} = \mathbb{C}^\times$. A class in $H^1(\mathbb{C}^\times, \mathbb{C})$ is known by its value on a loop $\gamma$ around $0$. By @eq:adrc-line the left side of @eq:adrc-grothendieck has the basis $\bigl[\frac{dz}{z}\bigr]$, and
$$ \oint_\gamma \frac{dz}{z} = 2\pi i \neq 0 . $$ {#eq:adrc-period}
So here we see the isomorphism directly.
:::

The scheme $\mathbb{G}_m$ is defined over $\mathbb{Q}$. Then $H^1_{\mathrm{dR}}(\mathbb{G}_m/\mathbb{Q})$ gives a rational line $\mathbb{Q} \cdot \bigl[\frac{dz}{z}\bigr]$ in $H^1(\mathbb{C}^\times, \mathbb{C})$. The cohomology $H^1(\mathbb{C}^\times, \mathbb{Q})$ is another rational line. The two lines differ by the factor $2\pi i$. For $X$ over $\mathbb{Q}$ in general the integrals of algebraic classes over cycles are the *periods* of $X$. An elliptic curve has four of them, two for $dx/y$ and two for $x\,dx/y$. @exr:adrc-periods shows the relation between these four numbers.

::: check chk:adrc-comparison

1. Show without @thm:adrc-grothendieck that $H^1(X, \mathcal{O}_X) \to H^1(X^{\mathrm{an}}, \mathcal{O}_{X^{\mathrm{an}}})$ is an isomorphism for $X = \mathbb{P}^1$. Which theorem do you use?
2. Find the Betti numbers of $\mathbb{C}$ without $r$ points and of a smooth projective curve of genus $g$ over $\mathbb{C}$ from the results of this chapter.
3. Why does the deduction for projective $X$ fail for $X = \mathbb{G}_m$?
:::
