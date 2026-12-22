---
title: Square roots of $-1$ modulo $5^n$
---

No integer has the square $-1$, but modulo $5$ there are two: $2^2 = 4 \equiv -1$ and $3^2 = 9 \equiv -1$. What happens modulo $25$? A solution $x$ is $2$ or $3$ modulo $5$. Put $x = 2 + 5s$. Then
$$ x^2 + 1 = 5 + 20s + 25s^2 \equiv 5(1 + 4s) \pmod{25} , $$
so $1 + 4s \equiv 0 \pmod 5$, and $s = 1$ gives $x = 7$. In the same way $7 + 25s$ solves the equation modulo $125$ for $s = 2$, and $57 + 125s$ solves it modulo $625$ for $s = 1$. We get
$$ 2^2 + 1 = 5 , \qquad 7^2 + 1 = 2 \cdot 5^2 , \qquad 57^2 + 1 = 26 \cdot 5^3 , \qquad 182^2 + 1 = 53 \cdot 5^4 . $$ {#eq:acmp-four-squares}

Each step has one choice of $s$ modulo $5$, because the equation for $s$ is linear with the coefficient $2x \not\equiv 0 \pmod 5$. So the residue $2$ modulo $5$ starts one path through the tree of residues in @fig:acmp-opening. The residue $3$ starts the other path $3, 18, 68, 443, \dots$, the negatives of the first.

## One object instead of a sequence

The integers $2, 7, 57, 182$ are approximations of a solution. No integer is the exact solution, but the whole sequence of residues can serve as one. Take all the sequences
$$ (x_1, x_2, x_3, \dots) , \qquad x_n \in \mathbb{Z}/5^n , \qquad x_{n+1} \equiv x_n \pmod{5^n} , $$ {#eq:acmp-compatible}
and add and multiply them term by term. This gives the ring $\mathbb{Z}_5$ of the 5-adic integers, the inverse limit of the rings $\mathbb{Z}/5^n$ that A5 used for Galois groups (@def:igal-inverse-limit). An integer $a$ is the constant sequence of its residues. The sequence $i = (2, 7, 57, 182, \dots)$ satisfies $i^2 = -1$ in $\mathbb{Z}_5$.

The same construction works for polynomials. In $k[x]$ the element $1 - x$ has no inverse, but
$$ (1 - x)(1 + x + x^2 + \dots + x^{n-1}) = 1 - x^n $$
is $1$ modulo $x^n$. The compatible sequence of these sums is the power series $1 + x + x^2 + \cdots$ in $k[[x]]$. The ideal $(x)$ takes the place of $(5)$.

This chapter does this for any ring $A$, any ideal $I$ and any module $M$. @sec:acmp-topology makes "close modulo a high power of $I$" into a topology, and @sec:acmp-completion adds the missing limits. For Noetherian rings the construction behaves well. The Artin-Rees lemma of @sec:acmp-artin-rees shows that completion keeps exact sequences (@sec:acmp-exact), and which elements are lost on the way (@sec:acmp-krull-intersection). The completion is again a Noetherian ring (@sec:acmp-noetherian). @sec:acmp-hensel lifts roots by Newton's method, as we did here by hand. @fig:acmp-map shows how the results depend on one another.

::: figure fig:acmp-map {fig=a7-acmp-map width=0.85}
The steps of the chapter. The Artin-Rees lemma, for finitely generated modules over a Noetherian ring, gives exactness and the Krull intersection theorem.
:::

::: check chk:acmp-opening
1. Continue the path: find $s$ with $(182 + 625s)^2 + 1 \equiv 0 \pmod{5^5}$.
2. Show that $x^2 \equiv -1 \pmod 4$ has no solution. Which step of the lifting fails for $p = 2$?
3. Is there an element of $\mathbb{Z}_5$ with the square $5$? Look modulo $25$.
:::
