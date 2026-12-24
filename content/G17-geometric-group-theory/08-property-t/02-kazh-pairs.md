---
title: Kazhdan pairs
---

A *unitary representation* of a group $G$ on a complex Hilbert space $\mathcal{H}$ is a homomorphism $\pi$ from $G$ to the group of the unitary operators of $\mathcal{H}$. So $\|\pi(g)v\| = \|v\|$, and the adjoint of $\pi(g)$ is $\pi(g^{-1})$. The space can have any dimension, and it need not be separable. A vector $v$ is *fixed* if $\pi(g)v = v$ for all $g \in G$. The fixed vectors form a closed subspace $\mathcal{H}^G$. Our groups are discrete: no continuity is asked.

::: definition def:kazh-almost-invariant (Almost invariant vectors)
Let $S \subseteq G$ be finite and $\varepsilon > 0$. A vector $v \neq 0$ is *$(S, \varepsilon)$-invariant* if $\| \pi(s)v - v \| < \varepsilon \|v\|$ for all $s \in S$. The representation $\pi$ has **almost invariant vectors** if it has an $(S, \varepsilon)$-invariant vector for each finite $S \subseteq G$ and each $\varepsilon > 0$.
:::

The vector may change with $S$ and $\varepsilon$, as the functions $f_n$ of @sec:kazh-opening do.

::: definition def:kazh-pair (Kazhdan pair)
Let $S \subseteq G$ be finite and $\varepsilon > 0$. The pair $(S, \varepsilon)$ is a **Kazhdan pair** of $G$ if each unitary representation of $G$ that has an $(S, \varepsilon)$-invariant vector has a fixed vector $\neq 0$.
:::

In other words: if $\pi$ has no fixed vector except $0$, then for each $v$ some $s \in S$ moves $v$ by at least $\varepsilon\|v\|$. If $(S, \varepsilon)$ is a Kazhdan pair, then so is each pair with a larger $S$ or a smaller $\varepsilon$.

::: definition def:kazh-property-t (Property (T))
A group has **Kazhdan's property (T)** if it has a Kazhdan pair.
:::

The letter T stands for the trivial representation, on which each $g$ acts as $1$. We do not ask that $S$ generates $G$. This will follow.

::: example ex:kazh-cyclic (A cyclic group of order $5$)
Let $1 \in \mathbb{Z}/5$ act on $\mathbb{C}$ as the multiplication by $\zeta = e^{2\pi i/5}$. It moves each unit vector by $|\zeta - 1| = 2 \sin\frac\pi5 = 1.1756$ (@fig:kazh-pair). An arbitrary representation $\pi$ of $\mathbb{Z}/5$ is an orthogonal sum of eigenspaces of the operator $\pi(1)$, for the eigenvalues $\zeta^j$. If no vector $\neq 0$ is fixed, then the eigenvalue $1$ does not occur, and $\|\pi(1)v - v\|^2 = \sum_j |\zeta^j - 1|^2 \|v_j\|^2$ for the parts $v_j$ of $v$. So $(\{ 1 \}, 2\sin\frac\pi5)$ is a Kazhdan pair, and no larger number is possible for this set.

For $\mathbb{Z}/m$ the same generator gives $2 \sin\frac{\pi}{m}$, and this goes to $0$ as $m$ grows. If we use all elements of the group, a larger number is possible.
:::

::: figure fig:kazh-pair {fig=g17-kazh-pair width=0.62}
The vector $v = 1$ and its images under $\mathbb{Z}/5$. The generator moves $v$ by $1.1756$, and all images $\neq v$ are outside the shaded disc with this radius. Two of them are farther from $v$ than $\sqrt2$ (dashed circle).
:::

::: proposition prop:kazh-finite (Finite groups)
Let $G$ be a finite group with $m \geq 2$ elements. Then $(G, \varepsilon)$ is a Kazhdan pair for $\varepsilon = \sqrt{2m/(m - 1)}$, and for no larger $\varepsilon$. In particular $(G, \sqrt2)$ is a Kazhdan pair of each finite group.
:::

::: proof
Let $\pi$ have no fixed vector except $0$, and let $\|v\| = 1$. The sum $\sum_g \pi(g)v$ is fixed, so it is $0$. Hence
$$ \sum_{g \in G} \| \pi(g)v - v \|^2 = 2m - 2 \operatorname{Re} \Big\langle \sum_{g \in G} \pi(g)v, v \Big\rangle = 2m . $$
The term for $g = 1$ is $0$. So one of the other $m - 1$ terms is at least $2m/(m - 1)$.

For the second statement let $G$ act on the functions $f \colon G \to \mathbb{C}$ with $\sum_x f(x) = 0$ by $(\pi(g)f)(x) = f(g^{-1}x)$. A fixed function is constant, so it is $0$. Let $v = \delta_1 - \frac1m$. Then $\|v\|^2 = 1 - \frac1m$, and $\|\pi(g)v - v\|^2 = \|\delta_g - \delta_1\|^2 = 2$ for each $g \neq 1$. The quotient is $2m/(m - 1)$ for all $g \neq 1$. The trivial group has the pair $(\{ 1 \}, \sqrt2)$, since each of its vectors is fixed.
:::

So for a finite group property (T) says nothing, but the numbers do.

## Near a fixed vector

A Kazhdan pair says that there is a fixed vector, but not where it is. The next lemma puts it near the vector that we started with. We will use it in four proofs.

::: lemma lem:kazh-near (The fixed vector is near)
Let $(S, \varepsilon)$ be a Kazhdan pair of $G$, let $\pi$ be a unitary representation on $\mathcal{H}$, and let $P$ be the orthogonal projection to $\mathcal{H}^G$. Suppose that $\delta \geq 0$ and $\|\pi(s)v - v\| \leq \delta\varepsilon\|v\|$ for all $s \in S$. Then
$$ \| v - Pv \| \leq \delta\|v\| , \qquad \text{and} \qquad \| \pi(g)v - v \| \leq 2\delta\|v\| \quad \text{for all } g \in G . $$
In particular, if $v \neq 0$ and $\delta < 1$, then $Pv \neq 0$.
:::

::: proof
The complement of $\mathcal{H}^G$ is invariant: if $w \perp \mathcal{H}^G$ and $u$ is fixed, then $\langle \pi(g)w, u \rangle = \langle w, \pi(g^{-1})u \rangle = \langle w, u \rangle = 0$. So $\pi$ restricts to a representation on this complement (@thm:hilb-decomposition), and there it has no fixed vector except $0$. Let $w = v - Pv$. Then $\pi(g)w - w = \pi(g)v - v$, since $Pv$ is fixed. By the property of the pair some $s \in S$ has
$$ \varepsilon\|w\| \leq \|\pi(s)w - w\| = \|\pi(s)v - v\| \leq \delta\varepsilon\|v\| . $$
This is the first inequality. For the second one, $\|\pi(g)v - v\| = \|\pi(g)w - w\| \leq 2\|w\|$.
:::

So if the elements of $S$ move $v$ by little, then *all* elements of the group move $v$ by little. In $\mathbb{Z}$ this is false: $1$ moves $f_n$ by $\sqrt{2/n}$, and $n$ moves it by $\sqrt2$.

::: proposition prop:kazh-one (One representation at a time)
A group $G$ has property (T) exactly if each unitary representation of $G$ with almost invariant vectors has a fixed vector $\neq 0$.
:::

::: proof
If $(S, \varepsilon)$ is a Kazhdan pair and $\pi$ has almost invariant vectors, then one of them is $(S, \varepsilon)$-invariant, and $\pi$ has a fixed vector $\neq 0$. Now suppose that $G$ has no Kazhdan pair. Then for each finite $S$ and each $n \geq 1$ there is a representation $\pi_{S,n}$ with an $(S, \frac1n)$-invariant vector and without a fixed vector $\neq 0$. The orthogonal sum of all of them has almost invariant vectors. Each part of a fixed vector of the sum is fixed, so it is $0$.
:::

::: check chk:kazh-pairs
1. For which $\varepsilon$ is $(\{ 1 \}, \varepsilon)$ a Kazhdan pair of the group $\mathbb{Z}/2$? Compare with @prop:kazh-finite.
2. Let $(S, \varepsilon)$ be a Kazhdan pair of $G$. Show that $\varepsilon \leq 2$ if $G \neq 1$.
3. A representation of a group with the Kazhdan pair $(S, 1)$ has a unit vector that each $s \in S$ moves by at most $\frac{1}{10}$. How long is the projection of this vector to the fixed vectors at least?
:::
