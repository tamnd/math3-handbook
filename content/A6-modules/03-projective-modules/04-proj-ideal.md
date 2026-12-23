---
title: An ideal that is projective and not free
---

## The ideal

Let $R = \mathbb{Z}[\sqrt{-5}]$ and $I = (2, 1 + \sqrt{-5})$. An element $2u + (1 + \sqrt{-5})v$ of $I$ is $a + b\sqrt{-5}$ with $a \equiv b \pmod 2$, and every such element is in $I$, since $a + b\sqrt{-5} = b(1 + \sqrt{-5}) + (a - b)$ with $a - b$ even. So
$$ I = \{ a + b\sqrt{-5} : a \equiv b \pmod 2 \} . $$ {#eq:proj-ideal}
@sec:ufd-failure proved that $I$ is not principal. A generator would have a norm (@def:idom-norm) that divides $N(2) = 4$ and $N(1 + \sqrt{-5}) = 6$, so its norm would be $1$ or $2$. No element has norm $a^2 + 5b^2 = 2$, and an element of norm $1$ is a unit, while $1 \notin I$. @fig:proj-ideal draws $I$ inside $R$.

::: figure fig:proj-ideal {fig=a6-proj-ideal width=0.9}
The ring $\mathbb{Z}[\sqrt{-5}]$ and the ideal $I = (2, 1 + \sqrt{-5})$ as lattices in the complex plane. $I$ is the set of all $a + b\sqrt{-5}$ with $a \equiv b \pmod 2$, and its basis cell has twice the area of the cell of the ring. No element has norm $2$, so $I$ is not principal. It is a projective module that is not free.
:::

## A splitting by hand

To show that $I$ is projective we write it as a direct summand of $R^2$. Let
$$ \psi: R^2 \to I, \quad \psi(r, s) = 2r + (1 + \sqrt{-5})s, \qquad \varphi: I \to R^2, \quad \varphi(x) = \Bigl(-x, \tfrac{1 - \sqrt{-5}}{2}\,x\Bigr) . $$ {#eq:proj-psi-phi}
The map $\psi$ is onto by the definition of $I$. The map $\varphi$ is computed in the field $\mathbb{Q}(\sqrt{-5})$, and its values lie in $R^2$: for $x = 2u + (1 + \sqrt{-5})v$,
$$ \tfrac{1 - \sqrt{-5}}{2}\,x = (1 - \sqrt{-5})u + 3v , $$
since $(1 - \sqrt{-5})(1 + \sqrt{-5}) = 6$. Both maps are $R$-linear.

::: theorem thm:proj-ideal-not-free (A projective ideal that is not free) {lean="none: the proof needs arithmetic in the ring ℤ[√-5], a long computation that is not in Lean yet"}
Let $R = \mathbb{Z}[\sqrt{-5}]$ and $I = (2, 1 + \sqrt{-5})$.

1. $\psi\varphi = \mathrm{id}_I$, so $R^2 \cong I \oplus \ker \psi$ and $I$ is projective.
2. $I$ is not free.
3. $\ker \psi \cong I$, so $I \oplus I \cong R^2$.
:::

::: proof
1. For $x \in I$, $\psi\varphi(x) = -2x + (1 + \sqrt{-5})\tfrac{1 - \sqrt{-5}}{2}x = -2x + 3x = x$. So $\varphi$ splits the sequence $0 \to \ker \psi \to R^2 \xrightarrow{\psi} I \to 0$, and $R^2 \cong I \oplus \ker \psi$. Then $I$ is projective by @thm:proj-equivalent.

2. Any two elements $x, y$ of $I$ satisfy $y \cdot x - x \cdot y = 0$, a relation with coefficients $y$ and $-x$ in $R$. So two different elements of $I$ cannot both lie in a basis, and a basis of $I$ has at most one element. Since $I \neq 0$, a basis would be one element $\alpha$, and then $I = R\alpha$ would be principal, which it is not.

3. Let $(r, s) \in \ker \psi$, so $2r = -(1 + \sqrt{-5})s$. The map $(r, s) \mapsto s$ is one to one on $\ker \psi$, since $r$ is fixed by $s$ in the domain $R$. Its image is the set of $s$ with $(1 + \sqrt{-5})s \in 2R$. For $s = a + b\sqrt{-5}$, the product $(1 + \sqrt{-5})s = (a - 5b) + (a + b)\sqrt{-5}$ is in $2R$ exactly when $a + b$ and $a - 5b = (a + b) - 6b$ are even, that is, when $s \in I$ by @eq:proj-ideal. So $\ker \psi \cong I$, and $R^2 \cong I \oplus I$ by 1.
:::

The proof of 2 works for every nonzero ideal of a commutative domain: such an ideal is free exactly when it is principal. So the ideals of a domain that are not principal are never free, and the theorem shows that some of them are still projective.

## The idempotent of the ideal

The composite $\varphi\psi: R^2 \to R^2$ is an idempotent with image $\varphi(I) \cong I$, by form 4 of @thm:proj-equivalent. Its matrix has the columns $\varphi\psi(e_1) = \varphi(2)$ and $\varphi\psi(e_2) = \varphi(1 + \sqrt{-5})$:
$$ e = \begin{pmatrix} -2 & -1 - \sqrt{-5} \\ 1 - \sqrt{-5} & 3 \end{pmatrix} . $$ {#eq:proj-ideal-idempotent}
Its trace is $1$. A direct product checks $e^2 = e$, and @alg:proj-idempotent in @sec:proj-idempotents does it by machine. The matrix $1 - e$ is the idempotent with image $\ker \psi$, which part 3 identified with $I$.

## Steinitz's theorem

The ring $\mathbb{Z}[\sqrt{-5}]$ is the ring of integers of the field $\mathbb{Q}(\sqrt{-5})$. Steinitz described all finitely generated projective modules over such rings [@steinitz1911]. We state his theorem without proof; A7 proves it for Dedekind domains, and T2 uses it.

::: theorem thm:proj-steinitz (Steinitz) {lean="none: the Steinitz classification of modules over a Dedekind domain is not in Mathlib"}
Let $R$ be the ring of integers of a number field.

1. For nonzero ideals $J$ and $J'$, $J \oplus J' \cong R \oplus JJ'$.
2. Every finitely generated projective $R$-module $P \neq 0$ is isomorphic to $R^{n - 1} \oplus J$ for some $n \geq 1$ and some nonzero ideal $J$.
3. $R^{n - 1} \oplus J \cong R^{m - 1} \oplus J'$ exactly when $n = m$ and $J' = \lambda J$ for some nonzero $\lambda$ in the field of fractions.
:::

For $R = \mathbb{Z}[\sqrt{-5}]$, part 1 gives $I \oplus I \cong R \oplus I^2$, and $I^2 = (2)$ (@ex:ufd-ideal-factorization) is isomorphic to $R$. This is part 3 of @thm:proj-ideal-not-free again. Part 3 of the theorem says that $R \oplus I$ is not isomorphic to $R^2$, since $I$ is not of the form $\lambda R$. So $I$ cannot be made free by adding one copy of $R$. @sec:proj-stably-free looks at modules that can.

::: check chk:proj-ideal
1. Decide which of $4$, $3 + \sqrt{-5}$, $1 + 2\sqrt{-5}$ and $6$ lie in $I$.
2. Compute $\varphi(2)$ and $\varphi(1 + \sqrt{-5})$ and check the columns of @eq:proj-ideal-idempotent.
3. Find an element $(r, s) \neq 0$ of $\ker \psi$.
:::
