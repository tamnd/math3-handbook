---
title: Maps that keep distances
---

An isometry of Riemannian manifolds is a diffeomorphism that keeps the inner products of tangent vectors. So it keeps the lengths of curves and the distances. Now start from the other end. A map keeps all distances, and nobody tells you that it has a derivative. Is it an isometry?

We first compare distances near $p$ with distances in the tangent space.

::: lemma lem:hori-two-vectors (Two short geodesics)
Let $M$ be connected, $p \in M$ and $v, w \in T_pM$. Then
$$ \lim_{t \to 0, \, t > 0} \frac{d(\exp_p(tv), \exp_p(tw))}{t} = |v - w| . $$ {#eq:hori-two-vectors}
:::

::: proof
Use normal coordinates $x$ at $p$, with $g_{ij}(0) = \delta_{ij}$ (@prop:rgeo-normal-coordinates). Let $0 < \eta < 1$. There is a $\rho > 0$ such that on the normal ball $B_\rho(p)$ the norm of a tangent vector is between $1 - \eta$ and $1 + \eta$ times its Euclidean norm in the coordinates. Let $R > \max(|v|, |w|)$ and $3Rt < \rho$. In the coordinates the points are $tv$ and $tw$. The segment between them lies in $B_\rho(p)$, so $d \le (1 + \eta) t|v - w|$. A curve between them that leaves $B_{3Rt}(p)$ has a length of at least $4Rt$, and $d \le 2Rt$ by a way through $p$. So for $d$ only the curves in $B_\rho(p)$ matter, and their length is at least $(1 - \eta)t|v - w|$. Since $\eta$ can be any small number, the limit follows.
:::

::: theorem thm:hori-myers-steenrod (Myers and Steenrod)
Let $M$ and $N$ be connected Riemannian manifolds. Let $\varphi \colon M \to N$ be a map from $M$ onto $N$ with
$$ d_N(\varphi(x), \varphi(y)) = d_M(x, y) \qquad \text{for all } x, y \in M . $$ {#eq:hori-keeps}
Then $\varphi$ is a smooth diffeomorphism and an isometry of Riemannian manifolds.
:::

This is the **Myers-Steenrod theorem**.

::: proof
By @eq:hori-keeps $\varphi$ is continuous and injective. It is onto, so it has an inverse, and $\varphi^{-1}$ keeps distances too.

*Geodesics.* Fix $p \in M$, and let $p' = \varphi(p)$. Choose $\varepsilon > 0$ such that $\exp_p$ and $\exp_{p'}$ are diffeomorphisms from the balls of radius $\varepsilon$ onto normal balls. Let $v \in T_pM$ with $|v| < \varepsilon$, and let $c(t) = \exp_p(tv)$ for $0 \le t \le 1$. By @cor:rgeo-shortest-is-geodesic, $d(c(s), c(t)) = |s - t||v|$ for $s$, $t$ close to each other. So $\varphi \circ c$ has the same property, and by @lem:hori-metric-geodesic it is a geodesic of $N$ with the speed $|v|$. Let $A(v) \in T_{p'}N$ be its velocity at $0$. Then $|A(v)| = |v|$ and
$$ \varphi(\exp_p v) = \exp_{p'}(A(v)) \qquad (|v| < \varepsilon) . $$ {#eq:hori-conjugate}
The curve for $sv$ with $0 \le s \le 1$ is $t \mapsto c(st)$, so $A(sv) = sA(v)$. Hence there is one extension of $A$ to $T_pM$ with $A(sv) = sA(v)$ for all $s \ge 0$. It still has $|A(v)| = |v|$.

*Inner products.* Let $v, w \in T_pM$. By @eq:hori-conjugate and @eq:hori-keeps the points $\exp_p(tv)$ and $\exp_p(tw)$ have the same distance as $\exp_{p'}(tA(v))$ and $\exp_{p'}(tA(w))$, for small $t > 0$. Divide by $t$ and let $t \to 0$. @lem:hori-two-vectors gives $|v - w| = |A(v) - A(w)|$. Since $A$ keeps the norms, $|v - w|^2 = |v|^2 - 2\langle v, w\rangle + |w|^2$ shows that $\langle A(v), A(w) \rangle = \langle v, w \rangle$.

*$A$ is linear.* Let $a, b \in \mathbb{R}$ and $u = av + bw$. The number $|A(u) - aA(v) - bA(w)|^2$ is a combination of inner products of $A(u)$, $A(v)$, $A(w)$. They are equal to the inner products of $u$, $v$, $w$, so the number is $|u - av - bw|^2 = 0$. So $A$ is linear, and it is injective. Hence $\dim M \le \dim N$. The same argument for $\varphi^{-1}$ gives $\dim N \le \dim M$, so $A$ is an isomorphism.

*$\varphi$ is smooth.* By @eq:hori-conjugate, $\varphi = \exp_{p'} \circ A \circ \exp_p^{-1}$ on the ball $B_\varepsilon(p)$. This is a composition of smooth maps. Its derivative at $p$ is $A$, which keeps inner products. Since $p$ was any point, $\varphi$ is a local isometry. It is bijective, so it is a diffeomorphism.
:::

The proof uses twice that $\varphi$ is onto. The inverse map shows that the dimensions are equal, and at the end a bijective local isometry is a diffeomorphism. Without this condition the map $x \mapsto (x, 0)$ from $\mathbb{R}$ to $\mathbb{R}^2$ keeps distances and is no isometry.

::: pitfall pit:hori-two-isometries (Two meanings of isometric)
A smooth map $F$ with $|dF v| = |v|$ keeps the lengths of curves. It does not have to keep the distances. The inclusion of the unit circle in the plane is an example. The distance of two antipodal points is $\pi$ on the circle and $2$ in the plane. The covering $\mathbb{R}^2 \to \mathbb{R}^2/\mathbb{Z}^2$ is a local isometry and does not keep distances either.
:::

## The isometry group

The isometries of $M$ with the composition are a group, the **isometry group of a Riemannian manifold**. We write $\operatorname{Iso}(M)$ and use the compact-open topology. For compact $M$ this is the topology of the distance $D(\varphi, \psi) = \max_x d(\varphi(x), \psi(x))$.

Myers and Steenrod proved more [@myerssteenrod1939]. For each connected $M$ the group $\operatorname{Iso}(M)$ is a Lie group, and it acts smoothly on $M$. We state this without a proof. An isometry is known from the image of one point and one orthonormal basis (@thm:rgeo-isometry-rigidity). So the dimension of $\operatorname{Iso}(M)$ is at most $n + \frac{1}{2} n(n - 1) = \frac{1}{2} n(n + 1)$ for $n = \dim M$. The spaces $\mathbb{R}^n$, $S^n$ and $\mathbb{H}^n$ reach this number. The next part has a short proof.

::: proposition prop:hori-isometry-compact (Compact isometry groups)
If $M$ is compact and connected, then $\operatorname{Iso}(M)$ is a compact topological group.
:::

::: proof
Isometries keep $d$, so $D(\alpha\varphi\beta, \alpha\psi\beta) = D(\varphi, \psi)$ for $\alpha, \beta \in \operatorname{Iso}(M)$. So $D(\varphi\psi, \varphi_0\psi_0) \le D(\varphi, \varphi_0) + D(\psi, \psi_0)$ and $D(\varphi^{-1}, \psi^{-1}) = D(\psi, \varphi)$. Hence products and inverses are continuous.

Let $(\varphi_k)$ be a sequence in $\operatorname{Iso}(M)$, and take $\iota \colon M \to \mathbb{R}^N$ and $\Lambda$ as in the proof of @thm:hori-closed-geodesic. The maps $\iota \circ \varphi_k$ are bounded, and $|\iota(\varphi_k(x)) - \iota(\varphi_k(y))| \le \Lambda \, d(x, y)$. So by @thm:fsp-ascoli a subsequence converges uniformly. As in that proof there is a map $\varphi \colon M \to M$ with $D(\varphi_k, \varphi) \to 0$ for the subsequence. In the limit $d(\varphi(x), \varphi(y)) = d(x, y)$.

The map $\varphi$ is onto. Let $y \in M$ and $y = \varphi_k(x_k)$. Then $d(y, \varphi(x_k)) \le D(\varphi_k, \varphi) \to 0$. The set $\varphi(M)$ is compact, so $y \in \varphi(M)$. By @thm:hori-myers-steenrod $\varphi$ is an isometry. So each sequence in $\operatorname{Iso}(M)$ has a subsequence with a limit in $\operatorname{Iso}(M)$, and this metric space is compact.
:::

For example, $\operatorname{Iso}(S^n) = O(n + 1)$ is compact. The group of $\mathbb{R}^n$ contains the translations and is not compact.

::: check chk:hori-myers-steenrod
1. Let $\varphi \colon \mathbb{R}^n \to \mathbb{R}^n$ keep the Euclidean distances and be onto. What does the theorem say, and which formula for $\varphi$ follows?
2. Let $M$ be compact, and let $\varphi \colon M \to M$ keep distances. Show that $\varphi$ is onto.
3. Which step of the proof of compactness fails for $M = \mathbb{R}^n$?
:::
