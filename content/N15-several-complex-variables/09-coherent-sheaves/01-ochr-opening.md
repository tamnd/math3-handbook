---
title: Relations
---

Let $f_1, \dots, f_q$ be holomorphic functions on an open set $\Omega \subseteq \mathbb{C}^n$. A *relation* between them on an open set $U \subseteq \Omega$ is a vector $(a_1, \dots, a_q)$ of holomorphic functions on $U$ with

$$ a_1f_1 + a_2f_2 + \dots + a_qf_q = 0 \quad \text{on } U . $$ {#eq:ochr-relation}

If $a$ and $b$ are relations and $h$ is holomorphic on $U$, then $a + b$ and $ha$ are relations. So the relations on $U$ form a module over the ring $\mathcal{O}(U)$. In the same way the relations between the germs of the $f_i$ at a point $c$ form a module over $\mathcal{O}_{n, c}$.

::: example ex:ochr-two (Two and three functions)
*The pair $(z, w)$.* Let $(a, b)$ be a relation of germs at $c \in \mathbb{C}^2$, so $az = -bw$. The germ of $w$ at $c$ is a prime element or a unit, and it does not divide $z$ in the first case. So $a = hw$ for some germ $h$. Then $hwz = -bw$ and $b = -hz$. Hence at each point $c$

$$ (a, b) = h \cdot (w, -z) . $$ {#eq:ochr-pair}

*The triple $(z^2, zw, w^2)$.* Two relations are $(w, -z, 0)$ and $(0, w, -z)$. Let $(a, b, e)$ be any relation at $c$. From $az^2 + bzw + ew^2 = 0$ we see that $z$ divides $ew^2$, so $e = -hz$ for a germ $h$. We subtract $h \cdot (0, w, -z)$. The rest is $(a, b - hw, 0)$ with $az^2 + (b - hw)zw = 0$, so $az + (b - hw)w = 0$. By @eq:ochr-pair it is a multiple of $(w, -z, 0)$. So

$$ (a, b, e) = g \cdot (w, -z, 0) + h \cdot (0, w, -z) . $$ {#eq:ochr-triple}

The two relations generate all others, at each point $c \in \mathbb{C}^2$.
:::

In both cases we have a finite list of relations that generates the relations of the germs at *each* point. In general two questions arise.

1. *At one point.* The relations of the germs at $c$ are a submodule of $\mathcal{O}_{n, c}^q$. The ring is Noetherian by @thm:wprp-noetherian. So by @prop:noeth-fg-module finitely many relations generate them.
2. *At near points.* The finitely many relations from question 1 are vectors of functions near $c$. Let $c'$ be a near point. Do their germs at $c'$ generate all relations at $c'$? A relation at $c'$ is a vector of functions near $c'$, and it need not be defined at $c$. So the answer to question 1 says nothing about it.

For the pair and the triple the answer is yes, by a direct computation. For $n = 1$ it is yes too. Near $c$ we have $f_i = (z - c)^{m_i}u_i$ with functions $u_i$ without zeros, if we leave out the functions that are $0$ near $c$. Let $m_1$ be the smallest exponent. Then $f_i = g_if_1$ with $g_i$ holomorphic near $c$, and the relations with $a_1 = -\sum_{i > 1} a_ig_i$ are all relations, at each near point.

Smooth functions show that there is something to prove.

::: example ex:ochr-smooth (A smooth function with too many relations)
Let $\varphi(x) = e^{-1/x}$ for $x > 0$ and $\varphi(x) = 0$ for $x \le 0$. This is a smooth function on $\mathbb{R}$. Let $\mathcal{E}_0$ be the ring of germs of smooth functions at $0$, and let

$$ J = \{\psi \in \mathcal{E}_0 : \psi\varphi = 0\} $$ {#eq:ochr-smooth-ideal}

be the relations of the one function $\varphi$. For $x > 0$ we have $\varphi(x) \ne 0$. So $J$ consists of the germs that are $0$ for all small $x > 0$. For example $\varphi(-x) \in J$, so $J \ne 0$.

Let $\psi \in J$. By continuity $\psi(0) = 0$, so $\psi = xg$ with a smooth $g$ by @prop:tgt-hadamard. For small $x > 0$ also $g(x) = 0$, so $g \in J$. Hence $J = xJ$. The germ $x$ is in the maximal ideal of the local ring $\mathcal{E}_0$. If $J$ had finitely many generators, then $J = 0$ by Nakayama's lemma (@thm:jrad-nakayama). So $J$ is not finitely generated.
:::

The curves on the right of @fig:ochr-relations are $\varphi$ and $\varphi(-x)$. From $\psi$ we get the relations $\psi/x, \psi/x^2, \dots$, and none of them is a multiple of the ones before.

The next section gives names to these notions, for functions and for more general objects. Then we answer question 2.

::: check chk:ochr-opening
1. Find two relations that generate all relations of the triple $(z, w, z + w)$ at each point of $\mathbb{C}^2$.
2. Find all $\psi \in \mathcal{E}_0$ with $\psi(x) \cdot x = 0$ near $0$. What is different from @ex:ochr-smooth?
:::
