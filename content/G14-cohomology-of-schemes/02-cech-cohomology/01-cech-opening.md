---
title: Two open sets are enough
---

## The line

Let $k$ be a field and $X = \mathbb{P}^1_k$ with the coordinates $x$ and $y$. Put $t = y/x$. The line is the union of $U_0 = \{x \neq 0\} = \operatorname{Spec} k[t]$ and $U_1 = \{y \neq 0\} = \operatorname{Spec} k[t^{-1}]$, and the overlap is $\operatorname{Spec} k[t, t^{-1}]$. By @thm:drvf-mayer-vietoris the sequence
$$ \Gamma(U_0, \mathcal{F}) \oplus \Gamma(U_1, \mathcal{F}) \xrightarrow{\ (g_0, g_1) \mapsto g_0 - g_1\ } \Gamma(U_0 \cap U_1, \mathcal{F}) \xrightarrow{\ \delta\ } H^1(X, \mathcal{F}) \to H^1(U_0, \mathcal{F}) \oplus H^1(U_1, \mathcal{F}) $$ {#eq:cech-two-sets}
is exact for each sheaf $\mathcal{F}$. For $\mathcal{F} = \mathcal{O}_X$ the first map is onto, since the powers $t^e$ with $e \geq 0$ and with $e \leq 0$ are together all powers.

Now take $\mathcal{F} = \mathcal{O}(m)$ for an integer $m$. A section over $U_0$ is $x^m g(t)$ with $g \in k[t]$, and over $U_1$ it is $y^m h(t^{-1})$. Since $y^m = x^m t^m$, all sections are $x^m$ times a combination of powers $t^e$. Over $U_0$ we have $e \geq 0$, over $U_1$ we have $e \leq m$, and over the overlap $e$ is any integer (@fig:cech-line).

::: figure fig:cech-line {fig=g14-cech-line width=0.95}
The powers $t^e$ that occur in the sections of $\mathcal{O}(m)$ over $U_0$ and over $U_1$. For $m = 2$ three powers belong to both sets, and they give $\Gamma(X, \mathcal{O}(2))$. For $m = -1$ each power belongs to exactly one set. For $m = -4$ the powers $t^{-3}$, $t^{-2}$ and $t^{-1}$ belong to neither.
:::

The powers that belong to both sets are the $t^e$ with $0 \leq e \leq m$. They give the global sections, and there are $m + 1$ of them for $m \geq -1$. The powers that belong to neither set have $m < e < 0$. There are $-m - 1$ of them for $m \leq -1$. For $m = -4$ they are $x^{-4}t^e$ with $e = -1, -2, -3$, which are the monomials
$$ \frac{1}{x^3y} , \qquad \frac{1}{x^2y^2} , \qquad \frac{1}{xy^3} . $$

By @eq:cech-two-sets the missing monomials span a subspace of $H^1(X, \mathcal{O}(m))$. It is the whole group if the two pieces have no $H^1$ of their own.

## The punctured plane

Let $U = \mathbb{A}^2_k \setminus \{o\}$ be the plane without the origin (@prop:aff-punctured). It is the union of $D(x) = \operatorname{Spec} k[x, y, x^{-1}]$ and $D(y) = \operatorname{Spec} k[x, y, y^{-1}]$, and the overlap is $D(xy) = \operatorname{Spec} k[x, y, x^{-1}, y^{-1}]$. The functions on each set are the combinations of some monomials:

| Open set | Monomials $x^ay^b$ |
| --- | --- |
| $D(x)$ | $b \geq 0$ |
| $D(y)$ | $a \geq 0$ |
| $D(xy)$ | all $(a, b) \in \mathbb{Z}^2$ |

So the cokernel of $\Gamma(D(x), \mathcal{O}) \oplus \Gamma(D(y), \mathcal{O}) \to \Gamma(D(xy), \mathcal{O})$ has the basis
$$ x^{-a}y^{-b} \qquad (a \geq 1, \ b \geq 1) . $$ {#eq:cech-missing}
This is the missing quarter of @fig:cech-punctured. A monomial $x^{-a}y^{-b}$ has the degree $-(a + b)$. In degree $-d$ there are the $d - 1$ monomials with $a = 1, \dots, d - 1$:

| $d$ | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- |
| missing monomials | 1 | 2 | 3 | 4 | 5 | 6 |

All degrees together give a space of infinite dimension. By @eq:cech-two-sets it is a subspace of $H^1(U, \mathcal{O}_U)$, and it is the whole group if $D(x)$ and $D(y)$ have no $H^1$.

## Two questions

Both examples end with the same condition. Is $H^1(\operatorname{Spec} A, \widetilde{M}) = 0$ for every ring $A$ and every $A$-module $M$? By @cor:qcoh-sections-exact the functor $\Gamma$ is exact on the quasi-coherent sheaves of an affine scheme. This is a good sign and not yet a proof, since $H^1$ is defined with sheaves that are not quasi-coherent. Section 2.3 gives the proof, for all degrees $i > 0$.

The second question is what to do with three or more pieces. The space $\mathbb{A}^3_k \setminus \{0\}$ needs three sets $D(x)$, $D(y)$ and $D(z)$. Then we have to compare sections on the pieces, on the overlaps of two and on the overlap of all three. The [[cech-complex-cover|Čech complex]] of the next section puts them into one sequence.

::: check chk:cech-opening

1. For which $m$ is no power $t^e$ missing? For which $m$ does no power belong to both sets?
2. Which function on the overlap $D(xy)$ belongs to $D(x)$ and to $D(y)$ at the same time? Compare with @prop:aff-punctured.
3. Write $\dfrac{(x + y)^2}{x^2y}$ as a difference of a function on $D(x)$ and a function on $D(y)$.
:::
