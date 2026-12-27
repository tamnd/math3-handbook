---
title: The fundamental class
---

An orientation is a family of local classes, one at each point. On a closed manifold this section glues them into one class $[M] \in H_n(M)$. The tool is a lemma on compact sets, proved by Mayer-Vietoris and induction.

## Consistent families

Let $A \subseteq M$, and let $s$ assign to each $x \in A$ an element $s(x) \in H_n(M \mid x; R)$. We call $s$ consistent on $A$ if each $x \in A$ has a ball $B$ and a class $s_B \in H_n(M \mid B; R)$ with $(s_B)_y = s(y)$ for all $y \in A \cap B$. An $R$-orientation is a consistent family on $M$ whose values are generators.

Two consistent families $s$ and $t$ on $A$ agree on a set that is open and closed in $A$. Indeed, near $x$ both come from classes $s_B$ and $t_B$ of one ball $B$. By @lem:pdual-convex the class $s_B - t_B$ is $0$ exactly when its image at $x$ is $0$. So $s = t$ on all of $A \cap B$ or on none of it. On a connected set $A$, two consistent families that agree at one point agree everywhere.

Each class $\alpha \in H_n(M \mid A; R)$ gives the family $x \mapsto \alpha_x$ on $A$, and this family is consistent. To see this, let a chain $z$ represent $\alpha$. The boundary $\partial z$ is a chain in $M \setminus A$. The union $|\partial z|$ of the images of its simplices is compact and misses $A$. For $x \in A$ take a ball $B$ about $x$ that misses $|\partial z|$. Then $z$ is a relative cycle of $(M, M \setminus B)$, and its class $\beta$ has $\beta_y = \alpha_y$ for $y \in A \cap B$, since both are the class of $z$ in $H_n(M \mid y; R)$.

## The Mayer-Vietoris sequence of two closed sets

The induction runs over unions of closed sets. It needs a Mayer-Vietoris sequence for the groups $H_k(M \mid A)$.

::: lemma lem:pdual-relative-mv (Mayer-Vietoris for pairs) {lean="none: the statement uses relative homology, which Mathlib does not have"}
Let $A$ and $B$ be closed subsets of a space $X$. There is a long exact sequence
$$ \begin{gathered} \cdots \to H_{k+1}(X \mid A \cap B) \to H_k(X \mid A \cup B) \xrightarrow{\Phi} H_k(X \mid A) \oplus H_k(X \mid B) \\ \xrightarrow{\Psi} H_k(X \mid A \cap B) \to H_{k-1}(X \mid A \cup B) \to \cdots \end{gathered} $$ {#eq:pdual-relative-mv}
with $\Phi(\alpha) = (\alpha|_A, \alpha|_B)$ and $\Psi(\beta, \gamma) = \beta|_{A \cap B} - \gamma|_{A \cap B}$, the maps being restrictions. The same holds with coefficients in $R$. In cohomology there is a long exact sequence
$$ \begin{gathered} \cdots \to H^k(X \mid A \cap B; R) \to H^k(X \mid A; R) \oplus H^k(X \mid B; R) \to H^k(X \mid A \cup B; R) \\ \xrightarrow{\delta} H^{k+1}(X \mid A \cap B; R) \to \cdots \end{gathered} $$
with the maps $\varphi \mapsto (\varphi, \varphi)$ and $(\varphi, \psi) \mapsto \varphi - \psi$ on cochains, where $H^k(X \mid A; R) = H^k(X, X \setminus A; R)$.
:::

::: proof
Let $U = X \setminus A$ and $V = X \setminus B$. These are open, $U \cup V = X \setminus (A \cap B)$ and $U \cap V = X \setminus (A \cup B)$. The sequence
$$ 0 \to C_\bullet(X) / C_\bullet(U \cap V) \to C_\bullet(X) / C_\bullet(U) \oplus C_\bullet(X) / C_\bullet(V) \to C_\bullet(X) / (C_\bullet(U) + C_\bullet(V)) \to 0 , $$
with the maps $x \mapsto (x, x)$ and $(y, z) \mapsto y - z$, is exact. A chain that lies in $U$ and in $V$ lies in $U \cap V$, since a simplex in $U$ and in $V$ is in $U \cap V$. If $y - z = u + v$ with $u$ in $U$ and $v$ in $V$, then $(y, z)$ is the class of $(y - u, z + v)$, whose two entries are equal. By @prop:exc-small-chains and the five lemma, the right complex has the homology of $(X, U \cup V)$. The long exact sequence of @thm:exc-long-exact gives @eq:pdual-relative-mv.

All three quotients are free, with the simplices not in $U \cap V$, not in $U$ or $V$, and in neither as bases. So the sequence stays exact after $\otimes R$, and, by part 2 of @lem:coh-dual, after $\operatorname{Hom}(\cdot, R)$. By @cor:coh-quasi-iso the right complex has the same homology and cohomology with coefficients as $C_\bullet(X, U \cup V)$. This gives the other two sequences.
:::

## Compact sets

::: lemma lem:pdual-compact (Classes over compact sets) {lean="none: the statement uses relative homology, which Mathlib does not have"}
Let $A$ be a compact subset of the $n$-manifold $M$.

1. $H_k(M \mid A; R) = 0$ for $k > n$.
2. A class $\alpha \in H_n(M \mid A; R)$ with $\alpha_x = 0$ for all $x \in A$ is $0$.
3. For each consistent family $s$ on $M$ there is a class $\alpha \in H_n(M \mid A; R)$ with $\alpha_x = s(x)$ for all $x \in A$. By part 2 it is unique.
:::

::: proof
The proof has four steps.

1. *Unions.* Let $A$ and $B$ be compact, and suppose that the lemma holds for $A$, $B$ and $A \cap B$. In @eq:pdual-relative-mv, the groups of $A$, $B$ and $A \cap B$ vanish in degrees above $n$, and so do those of $A \cup B$. In degree $n$, $H_{n+1}(M \mid A \cap B; R) = 0$, so $\Phi$ is injective. If $\alpha_x = 0$ for all $x \in A \cup B$, then $\alpha|_A = 0$ and $\alpha|_B = 0$ by part 2, so $\alpha = 0$. For part 3 take the classes $\alpha_A$ and $\alpha_B$ of $s$. All images of $\Psi(\alpha_A, \alpha_B)$ at points of $A \cap B$ are $s(x) - s(x) = 0$, so $\Psi(\alpha_A, \alpha_B) = 0$. Exactness gives $\alpha$ with $\Phi(\alpha) = (\alpha_A, \alpha_B)$, and then $\alpha_x = s(x)$ on $A \cup B$.
2. *Convex sets.* Let $M = W$ be an open subset of $\mathbb{R}^n$, and let $A = K$ be compact and convex. By excision $H_k(W \mid K) \cong H_k(\mathbb{R}^n \mid K)$, and @lem:pdual-convex gives parts 1 and 2. For part 3 pick $y \in K$ and take $\alpha$ with $\alpha_y = s(y)$. The families $x \mapsto \alpha_x$ and $s$ agree at $y$, and $K$ is connected, so they agree on $K$. By step 1 and induction on $m$, the lemma holds for $K_1 \cup \cdots \cup K_m$ with all $K_i$ compact and convex. The intersection of $K_1 \cup \cdots \cup K_{m-1}$ with $K_m$ is the union of the $m - 1$ compact convex sets $K_i \cap K_m$.
3. *Compact sets of an open set W of R^n.* Let $\alpha \in H_k(W \mid A; R)$ with $k > n$, or with $k = n$ and all $\alpha_x = 0$. Represent $\alpha$ by a chain $z$. Cover $A$ by finitely many closed balls $D_1, \ldots, D_m$ in $W$ with centres $a_i \in A$ that miss $|\partial z|$, and let $K = D_1 \cup \cdots \cup D_m$. Then $z$ defines $\alpha_K \in H_k(W \mid K; R)$ with $\alpha_K|_A = \alpha$. If $k > n$, then $\alpha_K = 0$ by step 2. If $k = n$, the image of $\alpha_K$ in $H_n(W \mid D_i; R)$ maps to $\alpha_{a_i} = 0$, so it is $0$ by @lem:pdual-convex. So $(\alpha_K)_y = 0$ for all $y \in K$, and $\alpha_K = 0$ by step 2. In both cases $\alpha = 0$. For part 3, cover $A$ by such a $K$, take the class of step 2 for $K$ and restrict it to $A$.
4. *The general case.* Each $x \in A$ has a chart $h \colon U \to \mathbb{R}^n$ and a closed ball about $h(x)$ in $h(U)$. Finitely many of their interiors cover $A$. So $A = A_1 \cup \cdots \cup A_m$, with each $A_i$ compact and inside the domain $U_i$ of a chart. For a compact $C \subseteq U_i$, excision gives $H_k(U_i \mid C) \cong H_k(M \mid C)$, compatibly with the restrictions to points. So step 3 holds for $C$. The set $(A_1 \cup \cdots \cup A_{i-1}) \cap A_i$ is a compact subset of $U_i$, and step 1 with induction on $i$ completes the proof.
:::

## The top homology group

::: theorem thm:pdual-top-homology (The top homology of a closed manifold) {lean="none: the statement uses local homology, which Mathlib does not have"}
Let $M$ be a closed connected $n$-manifold.

1. If $M$ is orientable, the map $H_n(M) \to H_n(M \mid x)$ is an isomorphism for each $x$, and $H_n(M) \cong \mathbb{Z}$.
2. If $M$ is not orientable, then $H_n(M) = 0$.
3. $H_n(M; \mathbb{Z}/2) \cong \mathbb{Z}/2$, and $H_k(M; R) = 0$ for all $k > n$.
:::

::: proof
Take $A = M$ in @lem:pdual-compact, so that $H_k(M \mid M; R) = H_k(M; R)$. By parts 2 and 3, $\alpha \mapsto (x \mapsto \alpha_x)$ is an isomorphism from $H_n(M; R)$ to the group of consistent families on $M$. Part 1 gives the vanishing above $n$.

Let $s$ be a consistent family with $R = \mathbb{Z}$. Near each point $s(x) = c \, \mu_x$ with $\mu_x$ a generator and $c \ge 0$, and $c$ is locally constant, so it is constant on $M$. If $c > 0$, then $s / c$ is an orientation. So if $M$ is not orientable, $s = 0$. If $\mu$ is an orientation, then $s / c$ is $\mu$ or $- \mu$ by part 3 of @prop:pdual-orientation-cover. So the families are the multiples of $\mu$, and the value at $x$ determines them. With $R = \mathbb{Z}/2$ a consistent family is locally constant, so it is $0$ or the family of @prop:pdual-z2-orientable.
:::

By @prop:shom-rp2 and part 3 of @prop:cell-surfaces, $H_2 = 0$ for $\mathbb{R}P^2$, the Klein bottle and every surface $N_h$. So these surfaces are not orientable. The surfaces $M_g$ have $H_2 \cong \mathbb{Z}$, so they are orientable.

## The fundamental class

::: definition def:pdual-fundamental-class (Fundamental class) {lean="none: the definition uses local homology, which Mathlib does not have"}
Let $M$ be a closed manifold with an $R$-orientation $\mu$. The **fundamental class** of $M$ is the unique class $[M] \in H_n(M; R)$ with $[M]_x = \mu_x$ for all $x \in M$.
:::

It exists and is unique by @lem:pdual-compact with $A = M$. More generally, for a compact $A \subseteq M$ in any oriented manifold, we write $\mu_A$ for the unique class in $H_n(M \mid A; R)$ with $(\mu_A)_x = \mu_x$ on $A$. For $A \subseteq B$ the class $\mu_B$ restricts to $\mu_A$.

::: theorem thm:pdual-fundamental-class (Fundamental classes) {lean="none: the statement uses the fundamental class, which this library has not defined yet"}
Let $M$ be a closed manifold.

1. If $M$ is connected and orientable, the fundamental class of each orientation generates $H_n(M) \cong \mathbb{Z}$, and this gives a bijection from the two orientations to the two generators.
2. Each closed manifold has a fundamental class $[M] \in H_n(M; \mathbb{Z}/2)$. If $M$ is connected, it is the nonzero element of $H_n(M; \mathbb{Z}/2) \cong \mathbb{Z}/2$.
3. If $M$ is oriented with the components $M_1, \ldots, M_r$, then $[M] = [M_1] + \cdots + [M_r]$, with the classes pushed into $H_n(M)$.
:::

::: proof
1. $[M]$ maps to the generator $\mu_x$ under the isomorphism $H_n(M) \to H_n(M \mid x)$ of @thm:pdual-top-homology. Conversely a generator $g$ gives the family $x \mapsto g_x$, whose values are generators, so it is an orientation with $[M] = g$.
2. This is @prop:pdual-z2-orientable with part 3 of @thm:pdual-top-homology.
3. The sum has the image $\mu_x$ at each point $x$, since the classes of the other components lie in $M \setminus x$. Uniqueness gives the equality.
:::

## Surfaces

Let $\mathcal{K}$ triangulate a closed connected surface $M$ as in Section 11.1. Suppose that the triangles are oriented so that $\Sigma = \sum_t t$ is a cycle. Let $x$ be an inner point of a triangle $t$. The other triangles lie in $M \setminus x$, so the image of $\Sigma$ in $H_2(M \mid x)$ is the class of $t$. By @lem:exc-simplex-pair and excision this class is a generator. So $[\Sigma] \ne 0$, and $M$ is orientable by part 2 of @thm:pdual-top-homology. Since $M$ is connected, the proof of that theorem writes $[\Sigma] = c \, \mu$ for an orientation $\mu$ and an integer $c \ge 0$. The value of $[\Sigma]$ at $x$ is a generator, so $c = 1$. So $[\Sigma]$ generates $H_2(M)$, and $[\Sigma] = [M]$ for the orientation that it defines.

Conversely, let $M$ be oriented. By @thm:shom-simplicial-singular, $[M]$ is the class of a simplicial cycle $\sum_t c_t \, t$. At an inner point of $t$ its image is $c_t$ times a generator, so $c_t = \pm 1$. So the triangles of $\mathcal{K}$ can be oriented as in part 3 of @prop:pdual-dual-surface exactly when $M$ is orientable. For the torus as a Delta complex this gives $[T] = [\sigma - \tau]$, as in @prop:cup-torus, and for $M_g$ it gives the class $[X_w]$ of @prop:cell-surfaces. Without an orientation, each edge still lies in two triangles, so $\sum_t t$ is a cycle modulo $2$. It is the fundamental class in $H_2(M; \mathbb{Z}/2)$.

::: algorithm alg:pdual-orient (Orienting the triangles of a surface)
1. input: the triangles of a connected closed triangulated surface
2. give the first triangle the sign $+1$ with its vertices in increasing order, and put it in a queue
3. take a triangle $t$ from the queue; for each edge $e$ of $t$ and the other triangle $u$ at $e$, the sign of $u$ must make $[\partial u : e] = - [\partial t : e]$
4. if $u$ has no sign yet, give it this sign and put it in the queue; if it has the other sign, return "not orientable"
5. when the queue is empty, return the signs $\varepsilon_t$ and the cycle $\sum_t \varepsilon_t \, t$
:::

The sign of the first triangle forces all the others, so a conflict in step 4 means that no orientation exists. The function `FundamentalClass` of the package `duality` runs this algorithm and checks that the result is a cycle. On the torus with $7$ vertices it gives $7$ triangles of each sign. On $\mathbb{R}P^2$ with $6$ vertices it meets a conflict.

::: check chk:pdual-fundamental-class
1. Why is each open subset of an orientable manifold orientable, while a closed manifold with $H_n(M) = 0$ is not orientable?
2. Find $[S^2]$ for the boundary of the tetrahedron $[0, 1, 2, 3]$ as a sum of its four triangles with signs.
3. Is $\mathbb{R}P^3$ orientable? Use @prop:cell-rpn.
:::
