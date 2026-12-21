---
title: Cartan's criterion for solvability
---

From here on $k$ is a subfield of $\mathbb{C}$. We ask when a Lie algebra $L$ of operators is solvable. Lie's theorem says that such an $L$ is triangular over $\mathbb{C}$. In a triangular basis, an element of $[L, L]$ is strictly triangular, so its product with any element of $L$ has trace $0$. Cartan's criterion says that these zero traces are enough.

## The trace lemma

A nilpotent operator $x$ has $\operatorname{tr}(xy) = 0$ for every $y$ that commutes with it, since $xy$ is nilpotent. For the converse we need enough operators $y$ to test with. The lemma names a set of them.

::: lemma lem:kill-trace-lemma (The trace lemma)
Let $V$ be a vector space of finite dimension over $\mathbb{C}$, and let $A \subseteq B$ be subspaces of $\mathfrak{gl}(V)$. Put
$$ M = \{x \in \mathfrak{gl}(V) : [x, B] \subseteq A\} . $$
If $x \in M$ and $\operatorname{tr}(xy) = 0$ for all $y \in M$, then $x$ is nilpotent.
:::

::: proof
We may take $V \neq 0$. By @thm:minp-jordan-chevalley, $x = s + n$ with $s$ diagonalizable, $n$ nilpotent and $sn = ns$. Choose a basis of $V$ in which $s = \operatorname{diag}(a_1, \dots, a_m)$. We show that every $a_i$ is $0$. Let $E \subseteq \mathbb{C}$ be the span of $a_1, \dots, a_m$ over $\mathbb{Q}$. It is enough to show that every $\mathbb{Q}$-linear map $f \colon E \to \mathbb{Q}$ is $0$, since a vector space $E \neq 0$ of finite dimension has a nonzero one.

*The test operator.* Given $f$, put $y = \operatorname{diag}(f(a_1), \dots, f(a_m))$ in the same basis. For the matrix units,
$$ [s, E_{ij}] = (a_i - a_j)E_{ij}, \qquad [y, E_{ij}] = (f(a_i) - f(a_j))E_{ij} . $$ {#eq:kill-test}
Since $f$ is linear, $f(a_i) - f(a_j) = f(a_i - a_j)$ depends only on the number $a_i - a_j$. By interpolation there is a polynomial $r \in \mathbb{C}[t]$ with $r(a_i - a_j) = f(a_i - a_j)$ for all $i$ and $j$. The case $i = j$ gives $r(0) = 0$. By @eq:kill-test, $\operatorname{ad} y = r(\operatorname{ad} s)$.

*The operator $y$ lies in $M$.* We have $\operatorname{ad} x = \operatorname{ad} s + \operatorname{ad} n$. The map $\operatorname{ad} s$ is diagonalizable by @eq:kill-test, and $\operatorname{ad} n$ is nilpotent by @lem:nsol-ad-of-nilpotent. They commute, since $[\operatorname{ad} s, \operatorname{ad} n] = \operatorname{ad}[s, n] = 0$. So this is the Jordan-Chevalley decomposition of $\operatorname{ad} x$, and $\operatorname{ad} s = p(\operatorname{ad} x)$ for a polynomial $p$. Apply both sides to $x$. Since $[s, x] = 0$ and $[x, x] = 0$, we get $0 = p(0)x$. If $x = 0$, there is nothing to prove, and otherwise $p(0) = 0$. So $\operatorname{ad} y = r(p(\operatorname{ad} x))$ is a polynomial in $\operatorname{ad} x$ without constant term. Since $x \in M$, $\operatorname{ad} x$ sends $B$ into $A \subseteq B$, and so does each power $(\operatorname{ad} x)^j$ with $j \ge 1$. Thus $[y, B] \subseteq A$, and $y \in M$.

*The trace.* By interpolation $y$ is a polynomial in $s$, so $y$ commutes with $n$, and $ny$ is nilpotent with trace $0$. The hypothesis gives
$$ 0 = \operatorname{tr}(xy) = \operatorname{tr}(sy) = \sum_{i=1}^{m} a_i f(a_i) . $$
The numbers $f(a_i)$ are rational. So we can apply the $\mathbb{Q}$-linear map $f$ to this sum and get $\sum_i f(a_i)^2 = 0$. Hence $f(a_i) = 0$ for all $i$, and $f = 0$ on $E$.
:::

The map $f$ replaces complex conjugation, which would give $\sum_i |a_i|^2 = 0$ in the same way. For the conjugate matrix $y = \bar{s}$ the proof also works, since $\overline{a_i} - \overline{a_j}$ depends only on $a_i - a_j$. We use $f$ because it works in every algebraically closed field of characteristic $0$.

::: example ex:kill-trace-lemma (A test operator)
Let $x = \operatorname{diag}(\sqrt2, 1, -1 - \sqrt2)$. The space $E$ has the basis $1, \sqrt2$ over $\mathbb{Q}$. Take $f$ with $f(1) = 0$ and $f(\sqrt2) = 1$. Then $y = \operatorname{diag}(1, 0, -1)$, and $\operatorname{tr}(xy) = 1 + 2\sqrt2 \neq 0$. Applying $f$ to this trace gives $2 = 1^2 + 0^2 + (-1)^2$, the sum of squares of the proof.
:::

## The criterion

::: theorem thm:kill-cartan-solvable (Cartan's criterion for solvability)
Let $V$ be a vector space of finite dimension over $k \subseteq \mathbb{C}$, and let $L$ be a Lie subalgebra of $\mathfrak{gl}(V)$. If $\operatorname{tr}(xy) = 0$ for all $x \in [L, L]$ and $y \in L$, then $L$ is solvable.
:::

This theorem is **Cartan's criterion for solvability**.

::: proof
We show that every $x \in [L, L]$ is nilpotent. Then $[L, L]$ is a nilpotent Lie algebra by @cor:nsol-strict-triangular, so it is solvable by @prop:nsol-nilpotent-solvable. Since $L/[L, L]$ is abelian, $L$ is solvable by @prop:nsol-solvable-closed.

First let $k = \mathbb{C}$. Use @lem:kill-trace-lemma with $A = [L, L]$ and $B = L$. Then $M = \{z : [z, L] \subseteq [L, L]\}$ contains $L$, and so it contains $x$. We have to show $\operatorname{tr}(xz) = 0$ for every $z \in M$. This does not follow at once, since $M$ can be larger than $L$. But $x$ is a sum of brackets $[u, v]$ with $u, v \in L$, and the trace form on $\mathfrak{gl}(V)$ is invariant:
$$ \operatorname{tr}([u, v]z) = \operatorname{tr}(u[v, z]) = \operatorname{tr}([v, z]u) . $$
Here $[v, z] = -[z, v] \in [L, L]$ and $u \in L$, so the hypothesis says that this is $0$. By the lemma $x$ is nilpotent.

Now let $k$ be any subfield of $\mathbb{C}$. A basis of $V$ makes $L$ a Lie algebra of matrices over $k$. Let $L' \subseteq \mathfrak{gl}_m(\mathbb{C})$ be the set of all complex linear combinations of elements of $L$. It is a Lie algebra, and $[L', L']$ is the complex span of $[L, L]$, since the bracket is bilinear. For the same reason $\operatorname{tr}(xy) = 0$ for $x \in [L', L']$ and $y \in L'$. By the first case each $x \in [L, L] \subseteq [L', L']$ is nilpotent.
:::

@fig:kill-proof-chain shows the steps, and the results of A2 and of Chapter 3 that enter.

::: figure fig:kill-proof-chain {fig=a9-kill-proof-chain width=0.95}
The proof of @thm:kill-cartan-solvable from top to bottom, in five boxes joined by arrows, with the result that each step uses on the right. The box with the dashed border is the converse, which uses Lie's theorem.
:::

::: corollary cor:kill-solvable-killing (Solvability from the Killing form)
Let $L$ be a Lie algebra over $k \subseteq \mathbb{C}$. If $\kappa(x, y) = 0$ for all $x \in [L, L]$ and $y \in L$, then $L$ is solvable. In particular $L$ is solvable when $\kappa = 0$.
:::

::: proof
The algebra $\operatorname{ad} L \subseteq \mathfrak{gl}(L)$ has the derived algebra $\operatorname{ad} [L, L]$, and $\operatorname{tr}(\operatorname{ad} x \operatorname{ad} y) = \kappa(x, y)$. So $\operatorname{ad} L$ is solvable by @thm:kill-cartan-solvable. The kernel of $\operatorname{ad}$ is $Z(L)$, which is abelian, and $L/Z(L) \cong \operatorname{ad} L$. So $L$ is solvable by @prop:nsol-solvable-closed.
:::

The converse is where Lie's theorem enters. It holds for every module.

::: proposition prop:kill-solvable-converse (Trace forms of a solvable algebra)
Let $L$ be a solvable Lie algebra over $k \subseteq \mathbb{C}$, and let $V$ be an $L$-module. Then $\beta_V(x, y) = 0$ for all $x \in [L, L]$ and $y \in L$. In particular $L$ is solvable if and only if $\kappa([L, L], L) = 0$.
:::

::: proof
We may take $V \neq 0$. The image of $L$ in $\mathfrak{gl}(V)$ is solvable by @prop:nsol-solvable-closed. In a basis of $V$ it is a Lie algebra of matrices over $k$. Let $L' \subseteq \mathfrak{gl}_m(\mathbb{C})$ be its complex span. The derived series of $L'$ consists of the complex spans of the terms of the derived series of the image, so $L'$ is solvable. By @cor:nsol-triangular there is an invertible complex matrix $P$ such that every matrix of $P^{-1}L'P$ is upper triangular. The commutator of two upper triangular matrices is strictly upper triangular. So for $x \in [L, L]$ and $y \in L$, the matrix $P^{-1}x_Vy_VP$ is the product of a strictly upper triangular and an upper triangular matrix. Its diagonal is $0$, and $\beta_V(x, y) = 0$. The last claim is this for $V = L$, with @cor:kill-solvable-killing.
:::

::: example ex:kill-solvability (Three uses)
1. On $\mathfrak{b}_2$ we have $[\mathfrak{b}_2, \mathfrak{b}_2] = kE_{12}$, and $E_{12} \in \operatorname{rad} \kappa$ by @ex:kill-b2. So $\kappa$ vanishes on $[L, L] \times L$, as it must, but not on $L \times L$.
2. On $\mathfrak{sl}_2$ we have $[L, L] = L$ and $\kappa \neq 0$. So $\mathfrak{sl}_2$ is not solvable.
3. Solvable is not the same as $\kappa = 0$, as item 1 shows. Every nilpotent algebra has $\kappa = 0$, by @exr:kill-heisenberg, which also gives an algebra with $\kappa = 0$ that is not nilpotent.
:::

::: pitfall
In the trace lemma, characteristic $0$ is needed. Let $K$ be an algebraically closed field of characteristic $p > 0$, $V = K^p$, $A = 0$ and $B = \mathfrak{gl}(V)$. Then $M$ is the line of the scalar matrices. The identity lies in $M$, and $\operatorname{tr}(I \cdot cI) = pc = 0$ for all $c$. But $I$ is not nilpotent.
:::

::: check chk:kill-solvability
1. In the proof of the trace lemma, let $x = \operatorname{diag}(2, -2)$. Which $f$ are possible, and what is $y$ for $f(2) = 1$?
2. The diagonal matrices in $\mathfrak{gl}_2$ form an abelian Lie algebra $L$. Is $\operatorname{tr}(xy) = 0$ on $L \times L$? Does this contradict @prop:kill-solvable-converse?
3. Show that $\mathfrak{sl}_n$ is not solvable for $n \ge 2$, by one value of $\kappa$.
:::
