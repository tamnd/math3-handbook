---
title: Chains in two directions
---

Rings in this chapter are commutative with $1$. A4 called a ring Noetherian when every rising chain of ideals stops (A4, @def:noeth-acc). By A4, @thm:noeth-equivalent, this holds exactly when every nonempty set of ideals has a maximal element, and exactly when every ideal is finitely generated. A4 called a ring Artinian when every falling chain of ideals stops (A4, @def:noeth-artinian).

The Artinian condition has a second form, the minimal condition: every nonempty set of ideals has a minimal element. The step from 1 to 2 in the proof of A4, @thm:noeth-equivalent, with every inclusion reversed, gives one direction. Conversely, the set of the terms of a falling chain has a minimal element $I_n$, and the chain stops at $n$. We use both forms below without comment, and the same holds for modules.

Why do rising chains stop in $\mathbb{Z}$? An ideal is $(a)$ with $a \ge 0$, and $(a) \subsetneq (b)$ means that $b$ divides $a$ and $b < a$, when $a \neq 0$. So a strict rising chain that starts at $(a) \neq 0$ has at most as many steps as $a$ has prime factors, counted with repetition. A chain that starts at $(0)$ moves to a nonzero ideal at the first step. Falling chains are another matter, since $(2^n) \supsetneq (2^{n + 1})$ for every $n$. So $\mathbb{Z}$ is Noetherian and not Artinian, and so is $k[x]$, with the chain $(x) \supsetneq (x^2) \supsetneq \cdots$.

In $\mathbb{Z}/12$ the ideals are $(d)$ for the six divisors $d$ of $12$, and $(d) \subseteq (e)$ exactly when $e \mid d$. A finite ring has finitely many ideals, so it has both chain conditions. @fig:nart-lattice-z12 draws the six ideals. Every maximal chain has length $3$, for example
$$ (0) \subsetneq (4) \subsetneq (2) \subsetneq (1) , $$ {#eq:nart-chain-z12}
and there are three such chains. The number $3$ counts the prime factors of $12 = 2 \cdot 2 \cdot 3$. In the language of A6 it is the length of $\mathbb{Z}/12$ as a module over itself (A6, @def:flen-length). @sec:nart-akizuki shows that every Artinian ring has finite length in this sense.

::: figure fig:nart-lattice-z12 {fig=a7-nart-lattice-z12 width=0.5}
The ideals of $\mathbb{Z}/12$, with the larger ideals higher up. The two maximal ideals $(2)$ and $(3)$ are filled. Each path from $(0)$ to $(1)$ has three steps.
:::

The ring $k[x_1, x_2, \dots]$ of polynomials in countably many variables has neither condition. The chain $(x_1) \subsetneq (x_1, x_2) \subsetneq (x_1, x_2, x_3) \subsetneq \cdots$ rises forever. The chain $(x_1) \supsetneq (x_1^2) \supsetneq \cdots$ falls forever. In the quotient $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ there is one prime ideal. Still the chain $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ rises forever, and $(x_1, x_2, \dots) \supsetneq (x_2, x_3, \dots) \supsetneq \cdots$ falls forever. It returns in @sec:nart-noetherian and @sec:nart-artinian as a warning.

::: example ex:nart-four (Four test rings)
1. $\mathbb{Z}$ and $k[x]$: Noetherian, not Artinian, of dimension $1$.
2. $\mathbb{Z}/12$, $k[x]/(x^n)$ and every finite ring: Noetherian and Artinian, of dimension $0$.
3. $k[x_1, x_2, \dots]$: neither, of infinite dimension.
4. $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$: neither, of dimension $0$.
:::

The pattern in this list is the theorem of @sec:nart-akizuki. The Artinian rings are the Noetherian rings of dimension $0$. Ring 4 shows that dimension $0$ without the Noetherian condition is not enough.

::: check chk:nart-opening
1. Find a strict rising chain of ideals of $\mathbb{Z}$ of length $6$ that starts at $(360)$, and show that none is longer.
2. Is $\mathbb{Q}$ Artinian? Is $\mathbb{Z}_{(p)}$?
3. Why do the chains $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ and $(x_1) \supsetneq (x_1^2) \supsetneq \cdots$ not stop?
:::
