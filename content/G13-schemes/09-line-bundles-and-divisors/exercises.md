---
title: Exercises
---

::: exercise exr:lbd-number {level=1}
Find the divisor of $12/35$ on $\operatorname{Spec}\mathbb{Z}$. Which rational numbers have the divisor $0$?
:::

::: exercise exr:lbd-line-function {level=1}
Find the divisor of $xy/(x + y)^2$ on $\mathbb{P}^1_k$ with the homogeneous coordinates $x, y$, and check its degree.
:::

::: exercise exr:lbd-cubic {level=1}
Let $C \subset \mathbb{P}^2_k$ be the curve of an irreducible form $F$ of degree $3$. Find its class in $\operatorname{Cl}(\mathbb{P}^2_k)$, and a function that shows $C \sim L_1 + L_2 + L_3$ for three lines.
:::

::: exercise exr:lbd-two-lines {level=1}
Find the class group of $\mathbb{P}^2_k$ without two different lines, and all units on this open set.
:::

::: exercise exr:lbd-square {level=2}
Let $A = \mathbb{Z}[\sqrt{-5}]$, $w = 1 + \sqrt{-5}$ and $P = (2, w)$ as in @sec:lbd-opening.

1. Compute $P^2$, and find a generator.
2. The transition function of $\widetilde{P}$ is $g = w/2$ on $D(6)$. Show that $g^2 = v_3/v_2$ with a unit $v_2$ on $D(2)$ and a unit $v_3$ on $D(3)$.
:::

::: exercise exr:lbd-quadric-class {level=2}
Let $k$ be a field. Show that $\operatorname{Cl}(\mathbb{P}^1_k \times_k \mathbb{P}^1_k) \cong \mathbb{Z}^2$, and find generators. Find the class of the diagonal.
:::

::: exercise exr:lbd-open-affine-space {level=2}
Let $U$ be a nonempty open subset of $\mathbb{A}^n_k$. Show that $\operatorname{Cl}(U) = 0$ and $\operatorname{Pic}(U) = 0$. Is the same true for each closed subscheme of $\mathbb{A}^n_k$ that is integral and normal?
:::

::: exercise exr:lbd-two-sections {level=2}
Take two of the sections $x_0^2, x_0x_1, x_1^2$ of $\mathcal{O}(2)$ on $\mathbb{P}^1_k$. For each choice decide if they generate $\mathcal{O}(2)$. Describe the morphism to $\mathbb{P}^1_k$ that they give, on $\mathbb{P}^1_k$ or outside the base points, and its image.
:::

::: exercise exr:lbd-segre {level=2}
Find the pullback of $\mathcal{O}(1)$ under the Segre embedding $\mathbb{P}^m_k \times_k \mathbb{P}^n_k \to \mathbb{P}^{mn + m + n}_k$ and under the Veronese embedding $\mathbb{P}^n_k \to \mathbb{P}^N_k$ by all monomials of degree $d$. Which divisors on $\mathbb{P}^n_k$ are the pullbacks of hyperplanes under the Veronese embedding?
:::

::: exercise exr:lbd-random-functions {level=2 compute=true}
Let $k = \mathbb{F}_p$, and let $f, g \in k[t]$ be nonzero polynomials of degree at most $8$.

1. Write a program that finds the divisor of $f/g$ on $\mathbb{P}^1_k$, with one entry for each monic irreducible polynomial and one for the point $\infty$. Test for $1000$ random pairs and $p = 2, 3, 5$ that the degree is $0$.
2. Find a function for which the sum of the orders without the factors $[\kappa(x) : k]$ is not $0$.
3. Show that a random polynomial of degree at most $8$, with $0$ included, has on average one zero in $\mathbb{F}_p$, where multiple zeros count once. Compare with the program.
:::

::: exercise exr:lbd-lean {level=2 lean=true}
State and prove in Lean that $v(ab) = v(a) + v(b)$ for the order $v$ of a discrete valuation ring, with the value $\infty$ at $0$.
:::

::: lean exr:lbd-lean
:::

::: exercise exr:lbd-cone-n {level=3}
Let $k$ be a field, $n \geq 1$ and $A = k[u, v, w]/(uv - w^n)$.

1. Show that $u \mapsto s^n$, $v \mapsto t^n$, $w \mapsto st$ gives an isomorphism of $A$ with the subring of $k[s, t]$ that the monomials $s^at^b$ with $a \equiv b \pmod n$ span.
2. Show that $A$ is integrally closed, also if the characteristic of $k$ divides $n$.
3. Prove @eq:lbd-cone-n and $\operatorname{Cl}(\operatorname{Spec} A) \cong \mathbb{Z}/n$.
:::

::: exercise exr:lbd-ample-quadric {level=3}
Let $k$ be a field and $X = \mathbb{P}^1_k \times_k \mathbb{P}^1_k$. Show that $\mathcal{O}(a, b)$ is globally generated if and only if $a, b \geq 0$, and ample if and only if $a, b > 0$. Show that each ample $\mathcal{O}(a, b)$ is very ample relative to $k$.
:::

::: exercise exr:lbd-cusp {level=3}
Let $C \subset \mathbb{P}^2_k$ be the curve $y^2z = x^3$ with the cusp $c = (0 : 0 : 1)$, and $\nu : \mathbb{P}^1_k \to C$ the morphism $t \mapsto (t^2 : t^3 : 1)$. The *degree* of an invertible sheaf $\mathcal{L}$ on $C$ is the $d$ with $\nu^\ast\mathcal{L} \cong \mathcal{O}(d)$.

1. Show that $\nu$ is an isomorphism over $C \setminus \{c\}$, and that $\mathcal{O}_{C, c}$ consists of the $g \in k[t]_{(t)}$ with $g'(0) = 0$.
2. For $a \in k^\times \cup \{\infty\}$ let $P_a = \nu(a)$. Show that $\mathcal{O}_C(P_a) \cong \mathcal{O}_C(P_b)$ only for $a = b$. Deduce that $\operatorname{Pic}(C)$ is not isomorphic to $\mathbb{Z}$, for each field $k$.
3. Show that the kernel of the degree is isomorphic to the additive group of $k$.
:::

::: exercise exr:lbd-point-ideal {level=3}
Let $k$ be a field.

1. Show that no maximal ideal of $k[x, y]$ is invertible.
2. Let $\widetilde{X}$ be the blow-up of $\mathbb{A}^2_k$ at the origin, with the exceptional divisor $E$. Show that $\operatorname{Pic}(\widetilde{X}) \cong \mathbb{Z}$, with the generator $\mathcal{O}(E)$.
3. Which curves $C$ through the origin have a pullback $b^{-1}(C) = E + C'$ with $C'$ not containing $E$?
:::

::: exercise exr:lbd-constant-maps {level=3}
Let $k$ be a field and $0 \leq m < n$. Show that each $k$-morphism $\mathbb{P}^n_k \to \mathbb{P}^m_k$ is constant, that is, it factors through a rational point of $\mathbb{P}^m_k$.
:::

::: exercise exr:lbd-two-origins {level=3}
Let $X$ be the line over $k$ with two origins $o_1$ and $o_2$ (@ex:schm-two-origins).

1. Show that $\operatorname{Pic}(X) \cong \mathbb{Z}$.
2. Find the classes of $\mathcal{O}_X(o_1)$ and $\mathcal{O}_X(o_2)$.
3. Which invertible sheaves on $X$ are globally generated? Is one of them ample?
:::

::: exercise exr:lbd-claborn {level=4 source=claborn1966}
Let $A$ be a Dedekind domain with the field of fractions $K$, and let $T$ be a set of maximal ideals of $A$, not all of them. Let $B$ be the set of the $x \in K$ with $v_{\mathfrak{p}}(x) \geq 0$ for all maximal ideals $\mathfrak{p} \notin T$.

1. Show that $\mathfrak{p}B = B$ for $\mathfrak{p} \in T$, and $\mathfrak{p}B \neq B$ for $\mathfrak{p} \notin T$.
2. Show that $J = (J \cap A)B$ for each ideal $J$ of $B$. Deduce that $B$ is a Dedekind domain with the maximal ideals $\mathfrak{p}B$, $\mathfrak{p} \notin T$.
3. Show that $\operatorname{Cl}(B)$ is the quotient of $\operatorname{Cl}(A)$ by the subgroup that the classes of the $\mathfrak{p} \in T$ generate.
4. Take from the source: for each free abelian group $F$ there is a Dedekind domain $A$ with $\operatorname{Cl}(A) \cong F$ in which each class other than $0$ contains a maximal ideal. Deduce that each abelian group is the class group of a Dedekind domain.
:::

## Talk about it

1. "A line bundle has no functions, but it has quotients." Explain this sentence with $\mathcal{O}(1)$ and with the ideal $(2, 1 + \sqrt{-5})$.
2. Weil divisors are easy to draw, and Cartier divisors are easy to pull back. Find an example where the pullback of a Weil divisor makes trouble. Use the cone.
3. The class group of a ring of integers and the class group of a curve have one definition now. Which facts about the first have a partner for the second, and which have none?

Project: for the cones $uv = w^n$ with $n \leq 6$ find generators of the ideals of $mL$ for $0 \leq m < n$, and the rank of their fibres at the vertex. Guess a rule and prove it with the monomials $s^at^b$. Then do the same for the subring of $k[s, t]$ that the monomials of degree divisible by $3$ span.
