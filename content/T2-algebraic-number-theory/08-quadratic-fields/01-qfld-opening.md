---
title: Primes x² + ny²
---

Fermat's theorem says which primes are sums of two squares. The question for $x^2 + ny^2$ looks like a small change, but for $n = 5$ something new happens.

## Two forms for one field

Let $p$ be a prime that does not divide $20$. If $p = x^2 + 5y^2$, then $p$ does not divide $y$, and $-5 \equiv (x/y)^2 \pmod p$. So $-5$ is a square modulo $p$. The converse is false. We have $2^2 \equiv -5 \pmod 3$ and $3^2 \equiv -5 \pmod 7$, but $x^2 + 5y^2$ is never $3$ or $7$.

Ideals explain what is missing. When $-5$ is a square modulo $p$, then $(p) = \mathfrak{p}\mathfrak{p}'$ in $\mathbb{Z}[\sqrt{-5}]$, with $\operatorname{N}\mathfrak{p} = p$. If $\mathfrak{p}$ has a generator $x + y\sqrt{-5}$, then $p = x^2 + 5y^2$. The other primes are those for which $\mathfrak{p}$ is not principal. For them we use that $\operatorname{Cl}(\mathbb{Q}(\sqrt{-5}))$ has two classes (@prop:dede-class-z-sqrt-5). The ideal $\mathfrak{p}_2 = \mathbb{Z}2 + \mathbb{Z}(1 + \sqrt{-5})$ is in the other class. So $\mathfrak{p}\mathfrak{p}_2 = (\xi)$ for an element $\xi = 2x + (1 + \sqrt{-5})y$ of $\mathfrak{p}_2$, and
$$ 2p = \operatorname{N}(\xi) = (2x + y)^2 + 5y^2 = 4x^2 + 4xy + 6y^2 . $$
Hence $p = 2x^2 + 2xy + 3y^2$. This is the second form of the introduction. It is the norm on the ideal $\mathfrak{p}_2$, divided by the norm of $\mathfrak{p}_2$.

So each prime $p \nmid 20$ for which $-5$ is a square has exactly one of the two forms. It cannot have both, because $\mathfrak{p}$ is principal or not, and the computation can be read backward. This step is @lem:qfld-values below. The same argument for all ideals explains why no number was a norm in both classes in @fig:idfn-classes, up to the bound there.

## What a congruence can see

The two kinds of primes also differ modulo $20$. If $p = x^2 + 5y^2$ is odd, then one of $x$ and $y$ is even, so $p \equiv 1 \pmod 4$. Modulo $5$ we have $p \equiv x^2 \equiv \pm 1$. Together $p \equiv 1$ or $9 \pmod{20}$. If $p = 2x^2 + 2xy + 3y^2$ is odd, then $y$ is odd, and
$$ 2p = (2x + y)^2 + 5y^2 \equiv 1 + 5 = 6 \pmod 8 , $$
so $p \equiv 3 \pmod 4$. Modulo $5$ the number $2p$ is a square, so $p \equiv \pm 2$. Together $p \equiv 3$ or $7 \pmod{20}$.

So for $n = 5$ a congruence modulo $20$ decides between the forms. For $n = 14$ this fails. The primes $23 = 3^2 + 14 \cdot 1^2$ and $79 = 2 \cdot 6^2 + 7 \cdot 1^2$ are both $23$ modulo $56$. The first is $x^2 + 14y^2$ and the second is not. This chapter explains both facts.

The plan has three steps. @sec:qfld-character answers the question whether $p$ splits, by a character modulo $\lvert d \rvert$. @sec:qfld-forms lists the classes of ideals as reduced forms. @sec:qfld-genus finds how much of the class a congruence can see. The answer is: the class up to squares.

::: check chk:qfld-opening
1. Write $61$ and $109$ as $x^2 + 5y^2$, and $43$ and $67$ as $2x^2 + 2xy + 3y^2$.
2. The primes $2$ and $5$ divide $20$. Which of the two forms do they have?
3. Let $p$ and $q$ be primes of the form $2x^2 + 2xy + 3y^2$. Use ideal classes to show that $pq = x^2 + 5y^2$ has a solution, and find one for $p = 3$, $q = 7$.
:::
