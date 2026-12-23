---
title: The lemmas of Whitehead
---

## A central element kills cohomology

An element of the center of $U(\mathfrak{g})$ acts on $H^q(\mathfrak{g}, M)$ through $k$ and through $M$, and the two actions agree. If one is $0$ and the other is invertible, then nothing is left.

::: lemma lem:lieh-central (The use of a central element) {lean="none: the proof is long and is left to a later pass"}
Let $c$ be in the center of $U(\mathfrak{g})$ with $\varepsilon(c) = 0$, and let $M$ be a $\mathfrak{g}$-module on which $c$ acts as a bijection. Then $H^q(\mathfrak{g}, M) = 0$ for all $q \geq 0$.
:::

::: proof
Let $P \to k$ be a resolution by free $U$-modules. Multiplication by $c$ is a $U$-linear map $P \to P$, because $c$ is central. It lifts the map $\varepsilon(c) = 0$ of $k$, so it is homotopic to $0$ (@thm:resl-comparison). So it induces $0$ on $H^q(\operatorname{Hom}_U(P, M))$. But for $f \in \operatorname{Hom}_U(P_q, M)$ we have $f(cp) = cf(p)$. So the induced map is also the one that comes from the bijection $m \mapsto cm$ of $M$, and it is a bijection. A bijection that is $0$ has the source $0$.
:::

## The algebra $\mathfrak{sl}_2$

From here to the end of this section $k$ has characteristic $0$, $\mathfrak{g} = \mathfrak{sl}_2$, and all modules have finite dimension. A *submodule* is a subspace that $\mathfrak{g}$ maps into itself. A module $V \neq 0$ is *simple* when $0$ and $V$ are its only submodules. The Casimir element $c$ of @eq:lieh-casimir is central, and $\varepsilon(c) = 0$.

::: theorem thm:lieh-casimir (The Casimir element on simple modules) {lean="none: the proof is long and is left to a later pass"}
Let $V$ be a simple $\mathfrak{sl}_2$-module of finite dimension. If $V$ is not trivial, then $c$ acts on $V$ as a bijection.
:::

::: proof
First let $k$ be algebraically closed. Let $v$ be an eigenvector of $h$ with $hv = \lambda v$. By @eq:lieh-sl2
$$ h(ev) = e(hv) + 2ev = (\lambda + 2)ev . $$ {#eq:lieh-raise}
So $v, ev, e^2v, \dots$ have the different eigenvalues $\lambda, \lambda + 2, \lambda + 4, \dots$ as long as they are not $0$. Since $\dim V$ is finite, some $e^iv$ is $0$. So there is $w \neq 0$ with $hw = \mu w$ and $ew = 0$. Put $w_j = f^jw$. In the same way $hw_j = (\mu - 2j)w_j$, and by induction
$$ ew_j = j(\mu - j + 1)w_{j-1} , $$ {#eq:lieh-lower}
since $ew_{j+1} = few_j + hw_j$ and $j(\mu - j + 1) + \mu - 2j = (j + 1)(\mu - j)$. Let $m \geq 0$ be the smallest number with $w_{m+1} = 0$. Then @eq:lieh-lower gives $0 = (m + 1)(\mu - m)w_m$, so $\mu = m$. By @eq:lieh-casimir
$$ cw = 2few + hw + \tfrac12h^2w = \tfrac12m(m + 2)w . $$ {#eq:lieh-casimir-value}
The set of all $v' \in V$ with $cv' = \tfrac12m(m + 2)v'$ is a submodule, since $c$ is central. It contains $w$, so it is $V$. If $m \geq 1$, then $c$ is a scalar different from $0$. If $m = 0$, then $w$ is invariant, so $V = kw$ is trivial.

Now let $k$ be any field of characteristic $0$. The kernel of $c$ on $V$ is a submodule, so it is $0$ or $V$. Suppose that $c = 0$ on $V$. Let $K$ be the algebraic closure of $k$. Then $c = 0$ on $K \otimes_k V$ and on each of its submodules. A simple submodule $W$ has a vector $w$ as above, with $m = 0$ by @eq:lieh-casimir-value. So the system $xv = 0$ for $x \in \{e, f, h\}$ of linear equations has a solution different from $0$ over $K$, hence over $k$. Thus $V^{\mathfrak{g}} \neq 0$, and $V$ is trivial.
:::

The value @eq:lieh-casimir-value on $V(m)$ is in @fig:lieh-casimir. The formulas in the proof show also that $V \cong V(m)$ if $k$ is algebraically closed.

::: figure fig:lieh-casimir {fig=a10-lieh-casimir width=0.85}
The scalar $\tfrac12m(m + 2)$ of the Casimir element on $V(m)$. It is $0$ only for the trivial module $V(0)$, so only this module has cohomology.
:::

The two zeros in the degrees $1$ and $2$ of the next theorem are **Whitehead's lemmas**.

::: theorem thm:lieh-whitehead (Whitehead's lemmas for $\mathfrak{sl}_2$) {lean="none: the statement uses Lie algebra cohomology as Ext over the enveloping algebra, which Mathlib does not have"}
Let $M$ be an $\mathfrak{sl}_2$-module of finite dimension over a field of characteristic $0$. Then $H^1(\mathfrak{sl}_2, M) = 0$ and $H^2(\mathfrak{sl}_2, M) = 0$. If $M$ is simple and not trivial, then $H^q(\mathfrak{sl}_2, M) = 0$ for all $q$.
:::

::: proof
The last claim follows from @lem:lieh-central and @thm:lieh-casimir. Next let $M = k$. By @eq:lieh-sl2 every element is a sum of brackets, so $H^1(\mathfrak{sl}_2, k) = 0$ by @prop:lieh-h1. The space $C^1$ has dimension $3$, and $d\colon k \to C^1$ is $0$. So $d\colon C^1 \to C^2$ is injective. As $\dim C^2 = 3$, it is a bijection, and $H^2(\mathfrak{sl}_2, k) = 0$.

Now use induction on $\dim M$. If $M$ is not simple and not $0$, take a submodule $N$ with $0 \neq N \neq M$. In the long exact sequence
$$ H^q(\mathfrak{sl}_2, N) \to H^q(\mathfrak{sl}_2, M) \to H^q(\mathfrak{sl}_2, M/N) $$
the outer terms are $0$ for $q = 1, 2$, so the middle one is $0$.
:::

::: remark rem:lieh-h3 (Degree 3)
In the proof $d\colon C^2 \to C^3$ is $0$ for $M = k$, so $H^3(\mathfrak{sl}_2, k) \cong k$.
:::

::: corollary cor:lieh-reducible (Complete reducibility) {lean="none: the proof is long and is left to a later pass"}
Let $k$ have characteristic $0$, and let $W$ be a submodule of an $\mathfrak{sl}_2$-module $V$ of finite dimension. Then $V = W \oplus W'$ for a submodule $W'$. So $V$ is a direct sum of simple modules.
:::

::: proof
Let $p\colon V \to V/W$ be the projection. The sequence of modules
$$ 0 \to \operatorname{Hom}_k(V/W, W) \to \operatorname{Hom}_k(V/W, V) \to \operatorname{Hom}_k(V/W, V/W) \to 0 $$
is exact. The invariants are the homomorphisms of modules, and $H^1(\mathfrak{sl}_2, \operatorname{Hom}_k(V/W, W)) = 0$. So $\operatorname{id}_{V/W}$ is the image of a homomorphism $s\colon V/W \to V$ with $ps = 1$. Take $W' = s(V/W)$. The second claim follows by induction on $\dim V$.
:::

::: example ex:lieh-char-p (Characteristic $p$)
Let $k$ have characteristic $p > 2$ and take $V(p - 2)$, of dimension $p - 1$. Here $\tfrac12m(m + 2) = \tfrac12(p - 2)p = 0$. The program of @alg:lieh-ce gives $H^1(\mathfrak{sl}_2, V(p - 2)) \neq 0$ for $p = 3, 5, 7$. So the lemmas and @cor:lieh-reducible need characteristic $0$. @exr:lieh-char-p finds a submodule with no complement.
:::

::: check chk:lieh-whitehead
1. Compute $c$ on $V(1)$ from the matrices.
2. Show that $H^q(\mathfrak{sl}_2, M) \cong H^q(\mathfrak{sl}_2, k) \otimes M^{\mathfrak{sl}_2}$ in characteristic $0$ if $\dim M$ is finite.
3. Where does the proof of @thm:lieh-casimir use characteristic $0$?
:::
