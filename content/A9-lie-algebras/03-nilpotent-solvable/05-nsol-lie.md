---
title: Lie's theorem
---

The algebra $\mathfrak{b}_n$ acting on $k^n$ has the common eigenvector $e_1$: each $x \in \mathfrak{b}_n$ has $x e_1 = x_{11} e_1$. The number $x_{11}$ depends linearly on $x$. Lie's theorem says that over $\mathbb{C}$ this is the picture for every solvable Lie algebra of matrices. A common eigenvector of a Lie algebra $L \subseteq \mathfrak{gl}(V)$ is a vector $v \ne 0$ with $xv \in kv$ for every $x \in L$. Then $xv = \lambda(x) v$ for a function $\lambda \colon L \to k$, and $\lambda$ is linear, since $(sx + ty)v = (s\lambda(x) + t\lambda(y))v$.

The proof has the shape of the proof of @thm:nsol-engel-common, with an eigenvalue in place of $0$. Its main step is the next lemma, and characteristic $0$ enters in its last line.

::: lemma lem:nsol-invariance (The invariance lemma)
Let $k$ be a field of characteristic $0$, let $L$ be a subalgebra of $\mathfrak{gl}(V)$, let $I$ be an ideal of $L$, and let $\lambda \colon I \to k$ be linear. Then the space

$$
W = \{w \in V : aw = \lambda(a) w \text{ for all } a \in I\}
$$

is invariant under every $x \in L$.
:::

::: proof
Let $x \in L$ and $w \in W$, and let $a \in I$. Since $[a, x] \in I$,

$$
a(xw) = x(aw) + [a, x]w = \lambda(a)\, xw + \lambda([a, x])\, w.
$$

So $xw \in W$ as soon as $\lambda([a, x]) = 0$ for all $a \in I$. If $W = 0$ there is nothing to prove, so fix $w \ne 0$ in $W$. Let $U_j$ be the span of $w, xw, \dots, x^{j-1}w$, with $U_0 = 0$. Let $m$ be the least $j$ with $x^j w \in U_j$. Then $U = U_m$ has the basis $w, xw, \dots, x^{m-1}w$, and $xU \subseteq U$.

We show that for every $a \in I$ and $1 \le j \le m$,

$$
a x^{j-1} w \in \lambda(a) x^{j-1} w + U_{j-1}.
$$

For $j = 1$ this says $aw = \lambda(a) w$. Let it hold for $j$ and for all $a \in I$. Then $a x^j w = x(a x^{j-1}w) + [a, x] x^{j-1} w$. The first term lies in $x(\lambda(a) x^{j-1}w + U_{j-1}) \subseteq \lambda(a) x^j w + U_j$. The second term lies in $U_j$, by the claim for the element $[a, x]$ of $I$. This proves the claim for $j + 1$.

So each $a \in I$ maps $U$ into $U$, and its matrix in the basis $w, \dots, x^{m-1}w$ is upper triangular with every diagonal entry $\lambda(a)$. So $\operatorname{tr}(a|_U) = m\lambda(a)$. Now apply this to $[a, x] \in I$. Both $a$ and $x$ map $U$ into $U$, so $[a, x]|_U = a|_U x|_U - x|_U a|_U$ has trace $0$. So $m\lambda([a, x]) = 0$. Since $k$ has characteristic $0$ and $m \ge 1$, $m \ne 0$ in $k$, and $\lambda([a, x]) = 0$.
:::

The theorem needs the eigenvalues to exist, so we work over $\mathbb{C}$. The next result is **Lie's theorem**.

::: theorem thm:nsol-lie (Lie's theorem)
Let $V \ne 0$ be a vector space of finite dimension over $\mathbb{C}$, and let $L$ be a solvable subalgebra of $\mathfrak{gl}(V)$. Then $L$ has a common eigenvector: there are $v \ne 0$ in $V$ and a linear map $\lambda \colon L \to \mathbb{C}$ with $xv = \lambda(x) v$ for every $x \in L$.
:::

::: proof
Induction on $\dim L$. If $L = 0$, every $v \ne 0$ works with $\lambda = 0$. Let $\dim L \ge 1$ and let the theorem hold for smaller dimensions. Since $L$ is solvable, $[L, L] \ne L$; otherwise $L^{(i)} = L \ne 0$ for all $i$. Choose a subspace $K$ of codimension $1$ in $L$ that contains $[L, L]$. Then $K$ is an ideal, since $[L, K] \subseteq [L, L] \subseteq K$. It is solvable by @prop:nsol-solvable-closed. By induction $K$ has a common eigenvector $w$, with $aw = \lambda(a) w$ for $a \in K$. By @lem:nsol-invariance, the space $W$ of the vectors on which each $a \in K$ acts as $\lambda(a)$ is invariant under $L$, and $w \in W$. Choose $z \in L$ outside $K$, so that $L = K + \mathbb{C}z$. Since $W \ne 0$ and $\mathbb{C}$ is algebraically closed, $z|_W$ has an eigenvector $v \in W$, with $zv = cv$. Then $(a + sz)v = (\lambda(a) + sc)v$ for $a \in K$ and $s \in \mathbb{C}$.
:::

The proof used two facts about $\mathbb{C}$: its characteristic is $0$, in the lemma, and it is algebraically closed, for the eigenvector of $z$. So it works over every algebraically closed field of characteristic $0$. @fig:nsol-lie-eigenvector shows the last step.

::: figure fig:nsol-lie-eigenvector {fig=a9-nsol-lie-eigenvector width=0.85}
The last step of the proof of @thm:nsol-lie. Inside $V$, the space $W$ on which each $a$ in the ideal $K$ acts as the number $\lambda(a)$. The invariance lemma says that $z$ maps $W$ into itself. An eigenvector $v$ of $z$ inside $W$ is then a common eigenvector of $L = K + \mathbb{C}z$.
:::

::: example ex:nsol-lie-r2 (The proof run on the algebra with $[x, y] = y$)
Let $L$ have basis $x, y$ with $[x, y] = y$, and let it act on itself by $\operatorname{ad}$. In the basis $x, y$,

$$
\operatorname{ad} x = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}, \qquad \operatorname{ad} y = \begin{pmatrix} 0 & 0 \\ -1 & 0 \end{pmatrix},
$$

since $[x, x] = 0$, $[x, y] = y$, $[y, x] = -y$ and $[y, y] = 0$. Here $[L, L] = \mathbb{C} y$ has codimension $1$, so $K = \mathbb{C} y$. The operator $\operatorname{ad} y$ is nilpotent, with the only eigenvalue $0$, and the common eigenvector $w = y$ of $K$ has $\lambda(y) = 0$. The space $W$ is the kernel of $\operatorname{ad} y$, the line $\mathbb{C} y$. It is invariant under $\operatorname{ad} x$, as the lemma says, since $[x, y] = y$. So $z = x$ has the eigenvector $v = y$ in $W$ with eigenvalue $1$. The common eigenvector is $y$, with $\lambda(x) = 1$ and $\lambda(y) = 0$.
:::

The proof is an algorithm when the eigenvalues are rational.

::: algorithm alg:nsol-common-eigenvector (A common eigenvector by the steps of Lie's proof)
Input: a basis of a solvable Lie algebra $L \subseteq \mathfrak{gl}_n(\mathbb{Q})$ and a basis of a subspace $W$ of $\mathbb{Q}^n$ that $L$ maps into itself, at the start $W = \mathbb{Q}^n$. Output: a common eigenvector of $L$ in $W$, or a report that $[L, L] = L$ or that an eigenvalue is not rational.

1. If $L = 0$, return the first basis vector of $W$.
2. Compute a basis of $[L, L]$. If it has $\dim L$ elements, report that $L$ is not solvable.
3. Extend it to a basis of $L$. Let $K$ be the span of all but the last vector $z$; it contains $[L, L]$.
4. Call the algorithm on $K$ and $W$, and get $w$ with $aw = \lambda(a)w$ for $a \in K$.
5. Solve the linear system $aw' = \lambda(a)w'$, for $a$ in the basis of $K$ and $w'$ in $W$. This gives a basis of the weight space $W'$. Check that $z$ maps $W'$ into $W'$.
6. Take $u \ne 0$ in $W'$. Find the first relation $m(z)u = 0$ among $u, zu, z^2u, \dots$. Find a rational root $c$ of $m$ by the rational root test. Return $q(z)u$, where $q = m/(t - c)$.
:::

In step 6, $q(z)u \ne 0$, since $q$ has smaller degree than $m$, and $(z - c)q(z)u = m(z)u = 0$. The check in step 5 never fails over $\mathbb{Q}$, by @lem:nsol-invariance.

```go file=examples/A9/series/series.go region=common-eigenvector
```

The tests run it on $\mathfrak{b}_n$ acting on $\mathbb{Q}^n$, where the answer is a multiple of $e_1$, on @ex:nsol-lie-r2, and on $\operatorname{ad} \mathfrak{b}_3$. On $\mathfrak{sl}_2$ it reports in step 2 that $[L, L] = L$.

Lie's theorem gives a basis in which $L$ is triangular, as @cor:nsol-strict-triangular did for nilpotent operators.

::: corollary cor:nsol-triangular (Solvable algebras are triangular)
Let $V$ have dimension $n \ge 1$ over $\mathbb{C}$.

1. If $L \subseteq \mathfrak{gl}(V)$ is solvable, then there is a flag $0 = V_0 \subset V_1 \subset \dots \subset V_n = V$ with $x V_i \subseteq V_i$ for every $x \in L$ and every $i$. In a basis adapted to the flag, every element of $L$ is upper triangular.
2. If $L$ is a solvable Lie algebra of dimension $n$ over $\mathbb{C}$, then there are ideals $0 = L_0 \subset L_1 \subset \dots \subset L_n = L$ with $\dim L_i = i$.
:::

::: proof
1. Induction on $n$. Lie's theorem gives a common eigenvector $v_1$, and $V_1 = \mathbb{C}v_1$ is invariant under $L$. The induced maps on $V/V_1$ form a solvable subalgebra of $\mathfrak{gl}(V/V_1)$, the image of $L$, by @prop:nsol-solvable-closed. By induction it has an invariant flag, and the preimages in $V$ give the flag of $V$.
2. The image $\operatorname{ad} L \subseteq \mathfrak{gl}(L)$ is solvable. Part 1 with $V = L$ gives a flag of subspaces $L_i$ with $[x, L_i] \subseteq L_i$ for every $x \in L$. These are ideals.
:::

For two commuting operators $S$ and $T$ on $V$, the span of $S$ and $T$ is an abelian Lie algebra, so it is solvable. For it, @thm:nsol-lie gives a common eigenvector, which is A2, @prop:inv-common-eigenvector over $\mathbb{C}$. Part 1 of @cor:nsol-triangular gives one basis that makes $S$ and $T$ upper triangular, which is A2, @prop:inv-simultaneous-triangular over $\mathbb{C}$. For abelian $L$ the proof of Lie's theorem is the proof of A2: $\lambda([a, x]) = 0$ holds because $[a, x] = 0$, and the lemma is the fact that $T$ maps each eigenspace of $S$ into itself.

::: corollary cor:nsol-derived-nilpotent (The derived algebra is nilpotent)
Let $L$ be a solvable Lie algebra of finite dimension over $\mathbb{C}$. Then $[L, L]$ is nilpotent.
:::

::: proof
By @cor:nsol-triangular, part 1, applied to the solvable algebra $\operatorname{ad} L \subseteq \mathfrak{gl}(L)$, there is a basis of $L$ in which every $\operatorname{ad} x$ is upper triangular. The bracket of two upper triangular matrices is strictly upper triangular, as in @sec:nsol-opening, and $\operatorname{ad}[x, y] = [\operatorname{ad} x, \operatorname{ad} y]$. So $\operatorname{ad}_L u$ is strictly upper triangular, so nilpotent, for every $u \in [L, L]$. The restriction of $\operatorname{ad}_L u$ to $[L, L]$ is then nilpotent too. By @thm:nsol-engel, $[L, L]$ is nilpotent.
:::

For example $[\mathfrak{b}_n, \mathfrak{b}_n] = \mathfrak{n}_n$ is nilpotent. The converse holds over every field: if $[L, L]$ is nilpotent, it is solvable by @prop:nsol-nilpotent-solvable, and $L/[L, L]$ is abelian, so $L$ is solvable by @prop:nsol-solvable-closed. The last corollary is about modules, the representations of Chapter 1.

::: corollary cor:nsol-irreducible-one (Irreducible modules of solvable algebras)
Let $L$ be a solvable Lie algebra over $\mathbb{C}$, and let $V$ be an irreducible $L$-module of finite dimension. Then $\dim V = 1$.
:::

::: proof
The image of $L$ in $\mathfrak{gl}(V)$ is solvable by @prop:nsol-solvable-closed. By @thm:nsol-lie it has a common eigenvector $v$. The line $\mathbb{C}v$ is a nonzero submodule, so it is $V$.
:::

The words "of finite dimension" cannot be dropped. Let the Heisenberg algebra, with basis $p, q, c$, $[p, q] = c$ and $c$ central, act on $\mathbb{C}[t]$. Let $p$ act by $d/dt$, $q$ by multiplication by $t$, and $c$ by the identity. Since $\frac{d}{dt}(tf) - t\frac{d}{dt}f = f$, this is a module. Every nonzero submodule $U$ contains some $f \ne 0$. Applying $d/dt$ to $f$ as often as $\deg f$ gives a nonzero constant in $U$, and then multiplying by $t$ gives all of $\mathbb{C}[t]$. So $\mathbb{C}[t]$ is irreducible, of infinite dimension.

::: check chk:nsol-lie
1. Find all common eigenvectors of $\mathfrak{b}_2$ acting on $\mathbb{C}^2$.
2. In the proof of @lem:nsol-invariance, why is the trace of $[a, x]|_U$ equal to $0$?
3. Is $[L, L]$ nilpotent for $L = \mathfrak{gl}_2(\mathbb{C})$? Why does @cor:nsol-derived-nilpotent not apply?
:::
