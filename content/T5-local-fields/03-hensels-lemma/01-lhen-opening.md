---
title: Three roots that cannot be seen modulo 2
---

Take the polynomial
$$ P(x) = x^3 + x^2 - 2x + 8 . $$ {#eq:lhen-cubic}
It belongs to Dedekind's cubic field of T2 (@prop:ramk-no-power-basis): if $a$ is a root of $x^3 - x^2 - 2x - 8$, then $-a$ is a root of $P(x)$. How many roots does $P(x)$ have in $\mathbb{Z}_2$?

Modulo $2$ we have $P(x) \equiv x^2(x + 1)$. The root $1$ is simple, so @thm:padl-hensel lifts it to a root in $\mathbb{Z}_2$. The root $0$ is double. It can hide two roots, or one double root, or no root at all.

We look at higher powers of $2$. A root in $\mathbb{Z}_2$ gives a solution of $P(x) \equiv 0$ modulo each power $2^m$. The solutions modulo $4$ are $0$, $1$ and $2$. Modulo $8$ they are $0, 1, 2, 4, 6$, and modulo $16$ they are $2, 4, 9, 10, 12$. There are never more than five, and only three of them continue forever. @fig:lhen-opening shows the classes that contain a root. The two classes of even roots part modulo $4$, and all three roots are
$$ 42 , \qquad 44 , \qquad 169 \pmod{256} . $$ {#eq:lhen-cubic-roots}

::: figure fig:lhen-opening {fig=t5-lhen-opening width=0.95}
The residue classes modulo $2, 4, 8, \dots, 256$ that contain a root of $P(x) = x^3 + x^2 - 2x + 8$ in $\mathbb{Z}_2$. The odd root has its own class from the start. The two even roots lie in the same class modulo $2$ and in different classes modulo $4$.
:::

So the reduction modulo $2$ sees one root, and the other two are there all the same. How can we be sure of them after finitely many steps? One identity gives the answer away:
$$ P(x) = x(x - 1)(x + 2) + 8 . $$ {#eq:lhen-cubic-split}
Modulo $8$ the polynomial has three factors of degree $1$. They are different, but not coprime modulo $2$, since $x \equiv x + 2$. The error $8$ is small, and the factors $x$ and $x + 2$ differ by $2$. We will prove that the error is small enough because $\lvert 8 \rvert_2 < \lvert 2 \rvert_2^2$.

This gives the plan of the chapter. First we lift the coprime factors $x^2$ and $x + 1$ (@sec:lhen-factorization). Then we lift factors that are not coprime, if the error is small compared with their resultant (@sec:lhen-several).

::: pitfall pit:lhen-solutions-not-roots (A solution modulo a power is not a root)
Modulo $8$ the congruence $P(x) \equiv 0$ has the solution $x = 0$, and modulo $16$ no solution lies over it. The class $0$ modulo $8$ contains no root. A solution modulo $2^m$ is a promise only if a theorem says so.
:::

::: check chk:lhen-opening
1. Which of the solutions $0, 1, 2, 4, 6$ modulo $8$ are the reduction of a root in $\mathbb{Z}_2$?
2. The three roots in @eq:lhen-cubic-roots have the sum $255$. Which coefficient of $P(x)$ explains this?
3. Find the solutions of $x^2 \equiv 5$ modulo $2$, $4$ and $8$. Does $x^2 - 5$ have a root in $\mathbb{Z}_2$?
:::
