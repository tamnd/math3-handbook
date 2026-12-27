---
title: Thirty years
---

Chapter 4 ended with a test. For a domain with a boundary of class $C^2$ we look at the second derivatives of a defining function at each boundary point, and we check the sign in @eq:plsh-levi-condition. E. E. Levi found this condition in 1910 [@levi1910]. By @thm:plsh-holomorphy and @thm:plsh-levi each domain of holomorphy with such a boundary passes the test.

Now suppose that a domain passes. Is it a domain of holomorphy? Chapters 3 and 4 do not answer this. A domain could pass the test, and still each holomorphic function on it could extend across one fixed part of the boundary. The question is the **Levi problem**, and the first solution, for $n = 2$, was announced by Oka in 1941 [@noguchi2018].

## A function near one boundary point

Let us see where the difficulty lies. Let $p$ be a strongly pseudoconvex boundary point of $\Omega$. By @prop:plsh-narasimhan there is a biholomorphic map $\Psi$ on a neighborhood $U$ of $p$ such that $\Psi(\Omega \cap U)$ is convex. A convex open set lies on one side of a real hyperplane through a given boundary point. So there is a complex linear function $\ell$ with
$$ \operatorname{Re} \ell\bigl( \Psi(z) - \Psi(p) \bigr) < 0 \qquad \text{for } z \in \Omega \cap U . $$ {#eq:lvpb-support}
The function $g(z) = 1 / \ell(\Psi(z) - \Psi(p))$ is holomorphic on $\Omega \cap U$, and it goes to $\infty$ as $z \to p$. It cannot be extended to a neighborhood of $p$. So the problem is solved near $p$.

::: example ex:lvpb-lucky (A local function that is global)
Let $\Omega = \{ (z, w) \in \mathbb{C}^2 : \lvert w - \bar z \rvert < 1 \}$ and $p = (0, 1)$. Here $\rho = \lvert w - \bar z \rvert^2 - 1 = \lvert z \rvert^2 + \lvert w \rvert^2 - 2 \operatorname{Re}(zw) - 1$ is a defining function with the Levi form $\lvert w_1 \rvert^2 + \lvert w_2 \rvert^2$. Let $q(z, w) = w - 1 - zw$. A direct computation gives
$$ 2 \operatorname{Re} q = \rho - \lvert z \rvert^2 - \lvert w - 1 \rvert^2 . $$
In $\Omega$ the right side is negative, so $q \ne 0$ there, and $q(p) = 0$. So $1/q$ is holomorphic on all of $\Omega$ and stops at $p$. For instance $q(0, \frac12) = -\frac12$, and on the right side we have $-\frac34 - 0 - \frac14 = -1$.
:::

Here the local function was global from the start, because $\rho$ is a polynomial of degree 2. In general $g$ exists on $\Omega \cap U$ only.

What we need is a way from a local function to a global one. Take a smooth function $\chi$ that is 1 near $p$ and 0 outside a compact part of $U$. Then $\chi g$ is a function on all of $\Omega$, but it is not holomorphic. Its error is $\bar\partial(\chi g) = g \, \bar\partial \chi$. If we can solve
$$ \bar\partial u = g \, \bar\partial \chi $$ {#eq:lvpb-correct}
on $\Omega$ with a function $u$ that is bounded near $p$, then $\chi g - u$ is holomorphic on $\Omega$ and goes to $\infty$ at $p$.

There are two obstacles. We need a bound for $u$ near a boundary point, and the estimates of Chapter 5 are integrals over $\Omega$. And at a weak point there may be no $g$ of this kind, as the domain @eq:plsh-kohn-nirenberg shows. So we do not work at the boundary. By @thm:dhol-cartan-thullen it is sufficient to show that $\Omega$ is holomorphically convex, and this is a statement about points and compact sets inside $\Omega$.

## One method, several problems

The method has three steps. We build a smooth function from the local data with a cut-off function or a partition of unity. We compute its error, a smooth $(0, 1)$-form $f$ with $\bar\partial f = 0$. Then we solve $\bar\partial u = f$ on $\Omega$ and subtract $u$.

The weight decides where $u$ is small or 0. The table shows the uses in this chapter. Only the last one meets an obstacle that no weight can remove.

| Section | Local data | Global function | Weight |
|---|---|---|---|
| @sec:lvpb-separate | the value 1 near a point | large at the point, small on a compact set | large outside the compact set, with a pole at the point |
| @sec:lvpb-runge | a function near a compact set | close to it on the compact set | large outside the compact set |
| @sec:lvpb-cousin | values on a hyperplane, poles, values at points | with these values or poles | free, or with poles at the points |
| @sec:lvpb-cousin-two | zeros | with these zeros | free, but the topology of $\Omega$ can forbid it |

The first two steps work on each open set. The third step needs a hypothesis: on the shell of @ex:dbar-shell it fails.

::: check chk:lvpb-opening
1. In one variable each open set is a domain of holomorphy. Which function stops at a given boundary point $p$ of $\Omega \subset \mathbb{C}$? Is it global?
2. Let $\chi$ be the cut-off function of @eq:lvpb-correct. Where is the form $g \, \bar\partial\chi$ equal to 0? Does it have compact support in $\Omega$?
:::
