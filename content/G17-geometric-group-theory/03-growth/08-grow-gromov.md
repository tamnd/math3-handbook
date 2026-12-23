---
title: Gromov's theorem
---

Now we join the parts. The theorem has a direction that we know, and one that takes the four sections before this one.

::: theorem thm:grow-gromov (Gromov's theorem)
A finitely generated group has polynomial growth exactly if it is virtually nilpotent.
:::

This is **Gromov's polynomial growth theorem** [@gromov1981b]. The proof below follows Kleiner [@kleiner2010]. The elementary argument for the matrices in Section 3.7 follows Shalom and Tao [@shalomtao2010]. The proof has three steps, and @fig:grow-steps shows them.

1. The group acts by orthogonal maps on a space $V$ of finite dimension that is not $0$. Its elements are the harmonic Lipschitz functions, up to constants.
2. A subgroup of finite index maps onto $\mathbb{Z}$.
3. The kernel of this map has a smaller degree of growth. So it is virtually nilpotent by induction, and the theorem of Milnor and Wolf ends the proof.

::: figure fig:grow-steps {fig=g17-grow-steps width=1.0}
The proof of @thm:grow-gromov. The upper row has the results that enter, and the lower row has what we know about $G$ after each step. The arrow back is the induction on the degree $d$.
:::

We need two lemmas. The first one says that the kernel loses one degree.

::: lemma lem:grow-kernel (The growth of a kernel)
Let $b_G(n) \leq Cn^d$ for all $n \geq 1$, and let $\pi \colon G \to \mathbb{Z}$ be onto. Then the kernel $K$ is finitely generated, $d \geq 1$, and there is $C'$ with $b_K(n) \leq C' n^{d-1}$ for all $n \geq 1$.
:::

::: proof
By @lem:grow-milnor $K$ has a finite symmetric generating set $T$. Choose $t$ with $\pi(t) = 1$, and take $S = T \cup \{ t, t^{-1} \}$ for $G$. This changes only $C$. The elements $kt^i$ with $k \in B_K(n)$ and $0 \leq i \leq n$ are different, and their length is at most $2n$. So $(n + 1) \, b_K(n) \leq b_G(2n) \leq 2^d C n^d$. Since $b_K(n) \geq 1$, this needs $d \geq 1$, and it gives the bound with $C' = 2^d C$.
:::

::: lemma lem:grow-invariant-product (An invariant scalar product)
Let a group $G$ act by linear maps on a real vector space $V$ of finite dimension, and let $\|\cdot\|$ be a norm on $V$ with $\|gv\| = \|v\|$ for all $g \in G$. Then $V$ has a scalar product that $G$ keeps.
:::

::: proof
Let $\mathcal{Q}$ be the set of the positive semidefinite symmetric bilinear forms $q$ on $V$ with $q(v, v) \leq \|v\|^2$ for all $v$. It is compact and convex, and it contains a positive definite form, since all norms on $V$ are equivalent. $G$ acts on $\mathcal{Q}$ by $(gq)(v, w) = q(g^{-1}v, g^{-1}w)$. Fix a basis of $V$, and let $\det q$ be the determinant of the matrix of $q$. The map $g$ keeps the unit ball of the norm, so it keeps its volume, and $\det g = \pm 1$. Hence $\det(gq) = \det q$.

Let $q$ be a form in $\mathcal{Q}$ with the greatest determinant. Then $\det q > 0$, so $q$ is positive definite. There is only one such form. For let $q' \neq q$ be another one. In a basis that is orthonormal for $q$ and orthogonal for $q'$ let $q'$ have the diagonal entries $\lambda_i$. The product of the $\lambda_i$ is $1$, and they are not all $1$. So
$$ \det \frac{q + q'}{2} = \det q \cdot \prod_i \frac{1 + \lambda_i}{2} > \det q \cdot \prod_i \sqrt{\lambda_i} = \det q , $$
although $\frac12(q + q') \in \mathcal{Q}$. This is a contradiction. The form $gq$ has the same determinant as $q$, so $gq = q$ for all $g \in G$.
:::

In words: among all ellipsoids that contain the unit ball of the norm there is one of least volume, and it is unique.

::: proof {of=thm:grow-gromov}
A finitely generated virtually nilpotent group has polynomial growth, by @thm:grow-nilpotent and @prop:grow-invariant. For the other direction let $b_G(n) \leq Cn^d$ for all $n \geq 1$. We may enlarge $d$, so let $d \geq 0$ be an integer. We use induction on $d$ and claim: each finitely generated group whose growth function is at most a constant times $n^d$ is virtually nilpotent.

For $d = 0$ the function $b_G$ is bounded, so $G$ is finite, and the trivial subgroup has finite index. Let $d \geq 1$, and let the claim hold for $d - 1$. We may assume that $G$ is infinite.

*Step 1: the action.* Let $\mathcal{H}$ be the space of the harmonic Lipschitz functions on $G$. By @thm:grow-kleiner it has finite dimension. A group of polynomial growth has subexponential growth, so by @thm:grow-harmonic-exists there is $F \in \mathcal{H}$ that is not constant. Let $V$ be the quotient of $\mathcal{H}$ by the constant functions. Then $V \neq 0$. If $\operatorname{Lip}(f) = 0$, then $f$ is constant, so $\operatorname{Lip}$ is a norm on $V$. The action $(g \cdot f)(x) = f(g^{-1}x)$ of $G$ is linear and keeps it. By @lem:grow-invariant-product $G$ keeps a scalar product on $V$. In an orthonormal basis we get a homomorphism $\Phi$ from $G$ to the orthogonal matrices with $\dim V$ rows, which are unitary.

*Step 2: a map onto $\mathbb{Z}$.* We look for a subgroup $G'$ of finite index in $G$ with a homomorphism onto $\mathbb{Z}$.

First let $\Phi(G)$ be infinite. It is a quotient of $G$, so it has polynomial growth. By @thm:grow-unitary it has an abelian subgroup $Q$ of finite index. $Q$ is finitely generated and infinite, so it maps onto $\mathbb{Z}$ by @thm:fab-structure. Let $G' = \Phi^{-1}(Q)$.

Now let $\Phi(G)$ be finite. Then the kernel $G'$ of $\Phi$ has finite index. For $g \in G'$ the functions $F$ and $g^{-1} \cdot F$ differ by a constant. So there is a number $c(g)$ with
$$ F(gx) - F(x) = c(g) \qquad \text{for all } x \in G . $$ {#eq:grow-cocycle}
From $F(ghx) - F(x) = (F(ghx) - F(hx)) + (F(hx) - F(x))$ we see that $c \colon G' \to \mathbb{R}$ is a homomorphism. Suppose that $c = 0$. Then $F$ is constant on each coset $G'x$. There are finitely many of them, so $F$ has finitely many values, and by @lem:grow-maximum $F$ is constant. But it is not. So $c(G')$ is a finitely generated subgroup of $\mathbb{R}$ that is not $0$. It has no elements of finite order except $0$, so it is isomorphic to $\mathbb{Z}^r$ with $r \geq 1$ (@cor:fab-torsion-free), and it maps onto $\mathbb{Z}$.

*Step 3: the kernel.* By @prop:grow-invariant $G'$ has polynomial growth with the same $d$ and another constant. Let $K$ be the kernel of $G' \to \mathbb{Z}$, and let $t \in G'$ have the image $1$. By @lem:grow-kernel $K$ is finitely generated and $b_K(n) \leq C'n^{d-1}$. By the claim for $d - 1$ the group $K$ has a nilpotent subgroup of some finite index $m$. As in Step 2 of the proof of @thm:grow-milnor-wolf let $N$ be the intersection of all subgroups of index $m$ in $K$. It is nilpotent, $tNt^{-1} = N$, and $N\langle t \rangle$ has finite index in $G'$, so also in $G$.

The group $N \langle t \rangle$ is finitely generated, and it is solvable, since $N$ is solvable and the quotient by $N$ is cyclic (@thm:solv-closure). It has polynomial growth, so by @thm:grow-milnor-wolf it is virtually nilpotent. A nilpotent subgroup of finite index in it has finite index in $G$. This proves the claim for $d$.
:::

Each hypothesis has its place. That $G$ is infinite gives the function $F$. Subexponential growth is enough for $F$ and for Milnor's lemma. The power $n^d$ is needed for the finite dimension, for the unitary group and for the induction.

The proof is not constructive: it does not find the nilpotent subgroup or a bound for its index. But it gives more than it says. By @eq:grow-bass the degree of a virtually nilpotent group is an integer. So a group with $b(n) \leq Cn^{2.5}$ has $b(n) \leq C'n^2$.

## Rigidity

::: corollary cor:grow-rigidity (Groups like nilpotent groups)
Let $G$ and $H$ be finitely generated groups that are quasi-isometric. If $H$ is virtually nilpotent, then $G$ is virtually nilpotent.
:::

::: proof
$H$ has polynomial growth. By @prop:grow-invariant $b_G \lesssim b_H$, so $G$ has polynomial growth. Use @thm:grow-gromov.
:::

So an algebraic property is visible from far away. The corollary does not say that $G$ and $H$ are commensurable.

::: example ex:grow-rigid-plane (Groups that look like $\mathbb{Z}^k$ for small $k$)
Let $G$ be quasi-isometric to $\mathbb{Z}^k$ with $k \leq 3$. Then $G$ has a nilpotent subgroup $N$ of finite index with $\sum i r_i = k$ by @eq:grow-bass. By @eq:grow-commutators the commutators of generators of $N/\gamma_2$ generate $\gamma_2/\gamma_3$. If $r_1 \leq 1$, then at most one generator has infinite order, and $\gamma_2/\gamma_3$ is finite. So $r_2 \geq 1$ needs $r_1 \geq 2$ and $k \geq 4$. Hence $r_2 = 0$, and again by @eq:grow-commutators all later quotients are finite. So $\gamma_2$ is finite and $r_1 = k$.

The group $N$ acts on the finite group $\gamma_2$ by conjugation, and the kernel $M$ of this action has finite index. The commutators of $M$ are in $\gamma_2$ and commute with $M$, so $[u^m, v] = [u, v]^m = 1$ for $m = |\gamma_2|$ and $u, v \in M$. Then the centre of $M$ contains all $u^m$. It also contains the commutators of $M$. So the quotient of $M$ by its centre is abelian and finitely generated, and $u^m = 1$ in it for each $u$. Hence it is finite, and $G$ is virtually $\mathbb{Z}^k$.
:::

::: check chk:grow-gromov
1. Which $V$, which $\Phi$ and which $c$ does the proof give for $G = \mathbb{Z}^2$?
2. Which step fails for the free group $F_2$ first?
3. Let $b_G(n) \leq Cn^d$ with $d < 1$. What does @lem:grow-kernel say about $G$?
:::
