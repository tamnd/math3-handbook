---
title: A line with a point at infinity over the integers
---

## Two lines and one rule

Over a field $k$, a point of the projective line is a ratio $(x_0 : x_1)$. If $x_0 \ne 0$, it is given by the number $t = x_1/x_0$. If $x_1 \ne 0$, it is given by $u = x_0/x_1$. If both are nonzero, then $u = 1/t$. So $\mathbb{P}^1$ is two copies of the line, glued where $t \ne 0$ and $u \ne 0$ (@ex:vspc-origins). The rule $u = 1/t$ has coefficients in $\mathbb{Z}$, so nothing in it needs a field.

Take $U_0 = \operatorname{Spec}\mathbb{Z}[t]$ and $U_1 = \operatorname{Spec}\mathbb{Z}[u]$, two affine lines over the integers (@sec:aff-points). The open set $D(t) \subseteq U_0$ has the ring $\mathbb{Z}[t, t^{-1}]$, and $D(u) \subseteq U_1$ has the ring $\mathbb{Z}[u, u^{-1}]$. The isomorphism of rings with $u \mapsto t^{-1}$ gives an isomorphism $D(t) \to D(u)$ (@cor:aff-duality). By @thm:lrs-glue-spaces the two lines glue to one locally ringed space. This is the *projective line over* $\mathbb{Z}$, and we write $\mathbb{P}^1_{\mathbb{Z}}$.

A point of $U_0$ that is not in $D(t)$ is a prime ideal that contains $t$. These are $(t)$ and $(p, t)$ for the prime numbers $p$. So $\mathbb{P}^1_{\mathbb{Z}}$ consists of $U_1$ and one more point in the fibre over each prime number and over $(0)$.

## The functions

A function on $\mathbb{P}^1_{\mathbb{Z}}$ is a pair of a polynomial $f(t) \in \mathbb{Z}[t]$ and a polynomial $g(u) \in \mathbb{Z}[u]$ that agree on the overlap, that is,
$$ f(t) = g(t^{-1}) \quad \text{in } \mathbb{Z}[t, t^{-1}] . $$
The left side has no negative powers of $t$, and the right side has no positive ones. So $f = g$ is a constant, and the global functions on $\mathbb{P}^1_{\mathbb{Z}}$ are the integers. If $\mathbb{P}^1_{\mathbb{Z}}$ were affine, it would be isomorphic to $\operatorname{Spec}\mathbb{Z}$ (@cor:aff-canonical-map). But its fibre over $2$ has more than one point. So it is not affine, and we cannot study it by one ring.

## Paths and where they meet

Let $a$ and $b$ be coprime integers. For a prime $p$ they are not both $0$ in $\mathbb{F}_p$, so $(a : b)$ is a point of the projective line over $\mathbb{F}_p$. These points form the path of the number $t = b/a$ in @fig:schm-opening. The path of an integer $c$ is $(1 : c)$, and the path of $\infty$ is $(0 : 1)$.

Two paths $(a : b)$ and $(c : d)$ pass the same point over $p$ exactly when the two vectors are proportional in $\mathbb{F}_p^2$, that is, when
$$ p \ \text{ divides } \ ad - bc . $$ {#eq:schm-meet}
For $0$ and $2$ the determinant is $1 \cdot 2 - 0 \cdot 1 = 2$, so the paths meet over $2$ only. For $3/5$ and $\infty$ it is $5 \cdot 1 - 3 \cdot 0 = 5$. For $3/5$ and $2$ it is $5 \cdot 2 - 3 \cdot 1 = 7$. For an integer $c$ and $\infty$ it is $1$, so an integer never meets $\infty$.

Over a field, two different points of $\mathbb{P}^1$ stay different. Over $\mathbb{Z}$, the paths of two different rational numbers can meet at finitely many primes, and @sec:schm-computing finds these primes by a program. In @sec:schm-projective-points we shall see that the path is a morphism $\operatorname{Spec}\mathbb{Z} \to \mathbb{P}^1_{\mathbb{Z}}$.

::: check chk:schm-opening
1. Which points does the path of $4/9$ pass over $2$, $3$, $5$ and $7$?
2. Over which primes do the paths of $1/2$ and $5/3$ meet?
3. Glue the two lines by $u = -1/t$. Find the global functions. Is the result isomorphic to $\mathbb{P}^1_{\mathbb{Z}}$?
4. Can you glue the two lines by $u = 2/t$?
:::
