---
title: "Witt's extension theorem"
---

A group of matrices is easy to work with if it moves many things. The group $\mathrm{GL}_n(q)$ sends each basis to each other one. A group that keeps a form cannot do this, because it keeps the numbers $B(v, w)$. The next theorem says that there is no other obstacle. It goes back to Witt, who worked with quadratic forms over fields of characteristic other than 2 [@witt1937]. We prove **Witt's extension theorem** for all three kinds of forms.

::: theorem thm:liet-witt (Witt's extension theorem) {lean="none: Mathlib does not have this theorem for these forms"}
Let $V$ be a space with a nondegenerate form as in @def:liet-forms. Let $U$ be a subspace, and let $g \colon U \to V$ be an isometry. In case 3 with $q$ even and $\dim V$ odd suppose in addition that $g(U \cap V^\perp) = g(U) \cap V^\perp$. Then $g$ extends to an isometry $V \to V$.
:::

The additional condition is necessary. An isometry of $V$ maps $V^\perp$ to itself. In the space $\mathbb{F}_2^3$ with $Q = xy + z^2$ let $r = (0, 0, 1)$ and $u = (1, 1, 0)$. Then $Q(r) = Q(u) = 1$, and $r \mapsto u$ is an isometry between two lines. It has no extension, because $r \in V^\perp$ and $u \notin V^\perp$.

::: proof
*Plan of the proof.* We extend $g$ one dimension at a time. After a correction $g$ is the identity on a hyperplane $U_0$ of $U$, and it moves one more vector $u$ to $u + p$. If $B(p, u) \ne 0$, one simple isometry of $V$ does the same. If not, then $p$ is isotropic, and we extend $g$ first to the hyperplane $\{p\}^\perp$ and then to $V$. The case $V^\perp \ne 0$ comes at the end.

Suppose first that $V^\perp = 0$. We use induction on $\dim U$. For $U = 0$ the identity is an extension.

*Step 1: reduction.* Let $U_0$ be a subspace of $U$ with $\dim U_0 = \dim U - 1$. By induction there is an isometry $h$ of $V$ that agrees with $g$ on $U_0$. If $h^{-1}g$ has an extension $k$, then $hk$ extends $g$. So we may replace $g$ by $h^{-1}g$ and assume that $g(v) = v$ for $v \in U_0$. Let $u \in U$ with $u \notin U_0$, and let $p = g(u) - u$. If $p = 0$, the identity is an extension. Let $p \ne 0$. For $v \in U_0$ we have $B(v, p) = B(gv, gu) - B(v, u) = 0$. So $U_0 \subset \{p\}^\perp$. Since $g$ keeps the form at $u$,
$$
B(u, p) + B(p, u) + B(p, p) = 0, \qquad \text{and in case 3 } \ B(p, u) + Q(p) = 0 .
$$ {#eq:liet-witt-p}

*Step 2: the case $\beta = B(p, u) \ne 0$.* Let $T(v) = v + \lambda_vp$ with $\lambda_v = \beta^{-1}B(p, v)$. Then $T(v) = v$ on $U_0$, and $T(u) = u + p = g(u)$. We check that $T$ keeps the form. In case 3 $Q(Tv) = Q(v) + \lambda_v\cdot\beta\lambda_v + \lambda_v^2Q(p)$, and this is $Q(v)$ by @eq:liet-witt-p. In cases 1 and 2
$$
B(Tv, Tw) - B(v, w) = \lambda_wB(v, p) + \bar\lambda_vB(p, w) + \bar\lambda_v\lambda_wB(p, p),
$$
where the bar is the identity in case 1. In case 1 $B(v, p) = -\beta\lambda_v$, $B(p, w) = \beta\lambda_w$ and $B(p, p) = 0$, so the sum is 0. In case 2 $B(v, p) = \bar\beta\bar\lambda_v$ and $B(p, w) = \beta\lambda_w$, and $B(p, p) = -\beta - \bar\beta$ by @eq:liet-witt-p. The sum is $\bar\lambda_v\lambda_w(\bar\beta + \beta - \beta - \bar\beta) = 0$. A linear map $V \to V$ that keeps $B$ is injective, because $V^\perp = 0$. So $T$ is an isometry, and it extends $g$.

*Step 3: the case $B(p, u) = 0$, extension to a hyperplane.* By @eq:liet-witt-p the vector $p$ is isotropic. In case 1 there is nothing to show for this. Let $H = \{p\}^\perp$. It has dimension $\dim V - 1$, and it contains $p$, $U_0$, $u$ and $g(u) = u + p$. So $U$ and $g(U)$ are subspaces of $H$. We want a subspace $W$ with $H = U \oplus W = g(U) \oplus W$. If $g(U) = U$, any complement of $U$ in $H$ will do. If $g(U) \ne U$, then $p \notin U$ and $p \notin g(U)$, and
$$
U \oplus \langle p \rangle = U + g(U) = g(U) \oplus \langle p \rangle .
$$
Let $C$ be a complement of $U + g(U)$ in $H$. Then $W = \langle p \rangle \oplus C$ has the property. Now extend $g$ to $H$ by $g(w) = w$ for $w \in W$. This map $H \to H$ is bijective. It is an isometry, because for $w \in W$ and $v = v_0 + au$ with $v_0 \in U_0$
$$
B(gv, gw) - B(v, w) = B(ap, w) = 0 .
$$

*Step 4: extension to $V$.* As $\{p\}^\perp = H$, the vectors of $H$ that are orthogonal to $H$ are the multiples of $p$. The isometry $g \colon H \to H$ keeps this line, so $g(p) = \mu p$ with $\mu \ne 0$. By @lem:liet-hyperbolic there is an isotropic $z$ with $B(p, z) = 1$. Then $z \notin H$ and $V = H \oplus \langle z \rangle$. We look for an isotropic $z'$ with
$$
B(gh, z') = B(h, z) \quad \text{for all } h \in H .
$$ {#eq:liet-witt-z}
Since $V^\perp = 0$ and $g$ is a bijection of $H$, there is a vector $z''$ that satisfies @eq:liet-witt-z. Each $z'' + ap$ satisfies it too, since $gh \in H$. Taking $h = p$ we see that $B(p, z'') \ne 0$. In case 1 let $z' = z''$. In case 3 $Q(z'' + ap) = Q(z'') + aB(p, z'')$ is 0 for one value of $a$. In case 2
$$
B(z'' + ap, z'' + ap) = B(z'', z'') + c + \bar c \quad \text{with } c = \bar aB(p, z''),
$$
and this is 0 for a suitable $c$, because $c + \bar c$ takes all values in $\mathbb{F}_q$. So $z'$ exists. Extend $g$ to $V$ by $g(z) = z'$. This linear map keeps the form on $H$ and at $z$, and it keeps $B(h, z)$ for $h \in H$. So it keeps the form on $V$, and it is an isometry.

*Step 5: the case $V^\perp \ne 0$.* By @lem:liet-hyperbolic this is case 3 with $q$ even and $\dim V$ odd, and $V^\perp = \langle r \rangle$ with $Q(r) \ne 0$. If $r \notin U$, then $r \notin g(U)$ by the assumption. We extend $g$ to $U \oplus \langle r \rangle$ by $g(r) = r$. The form is kept, because $Q(v + ar) = Q(v) + a^2Q(r)$ for all $v$. So let $r \in U$. Then $g(r) = ar$, and $Q(g(r)) = Q(r)$ gives $a^2 = 1$ and $a = 1$.

On $V/\langle r \rangle$ the form $B$ gives an alternating form that is nondegenerate, and $g$ gives an isometry $U/\langle r \rangle \to V/\langle r \rangle$. By the first part it extends to an isometry $\tilde g$ of $V/\langle r \rangle$ in case 1. Let $v \in V$. In the coset $\tilde g(v + \langle r \rangle)$ there is exactly one vector $v'$ with $Q(v') = Q(v)$, because $Q(w + ar) = Q(w) + a^2Q(r)$ and squaring is a bijection of $\mathbb{F}_q$. Put $g(v) = v'$. This agrees with the old $g$ on $U$. For $v, w \in V$ we have
$$
Q(v' + w') = Q(v) + Q(w) + B(v', w') = Q(v) + Q(w) + B(v, w) = Q(v + w) .
$$
So $v' + w'$ is the vector $(v + w)'$. In the same way $av' = (av)'$. Hence $g$ is linear and keeps $Q$. If $v' = 0$, then $v \in \langle r \rangle$ and $Q(v) = 0$, so $v = 0$. So $g$ is an isometry.
:::

The hyperplane $H$ and the vectors $p$, $u$, $z$ are in @fig:liet-witt.

::: figure fig:liet-witt {fig=a15-liet-witt width=0.8}
The second case of the proof. The gray plane is $H = \{p\}^\perp$. The isometry moves $u$ to $g(u) = u + p$, and it is first extended to $H$. Then a vector $z$ outside $H$ is moved to a vector $z'$ that has the same values with $g(H)$ as $z$ has with $H$.
:::

::: example ex:liet-witt-steps (An extension in steps)
Let $V = \mathbb{F}_3^3$ with $Q = x^2 + y^2 + z^2$. Here $B(v, w) = 2(v_1w_1 + v_2w_2 + v_3w_3)$. The vector $u = (1, 1, 1)$ is isotropic.

*First isometry:* $g(u) = (1, -1, 1)$. Then $p = (0, -2, 0) = (0, 1, 0)$ and $\beta = B(p, u) = 2 \ne 0$. So Step 2 applies. We have $\lambda_v = v_2$, and $T(v) = v + v_2p$ is the map $(v_1, v_2, v_3) \mapsto (v_1, -v_2, v_3)$.

*Second isometry:* $g(u) = -u$. Now $p = -2u = u$ and $B(p, u) = 0$. The hyperplane $H = \{u\}^\perp$ is given by $x + y + z = 0$, and it contains $u$. We have $g(U) = U = \langle u \rangle$, and we can take $W = \langle w \rangle$ with $w = (1, -1, 0)$. So $g(u) = -u$ and $g(w) = w$ on $H$. For Step 4 take $z = (-1, -1, 1)$. It is isotropic, and $B(u, z) = 2 \cdot (-1) = 1$. We need $B(-u, z') = B(u, z) = 1$ and $B(w, z') = B(w, z) = 0$, and $z' = -z$ satisfies both. It is isotropic. The extension is $-1$ on $\langle u, z \rangle$ and 1 on $\langle w \rangle$.
:::

We collect what we need later. Note that a bijective linear map between two totally isotropic subspaces is always an isometry.

::: corollary cor:liet-witt (What the isometry group can move) {lean="none: follows from the theorem, which Mathlib does not have"}
Let $V$ be a space with a nondegenerate form, and let $G$ be the group of all isometries of $V$.

1. $G$ is transitive on the totally isotropic subspaces of each dimension $k$. The stabilizer of such a subspace $T$ induces the whole group $\mathrm{GL}(T)$ on $T$.
2. $G$ is transitive on the isotropic vectors and on the hyperbolic pairs.
3. Each totally isotropic subspace lies in one whose dimension is the Witt index.
4. Let $U_1, U_2$ be isometric subspaces of $V$ on which $B$ has radical 0. Then $U_1^\perp$ and $U_2^\perp$ are isometric.
:::

::: proof
If $T$ is totally isotropic, then $T \cap V^\perp = 0$, because $V^\perp$ is anisotropic. If $B$ has radical 0 on $U$, then $U \cap V^\perp = 0$ too. So the additional condition in the theorem holds in all cases below.

Part 1 is the theorem for a bijective linear map $T \to T'$ and for the elements of $\mathrm{GL}(T)$. In part 2 the maps are $v \mapsto v'$ and $e \mapsto e', f \mapsto f'$. For part 3 let $T'$ be a totally isotropic subspace of the largest dimension, and let $T_1 \le T'$ with $\dim T_1 = \dim T$. If $g(T_1) = T$, then $T \le g(T')$. For part 4 extend an isometry $U_1 \to U_2$ to $g \in G$. Then $g(U_1^\perp) = U_2^\perp$.
:::

Part 4 says that isometric summands can be cancelled. T5 has this theorem of Witt for quadratic forms over a general field.

The isotropic points are the first object on which the groups act. A *point* of $V$ is a subspace of dimension 1, as in Chapter 8, and it is isotropic if its vectors are.

::: definition def:liet-polar-space (Polar space) {lean="none: not in Mathlib"}
Let $V$ be a space with a nondegenerate form. The **polar space** of $V$ is the set of the isotropic points together with the totally isotropic subspaces. Two isotropic points $x, y$ are *collinear* if $B(x, y) = 0$.
:::

So two different collinear points span a totally isotropic plane, and we call it a *line* of the polar space. It has $q + 1$ points, or $q^2 + 1$ in the Hermitian case. The picture of Section 9.1 is the polar space of the alternating form on $\mathbb{F}_2^4$. The rule that we found there holds in general. Let $x$ be an isotropic point and $L$ a line. The points $y$ on $L$ with $B(x, y) = 0$ form the kernel of a linear form on $L$. So $x$ is collinear with exactly one point of $L$ or with all of them.

::: check chk:liet-witt
1. Let $V = \mathbb{F}_5^2$ with $Q = xy$. Which isometries $V \to V$ extend the map $(1, 0) \mapsto (2, 0)$?
2. Let $V = \mathbb{F}_2^4$ with the form of Section 9.1. How many isometries of $V$ extend the identity of the plane $\{0, 1000, 0010, 1010\}$?
3. Where does the proof use that $B(p, z'')$ is not 0?
:::
