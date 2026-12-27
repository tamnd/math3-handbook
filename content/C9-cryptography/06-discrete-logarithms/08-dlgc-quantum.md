---
title: The quantum attack
---

Every attack so far in this chapter takes time that grows faster than any power of $\log q$. In 1994 Shor showed that a quantum computer would find discrete logarithms in polynomial time [@shor1997]. This section shows the classical half of his method. A discrete logarithm is hidden in the periods of a function of two variables, and the periods form a lattice from which the logarithm can be read off. The quantum half finds the lattice, and we only state it.

## Periods of a function of two variables

Let $\mathbb{G}$ be a group of prime order $q$ with generator $g$, and let $h = g^x$ be the element whose logarithm we want. Define
$$ f : \mathbb{Z}^2 \to \mathbb{G}, \qquad f(s, t) = g^s h^{-t} . $$ {#eq:dlgc-two-variables}
Anyone can compute $f$ from $g$ and $h$, with $O(\log q)$ group operations for each value, without knowing $x$. Since $f(s, t) = g^{s - tx}$, the value depends only on $s - tx$ modulo $q$. So $f$ is constant along the steps that keep $s - tx$ fixed, and these steps hide $x$.

::: proposition prop:dlgc-period-lattice (The period lattice)
Let $g$ have prime order $q$, let $h = g^x$, and let $f$ be the map @eq:dlgc-two-variables. Let
$$ L = \{ (s, t) \in \mathbb{Z}^2 : s \equiv t x \pmod q \} . $$

1. For all $(s, t)$ and $(s', t')$ in $\mathbb{Z}^2$, $f(s, t) = f(s', t')$ if and only if $(s - s', t - t') \in L$.
2. $L$ is a subgroup of $\mathbb{Z}^2$ with basis $(q, 0)$ and $(x, 1)$, and it has index $q$ in $\mathbb{Z}^2$.
3. If $(s, t) \in L$ and $q \nmid t$, then $x \equiv s t^{-1} \pmod q$.
4. The pairs $(c, d) \in (\mathbb{Z}/q\mathbb{Z})^2$ with $cs + dt \equiv 0 \pmod q$ for all $(s, t) \in L$ are the $q$ pairs $(c, -cx)$. For each such pair with $c \ne 0$, $x \equiv -d c^{-1} \pmod q$.
:::

::: proof
1. We have $f(s, t) = g^{s - tx}$ and $f(s', t') = g^{s' - t'x}$. Since $g$ has order $q$, two powers of $g$ are equal exactly when their exponents are congruent modulo $q$. So the values are equal if and only if $(s - s') \equiv (t - t') x \pmod q$, which says that $(s - s', t - t') \in L$.

2. The map $\phi : \mathbb{Z}^2 \to \mathbb{Z}/q\mathbb{Z}$, $\phi(s, t) = (s - tx) \bmod q$, is a homomorphism, and $L$ is its kernel, so $L$ is a subgroup. The map is onto, since $\phi(s, 0) = s \bmod q$. So $\mathbb{Z}^2 / L \cong \mathbb{Z}/q\mathbb{Z}$ and $L$ has index $q$. Both $(q, 0)$ and $(x, 1)$ lie in $L$. If $(s, t) \in L$, then $s - tx = kq$ for an integer $k$, and $(s, t) = k (q, 0) + t (x, 1)$. The coefficients are unique, since the second coordinate fixes $t$ and then the first fixes $k$. So the two vectors are a basis.

3. If $s \equiv tx$ and $t$ is a unit modulo the prime $q$, multiply by $t^{-1}$.

4. A pair $(c, d)$ is orthogonal to all of $L$ modulo $q$ if and only if it is orthogonal to the two basis vectors. The first condition is $cq \equiv 0$, which always holds. The second is $cx + d \equiv 0$, so $d \equiv -cx$. This gives one pair for each $c \in \mathbb{Z}/q\mathbb{Z}$. If $c \ne 0$, then $c$ is a unit and $x \equiv -d c^{-1}$.
:::

Parts 3 and 4 give two ways to read off $x$. Part 3 needs one nonzero period with $q \nmid t$. Part 4 needs one nonzero pair from the set of orthogonal pairs, which is called the dual of $L$ modulo $q$. Shor's method gives the second kind of information: a uniform pair from the dual. Then $c \ne 0$ with probability $1 - 1/q$.

::: example ex:dlgc-period-lattice (A lattice of index 11)
The number 2 has order 11 modulo 23, since $2^{11} = 2048 = 89 \cdot 23 + 1$. Take $g = 2$ and $h = 8 = 2^3$, so $x = 3$. Then $f(5, 1) = 2^5 \cdot 8^{-1} = 4$ and $f(8, 2) = 2^8 \cdot 8^{-2} = 2^2 = 4$, and the difference $(3, 1)$ is a period. By part 3 it gives $x = 3 \cdot 1^{-1} = 3$. The dual pairs are $(c, -3c)$ modulo 11, for example $(1, 8)$ and $(2, 5)$. From $(2, 5)$, part 4 gives $x = -5 \cdot 2^{-1} = -5 \cdot 6 = -30 \equiv 3 \pmod{11}$. @fig:dlgc-lattice shows the lattice.
:::

::: figure fig:dlgc-lattice {fig=c9-dlgc-lattice width=0.95}
The period lattice of $f(s, t) = 2^s \cdot 8^{-t}$ modulo 23, a group of order $q = 11$ with $x = 3$. The dark points are the periods, where $f = 1$: in each row they move 3 to the right as $t$ grows by 1. The arrows are the basis $(11, 0)$, $(3, 1)$, and the shaded parallelogram has area $11$, the index of $L$. The two hollow points have the same value $f = 4$, and their difference $(3, 1)$ is a period.
:::

## What the quantum computer does

A classical algorithm can evaluate $f$, but it sees a period only when two values collide, and by @thm:dlgc-generic-bound a generic algorithm needs about $\sqrt{q}$ operations for that. A quantum computer evaluates $f$ on a superposition of all pairs $(s, t)$ at once, and a Fourier transform turns the hidden periods into a measurable pattern.

::: theorem thm:dlgc-shor (Shor's algorithm, stated)
There is a quantum algorithm with the following property. Given a prime $p$, a primitive root $r$ modulo $p$ and a unit $y$, it returns the index of $y$ to the base $r$ with probability at least a positive constant. Its running time, quantum and classical steps together, is polynomial in $\log p$ [@shor1997].
:::

For the running group this is enough. If $g$ has order $q$ and $h = g^x$, two runs give $\log_r g$ and $\log_r h$. Then $\log_r h \equiv x \log_r g \pmod{p - 1}$, and $x$ follows by the division at the end of @ex:dlgc-index-calculus.

In the idealized form that fits this section, each run evaluates $f$ once on a superposition and returns a pair $(c, d)$ that is uniform in the dual of $L$ modulo $q$. Then part 4 of @prop:dlgc-period-lattice does the rest. We give no proof, since the proof needs the quantum model of computation, which this volume does not set up. The method uses only the group law of $\mathbb{G}$ and the fact that each element has one encoding, so it applies to the curve groups of Chapter 7 too. Proos and Zalka worked out the steps for curves over prime fields [@prooszalka2003]. The same idea finds the order of a unit modulo $N$, and so it factors $N$ and breaks the RSA problem of Chapter 5.

So both problems of this part of the volume fall to a large quantum computer. As of 2026, no quantum computer is publicly known that can run the algorithm at the sizes of @sec:dlgc-index-calculus. This is a fact about a date. An exchange that is recorded today can still be broken by a machine that is built later, so a secret that must stay secret for many years needs protection against this attack now. Chapter 11 treats standards that are made for this purpose.

::: check chk:dlgc-quantum
In @ex:dlgc-period-lattice, is $(14, 1)$ a period? A run of Shor's method returns a dual pair with $c = 4$. What is $d$, and what does part 4 of @prop:dlgc-period-lattice give?
:::
