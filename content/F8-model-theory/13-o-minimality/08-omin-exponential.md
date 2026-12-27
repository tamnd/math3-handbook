---
title: More functions
---

In all examples so far elimination of quantifiers describes the definable sets, and o-minimality can be read off. The value of the theory lies in structures where this is not so easy. This section states four theorems about the real numbers. Their proofs use analysis and geometry that this book does not develop. No proof in this volume rests on them.

## Analytic functions on a box

A *restricted analytic function* is a function $f \colon \mathbb{R}^p \to \mathbb{R}$ that is $0$ outside the box $[-1, 1]^p$ and agrees on the box with a real analytic function on an open set that contains the box. Let $\mathbb{R}_{\mathrm{an}}$ be the ordered field $\mathbb{R}$ with all these functions, for all $p \geq 1$.

::: theorem thm:omin-gabrielov (Restricted analytic functions, stated)
The structure $\mathbb{R}_{\mathrm{an}}$ is o-minimal.
:::

The theorem goes back to work of Gabrielov on projections of sets that analytic functions define [@gabrielov1968], and van den Dries put it into the language of this chapter [@vandendries1986]. A statement with references is in [@bhardwajvandendries2022, Appendix].

The function $\sin(\pi x)$ on $[-1, 1]$ is a restricted analytic function. By scaling, the sine is definable in $\mathbb{R}_{\mathrm{an}}$ on each bounded interval. On all of $\mathbb{R}$ it is not, because of its zeros. The box must be closed: the function $\sin(1/x)$ is analytic on $(0, 1]$, but not on an open set that contains $[0, 1]$, and @ex:omin-oscillation shows that no o-minimal structure contains it.

## The exponential function

Let $\mathbb{R}_{\mathrm{exp}}$ be the ordered field $\mathbb{R}$ with the function $x \mapsto e^x$.

::: theorem thm:omin-wilkie (Exponential function, stated)
The structure $\mathbb{R}_{\mathrm{exp}}$ is o-minimal. The ordered field $\mathbb{R}$ with the exponential function and all restricted analytic functions together is o-minimal too.
:::

The first statement is due to Wilkie [@wilkie1996]. He also described the definable sets: each one is a projection of the zero set of a polynomial in $x_1, \dots, x_n, e^{x_1}, \dots, e^{x_n}$. For the second statement see [@vandendriesmacintyremarker1994].

With @cor:omin-elementary and the results of Sections 13.4 to 13.7 the theorem has many consequences. Here is one. For fixed $k$ look at all functions
$$ x \mapsto c_1 x^{a_1} + \dots + c_k x^{a_k} \qquad (x > 0) $$
with real $c_i$ and real exponents $a_i$. Since $x^a = e^{a \log x}$, they form one definable family in $\mathbb{R}_{\mathrm{exp}}$. By @cor:omin-uniform there is a number $N(k)$ such that each function of the family has at most $N(k)$ zeros or is $0$ on an interval. The bound does not depend on the exponents.

For the real field with its order each definable function grows at most like a power (@prop:rcfm-growth). In $\mathbb{R}_{\mathrm{exp}}$ this is false. Between these two there is nothing.

::: theorem thm:omin-miller (Growth, stated)
Let $\mathfrak{M}$ be an o-minimal expansion of the ordered field $\mathbb{R}$ of the real numbers. Then one of the following holds.

1. For each definable function $f \colon \mathbb{R} \to \mathbb{R}$ there is $N$ with $\lvert f(x) \rvert \leq x^N$ for all large $x$.
2. The exponential function is definable in $\mathfrak{M}$.
:::

This is the theorem of Miller [@miller1994]. The hypothesis is about the field $\mathbb{R}$ and not about any real closed field. @exr:omin-real-power looks at the function $x^{\sqrt{2}}$ from this point of view.

## Rational points

The last theorem connects definable sets with number theory. The *height* of a rational number $\frac{a}{b}$ in lowest terms is $\max(\lvert a \rvert, \lvert b \rvert)$, and the height of a point of $\mathbb{Q}^n$ is the largest height of a coordinate. For $X \subseteq \mathbb{R}^n$ and $T \geq 1$ let $N(X, T)$ be the number of the points of $X \cap \mathbb{Q}^n$ with height at most $T$. A curve such as $y = x^2$ has many rational points, about a constant times $T$ of them. The theorem says that apart from such algebraic parts a definable set has few. Let the *algebraic part* $X^{\mathrm{alg}}$ of $X$ be the union of all infinite connected semialgebraic subsets of $X$.

::: theorem thm:omin-pila-wilkie (Rational points, stated)
Let $X \subseteq \mathbb{R}^n$ with $n \geq 1$ be definable in an o-minimal expansion of the ordered field $\mathbb{R}$. For each $\varepsilon > 0$ there is a constant $c$ such that $N(X \setminus X^{\mathrm{alg}}, T) \leq c \, T^{\varepsilon}$ for all $T \geq 1$.
:::

This is the theorem of Pila and Wilkie [@pilawilkie2006]. A proof that is written for readers of this chapter is in [@bhardwajvandendries2022].

::: example ex:omin-power-surface (An algebraic part)
Let $X = \{(a, b, c) \in \mathbb{R}^3 : 1 < a, b < 2, \; c = a^b\}$, a definable set in $\mathbb{R}_{\mathrm{exp}}$. For each rational $q \in (1, 2)$ the curve of the points $(a, q, a^q)$ is semialgebraic and lies in $X^{\mathrm{alg}}$. By [@bhardwajvandendries2022, Introduction] these curves are all of $X^{\mathrm{alg}}$. So here $X \setminus X^{\mathrm{alg}}$ has no rational point at all, since $b$ is irrational on it.
:::

The planned volume F18 is about this theorem and its use in number theory.

## Families of subsets of the line

O-minimality also limits how a definable family can cut finite sets. A family $\mathcal{S}$ of subsets of $M$ *shatters* a finite set $F \subseteq M$ if each subset of $F$ is of the form $F \cap S$ with $S \in \mathcal{S}$. The *VC dimension* of $\mathcal{S}$ is the largest size of a finite set that $\mathcal{S}$ shatters, or $\infty$ if there is no largest size. Chapter 12 has more on this number.

::: proposition prop:omin-vc-dimension (Finite VC dimension)
Let $\mathfrak{M}$ be o-minimal, let $Z \subseteq M^{m+1}$ be definable, and let $k$ be such that each $Z_x$ is a union of at most $k$ points and intervals (@cor:omin-uniform). Then the family of the sets $Z_x$ with $x \in M^m$ has VC dimension at most $2k$. The family of all unions of at most $k$ intervals has VC dimension exactly $2k$.
:::

::: proof
Let $p_1 < \dots < p_{2k+1}$ be points of $M$. Suppose that $S$ contains $p_i$ for odd $i$ and does not contain $p_i$ for even $i$. If a point or an interval lies in $S$, then it contains at most one $p_i$ with odd $i$, since between two of them lies one with even $i$. There are $k + 1$ odd numbers. So $S$ is not a union of $k$ points and intervals, and no set of $2k + 1$ points is shattered.

Let $F$ have $2k$ elements, and let $F' \subseteq F$. Cut $F'$ into maximal blocks of neighbors in $F$. Between two blocks lies an element of $F \setminus F'$, so there are at most $k$ blocks. For each block there is an interval that contains this block and no other element of $F$. The union of these intervals cuts $F'$ out of $F$.
:::

For example, the family of the sets $\{x \in \mathbb{R} : p(x) > 0\}$ for all polynomials $p$ of degree at most $d$ has finite VC dimension. In contrast, the sets $\{x \in \mathbb{R} : \sin(ax) > 0\}$ with $a \in \mathbb{R}$ shatter finite sets of each size (@exr:omin-patterns).

::: check chk:omin-exponential

1. Is the function $x \mapsto \sin x$ on $[0, 100]$ definable in $\mathbb{R}_{\mathrm{an}}$? Is it definable in the ordered field $\mathbb{R}$?
2. Let $X$ be the graph of $x \mapsto 2^x$ on $\mathbb{R}$. Find the rational points of $X$ with an integer first coordinate, and estimate how many have height at most $T$.
3. What is the VC dimension of the family of all intervals $(a, b)$ in $\mathbb{R}$?
:::
