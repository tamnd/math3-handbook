---
title: Why the word solvable
---

The quadratic formula writes the roots of $x^2 + bx + c$ with the operations $+$, $-$, $\times$, $\div$ and one square root. Formulas of the same kind, with cube roots and fourth roots, exist for equations of degree 3 and 4. A root of a polynomial with rational coefficients is expressible by radicals when you can get it from rational numbers by these operations and by taking $k$-th roots. The polynomial is solvable by radicals when all its roots are expressible by radicals. The name of the groups of this chapter comes from this question. This section states the answer and shows one quintic that has no formula. Volume A5 gives the proofs.

## Galois groups

Let $f$ be a polynomial with rational coefficients and distinct roots $\alpha_1, \dots, \alpha_n$ in $\mathbb{C}$. The Galois group of $f$ is the group of the permutations $\sigma$ of the roots that keep every polynomial relation with rational coefficients: if $h(\alpha_1, \dots, \alpha_n) = 0$, then $h(\alpha_{\sigma(1)}, \dots, \alpha_{\sigma(n)}) = 0$. It is a subgroup of $S_n$. For $x^2 - 2$ it is all of $S_2$, since the swap $\sqrt 2 \leftrightarrow -\sqrt 2$ keeps every rational relation. For $x^2 - 4$ it is trivial, since the relation $\alpha_1 - 2 = 0$ holds for the root $\alpha_1 = 2$ and fails for $-2$.

Galois connected radicals with groups. A root extraction $\sqrt[k]{a}$ corresponds to a step with an abelian quotient, and a formula by radicals is a chain of such steps. Volume A5 makes this precise and proves the following theorem.

*The theorem of Galois.* A polynomial with rational coefficients is solvable by radicals exactly when its Galois group is solvable.

By @thm:solv-sn, the groups $S_2$, $S_3$ and $S_4$ are solvable, and so are all their subgroups (@thm:solv-closure). So every equation of degree at most 4 is solvable by radicals, in agreement with the classical formulas. For degree 5, the Galois group can be $S_5$, which is not solvable.

## A quintic without a formula

Let $f(x) = x^5 - 4x + 2$. We show the group-theoretic part of the argument and state the two facts from field theory that it uses.

*The polynomial is irreducible.* We use Eisenstein's criterion. Let $h$ be a polynomial with integer coefficients, and let $p$ be a prime that divides every coefficient of $h$ except the leading one. If $p$ does not divide the leading coefficient and $p^2$ does not divide the constant term, then $h$ does not factor over $\mathbb{Q}$ into polynomials of lower degree. For $f$ take $p = 2$: it divides $-4$ and $2$, and $4$ does not divide $2$.

*It has exactly three real roots.* The derivative $f'(x) = 5x^4 - 4$ vanishes at $x = \pm (4/5)^{1/4} \approx \pm 0.9457$. At these points $f(-0.9457) \approx 5.03 > 0$ and $f(0.9457) \approx -1.03 < 0$. Since $f(x) \to -\infty$ as $x \to -\infty$ and $f(x) \to \infty$ as $x \to \infty$, the graph crosses the axis once before the maximum, once between the two critical points and once after the minimum, as @fig:solv-quintic-roots shows. The other two roots are not real, and they are complex conjugates of each other.

::: figure fig:solv-quintic-roots {fig=a3-solv-quintic-roots width=0.95}
The polynomial $x^5 - 4x + 2$. Left: its graph, with the vertical axis compressed, crosses the real axis three times, near $-1.5185$, $0.5085$ and $1.2436$. Right: the five roots in the complex plane. The two roots that are not real are $z \approx -0.1168 + 1.4384\,i$ and its conjugate $\bar z$, and complex conjugation swaps them.
:::

*Its Galois group is $S_5$.* We take two facts from Volume A5. First, since $f$ is irreducible of degree 5, the order of its Galois group $G$ is divisible by 5. Second, complex conjugation maps roots to roots and keeps every rational relation, so it gives an element of $G$. By Cauchy's theorem (@thm:act-cauchy), $G$ has an element of order 5, which in $S_5$ is a 5-cycle. Complex conjugation fixes the three real roots and swaps the other two, so it is a transposition. A 5-cycle and a transposition generate $S_5$ (@exr:solv-generate-s5), so $G = S_5$.

By @thm:solv-sn, $S_5$ is not solvable. By the theorem of Galois, the roots of $x^5 - 4x + 2$ cannot be written with $+$, $-$, $\times$, $\div$ and radicals, starting from rational numbers. The obstacle is the simple group $A_5 = S_5'$, which the derived series cannot get past.

::: check chk:solv-galois
1. Use Eisenstein's criterion to show that $x^5 - 6x + 3$ is irreducible over $\mathbb{Q}$.
2. How many real roots does $x^5 - 6x + 3$ have? Use the values of the polynomial at the zeros of its derivative.
3. Why can the Galois group of a polynomial of degree 4 never fail to be solvable?
:::
