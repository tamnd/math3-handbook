---
title: The solution of the Levi problem
---

We now have all the parts, and the theorem follows in a few lines. The three conditions speak about different things. The first is about extension of functions, the second about compact sets and their hulls, and the third about real functions.

::: theorem thm:lvpb-levi (Solution of the Levi problem) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open. These statements are equivalent.

1. $\Omega$ is a domain of holomorphy.
2. $\Omega$ is holomorphically convex.
3. $\Omega$ is pseudoconvex.

Now let $\Omega \subsetneq \mathbb{C}^n$ be open, bounded or not, with a boundary of class $C^2$. Then these statements are also equivalent to the Levi condition: for each $p \in \partial\Omega$ and one (so each) defining function $\rho$ of the boundary near $p$ the inequality @eq:plsh-levi-condition holds.
:::

::: proof
**(1) and (2)** are equivalent by @thm:dhol-cartan-thullen.

**(1) implies (3)** by @thm:plsh-holomorphy.

**(3) implies (2).** Let $\Omega$ be pseudoconvex and $K \subset \Omega$ compact. By @cor:lvpb-hulls $\hat K_\Omega = \hat K_\Omega^{\mathrm{psh}}$, and this hull is compact by @cor:plsh-hull. So $\Omega$ is holomorphically convex by @def:dhol-hull.

**The Levi condition** is equivalent to (3) by @thm:plsh-levi.
:::

The three statements are true for $\mathbb{C}^n$ and for the empty set. The set $\Omega$ need not be connected. By part 1 of @prop:plsh-operations it has the three properties exactly if each of its components has them.

::: figure fig:lvpb-implications {fig=n15-lvpb-implications width=0.8}
The proof as a circle, with the sections that contain the steps. Only the thick arrow uses the $\bar\partial$-equation. The Levi condition needs a boundary of class $C^2$.
:::

@fig:lvpb-implications shows where each step is proved. The arrows at the top are from Chapter 3 and rest on power series. The arrow from left to right uses the maximum principle. The arrow that comes back is the hard one, and it is the only one for which we had to produce holomorphic functions from real data.

## What the theorem gives

Statement (3) is easy to test, and statement (1) contains much information. By statement (5) of @thm:dhol-cartan-thullen there is one function $f \in \mathcal{O}(\Omega)$ whose domain of existence is $\Omega$. So one function stops at the whole boundary. By statement (4) there is for each sequence that goes to the boundary a function that is not bounded on it. All this follows from inequalities for second derivatives.

::: example ex:lvpb-hartogs (A domain without a formula)
Let $v(z) = \lvert z \rvert + \lvert z - 1 \rvert$ and
$$ \Omega = \bigl\{ (z, w) \in \mathbb{C}^2 : \lvert w \rvert < e^{-\lvert z \rvert - \lvert z - 1 \rvert} \bigr\} . $$ {#eq:lvpb-hartogs}
The function $v$ is subharmonic on $\mathbb{C}$, so $\Omega$ is pseudoconvex by @prop:plsh-hartogs-domain. By the theorem it is a domain of holomorphy. The criteria of Chapter 3 do not give this at once. The set $\Omega$ is not a Reinhardt domain, since $v(1) = 1$ and $v(-1) = 3$. It is not convex: it contains points near $(0, e^{-1})$ and near $(3, e^{-5})$, but at $z = \frac32$ the midpoint has $\lvert w \rvert \approx 0.187$, and $e^{-2} \approx 0.135$.

Now replace $v$ by $-v$. This function is not subharmonic, because its mean over the unit circle is smaller than its value $-1$ at 0. So the domain $\lvert w \rvert < e^{v(z)}$ is not pseudoconvex. By the theorem there are $V$ and $W$ as in @def:dhol-domain to which all holomorphic functions extend.
:::

::: example ex:lvpb-weak (Weak boundary points)
The ellipsoid $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$ of @ex:plsh-ellipsoid is pseudoconvex, and its weak points are $(e^{i\theta}, 0)$. So a function in $\mathcal{O}(E)$ stops there. Here we can write one down. On $E$ we have $\lvert z \rvert < 1$, so $f(z, w) = 1/(1 - z e^{-i\theta})$ is holomorphic, and it is not bounded near $(e^{i\theta}, 0)$. The line $z = e^{i\theta}$ touches $\overline E$ in this one point.

For the domain $D$ of @eq:plsh-kohn-nirenberg this way is closed. No holomorphic function $h$ near the weak point 0 has a zero set that touches $\overline D$ in 0 only. Still $D$ is pseudoconvex, so by the theorem it is a domain of holomorphy, and some $f \in \mathcal{O}(D)$ stops at 0. This function does not have the form $1/h$ with such an $h$.
:::

So we were right to leave the boundary. The local method of Section 6.1 fails for $D$ at 0, and @lem:lvpb-separate does not even mention boundary points.

::: check chk:lvpb-theorem
1. For $n = 1$ the three statements are true for each open $\Omega \subseteq \mathbb{C}$. Which function shows statement (1) directly?
2. Is $\{ (z, w) : \lvert w \rvert < 1 + \lvert z \rvert^2 \}$ a domain of holomorphy? Use @prop:plsh-hartogs-domain.
3. Let $\Omega \subset \mathbb{C}^2$ satisfy the Levi condition, with a strict sign at one boundary point $p$. Which statement about a neighborhood of $p$ follows from Section 4.7, and which one about all of $\Omega$ from this section?
:::
