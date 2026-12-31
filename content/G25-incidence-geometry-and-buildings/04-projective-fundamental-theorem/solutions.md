---
title: Solutions
---

## Check yourself

::: answer chk:fprj-opening
1. A point of the line has $x + \omega y + z = 0$. Squaring is additive in characteristic $2$, so $x^2 + \omega^2y^2 + z^2 = 0$. The image is the line $x + \omega^2y + z = 0$.
2. No. The map is well defined, since $(\lambda x)^2 = \lambda^2x^2$. But $[1 : 1 : 0]$ and $[1 : 2 : 0]$ both go to $[1 : 1 : 0]$.
3. They are $[1 : 0 : 0]$, $[0 : 1 : 0]$ and $[1 : 1 : 0]$, the points of the line with coordinates in $\mathbb{F}_2$.
:::

::: answer chk:fprj-semilinear
1. Yes. It is additive, and $\overline{x\alpha} = \bar x\,\bar\alpha$, so it is semilinear for complex conjugation. It gives the collineation $[z : 1] \mapsto [\bar z : 1]$, $[1 : 0] \mapsto [1 : 0]$ of the line $\mathbf{P}^1(\mathbb{C})$.
2. If $x + a = x\lambda$, then $\lambda \ne 1$ since $a \ne 0$, and $a = x(\lambda - 1)$ gives $x \in aD$. If $x + a = a\lambda$, then $x = a(\lambda - 1) \in aD$. Both are false, since $x \notin aD$.
3. From $xj = xic$ we get $c = i^{-1}j = -ij = -k$. Here $\sigma(\alpha) = i^{-1}\alpha i$ and $\sigma'(\alpha) = j^{-1}\alpha j$. So $\sigma'(i) = -jij = -i$, and $c^{-1}\sigma(i)c = k\,i\,(-k) = -kik = -i$.
:::

::: answer chk:fprj-groups
1. For $x \ne 0$ we have $(xj)i = -xk$ but $(xi)j = xk$, so $x \mapsto xi$ is not linear. The map $x \mapsto ix$ is the matrix $iI$, and $i(x\alpha) = (ix)\alpha$.
2. By @thm:fprj-fundamental each collineation is $\mathbf{P}(f)$ for a semilinear $f$, and the only automorphism of $\mathbb{F}_2$ is the identity. So $f$ is linear.
3. @lem:vebl-join speaks about a point $P$ outside a subspace $U$. If $P \in \langle S_0 \rangle$, then $\langle S \rangle = \langle S_0 \rangle$, and the induction hypothesis gives the claim at once.
:::

::: answer chk:fprj-frames
1. No. The points $[1 : 0 : 0]$, $[0 : 1 : 0]$ and $[1 : 1 : 0]$ are on the line $x_3 = 0$, so three of the four points come from dependent vectors.
2. By part 2 of @thm:fprj-frames, exactly for the central $a$, that is, for $a \in \mathbb{R}^{\times}$.
3. Two, by part 3 of @thm:fprj-frames, since $\operatorname{Aut}(\mathbb{F}_9)$ has the two elements $\alpha \mapsto \alpha$ and $\alpha \mapsto \alpha^3$.
:::

::: answer chk:fprj-elations
1. Take $u = e_1$ and $\varphi = (0, 0, 1)$. Then $\varphi u = 0$, the axis is $x_3 = 0$, and $(I + E_{13})e_3 = e_1 + e_3$. The matrix is $I + E_{13}$.
2. $(u\varphi)(u\varphi) = u(\varphi u)\varphi$, and $\varphi u = 0$.
3. There are $q^2 + q + 1$ centres, and $q + 1$ lines through each centre. For a centre $[u]$ and an axis $\varphi x = 0$ the elations are $\mathbf{P}(I + tu\varphi)$ with $t \ne 0$. They are distinct: if $I + tu\varphi = \lambda(I + t'u\varphi)$, then a vector of the axis gives $\lambda = 1$, and so $t = t'$. This gives $(q^2 + q + 1)(q + 1)(q - 1)$ elations, that is, $21$ for $q = 2$ and $104$ for $q = 3$.
:::

::: answer chk:fprj-von-staudt
1. Yes. In $\mathbb{F}_5$ we have $(1 + 3)/2 = 2$, so $2$ is the midpoint of $1$ and $3$.
2. They are the images of the four distinct points $x$, $-x$, $1$, $x^2$, and $\varphi$ is injective.
3. The equation $(1 - 2)(d - 3) = -(1 - 3)(d - 2)$ gives $3 - d = 2d - 4$, so $3d = 7 = 2$ and $d = 4$.
:::

::: answer chk:fprj-polarities
1. The polar line is $y_1 + y_2 + y_3 = 0$, with the points $[1 : 1 : 0]$, $[1 : 0 : 1]$ and $[0 : 1 : 1]$. The point is not absolute, since $1 + 1 + 1 = 1$.
2. By @thm:fprj-correlation a polarity comes from a nondegenerate reflexive form on $D^3$. An alternating one would need an even dimension by @thm:fprj-birkhoff-von-neumann.
3. Yes, since $B(y, x) = \sum_i \bar y_ix_i$ is the conjugate of $B(x, y)$. There are no absolute points, since $B(x, x) = \sum_i |x_i|^2 > 0$ for $x \ne 0$.
:::

::: answer chk:fprj-affine
1. They are $(0, 0)$, $(1, 2)$ and $(2, 1) = 2 \cdot (1, 2)$.
2. It maps parallel lines to parallel lines. So $\varphi(yD)$ is parallel to $\varphi(x + yD)$, and both lines have the same point at infinity.
3. It is the identity. By @thm:fprj-affine, $\varphi = f + b$, and $b = 0$ since $\varphi(0) = 0$. The only automorphism of $\mathbb{R}$ is the identity (@lem:afg-real-automorphism), so $f$ is linear, and $f(e_1) = e_1$, $f(e_2) = e_2$.
:::

## Exercises

::: solution exr:fprj-frame-five
1. The matrix with the columns $(1, 1, 0)$, $(0, 1, 1)$, $(1, 0, 1)$ has the determinant $2 \ne 0$. From $(1, 2, 2) = \alpha(1, 1, 0) + \beta(0, 1, 1) + \gamma(1, 0, 1)$ we get $\alpha + \gamma = 1$, $\alpha + \beta = 2$, $\beta + \gamma = 2$. The sum gives $2(\alpha + \beta + \gamma) = 5 = 0$, so $\alpha + \beta + \gamma = 0$, and then $\beta = 4$, $\alpha = 3$, $\gamma = 3$. All three are nonzero. So $A_4$ and any two of $A_1, A_2, A_3$ come from independent vectors, and the points form a frame.
2. As in the proof of @thm:fprj-frames, take the columns $3(1, 1, 0)$, $4(0, 1, 1)$ and $3(1, 0, 1)$:
$$ A = \begin{pmatrix} 3 & 0 & 3 \\ 3 & 4 & 0 \\ 0 & 4 & 3 \end{pmatrix}, \qquad A \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 6 \\ 7 \\ 7 \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix} . $$
3. Four. If $A'$ is another one, then $A^{-1}A'$ fixes the standard frame, so it is $\lambda I$ by part 2 of @thm:fprj-frames. So the matrices are $\lambda A$ with $\lambda \in \mathbb{F}_5^{\times}$. The program checks this.
:::

::: solution exr:fprj-cubes-nine
1. Yes. The map $\sigma(\alpha) = \alpha^3$ is the Frobenius automorphism of $\mathbb{F}_9$, and $\varphi = \mathbf{P}(\sigma)$ for the bijective $\sigma$-semilinear map $x \mapsto \sigma(x)$. Let $\varphi[x] = [x]$, and scale $x$ so that its first nonzero coordinate is $1$. Then $\sigma(x) = x\lambda$, and the first coordinate gives $\lambda = 1$. So $x_i^3 = x_i$, that is, $x_i \in \mathbb{F}_3$. Conversely these points are fixed. So $\varphi$ fixes the $13$ points of $\mathbf{P}^2(\mathbb{F}_3)$.
2. The map is well defined, since $(\lambda x_i)^2 = \lambda^2x_i^2$. But $[1 : 1 : 0]$ and $[1 : -1 : 0]$ both go to $[1 : 1 : 0]$. So it is not a bijection and not a collineation. Its fixed points are found as in part 1: with the first nonzero coordinate $1$ we get $x_i^2 = x_i$, so each $x_i$ is $0$ or $1$. So the map fixes $7$ points. The program confirms both answers.
:::

::: solution exr:fprj-frames-three
The plane has $13$ points, and each line has $4$. The first point has $13$ choices and the second $12$. The third is not on the line of the first two, so it has $13 - 4 = 9$ choices. The fourth is not on the three sides of the triangle, which cover $3 \cdot 4 - 3 = 9$ points, so it has $4$ choices. This gives $13 \cdot 12 \cdot 9 \cdot 4 = 5616$ ordered frames. This is $|\mathrm{PGL}_3(\mathbb{F}_3)|$, as it must be, since each ordered frame goes to each other one by exactly one element of the group (@thm:fprj-frames).
:::

::: solution exr:fprj-orders
1. By @cor:fprj-order, $|\mathrm{PGL}_3(\mathbb{F}_8)| = 8^3 \cdot 63 \cdot 511 = 16482816$, and $8 = 2^3$, so $|\mathrm{P}\Gamma\mathrm{L}_3(\mathbb{F}_8)| = 49448448$. Also $|\mathrm{PGL}_3(\mathbb{F}_9)| = 9^3 \cdot 80 \cdot 728 = 42456960$, and $9 = 3^2$, so $|\mathrm{P}\Gamma\mathrm{L}_3(\mathbb{F}_9)| = 84913920$.
2. For $q = 2, 3, 5, 7$, where $e = 1$. For $q = 4, 8, 9$ the Frobenius map gives a collineation that is not projective.
:::

::: solution exr:fprj-complex
1. Let $f$ be $\sigma$-semilinear. Then $f(e_1x_1 + e_2x_2) = e_1\sigma(x_1) + e_2\sigma(x_2) = \sigma(x)$. If $\sigma = 1$, then $f$ is the identity, which is linear. So $\sigma \ne 1$.
2. An automorphism $\sigma$ fixes $1$, so it fixes each integer and each rational number. If $\sigma$ is continuous, it fixes each real number, since $\mathbb{Q}$ is dense in $\mathbb{R}$. Also $\sigma(i)^2 = \sigma(-1) = -1$, so $\sigma(i) = \pm i$. So $\sigma(a + bi) = a \pm bi$. Both maps are automorphisms.
:::

::: solution exr:fprj-rationals
By @thm:fprj-fundamental a collineation is $\mathbf{P}(f)$ for a $\sigma$-semilinear $f$ with $\sigma \in \operatorname{Aut}(\mathbb{Q})$. An automorphism fixes $1$, so it fixes $n$ and $m/n$, and $\sigma = 1$. So $f$ is linear, and $f(x) = Ax$ with $A \in \mathrm{GL}_3(\mathbb{Q})$. If $A$ and $A'$ give the same collineation, then by part 2 of the theorem $A'x = Axc$ for all $x$, so $A' = cA$. Conversely $cA$ gives the same map as $A$.
:::

::: solution exr:fprj-central-linear
By @thm:fprj-fundamental, $\varphi = \mathbf{P}(f)$ for a $\sigma$-semilinear bijection $f$. The restriction of $f$ to $H$ and the identity of $H$ give the same map on the points of $H$, and $\dim H \ge 2$. By part 2 of the theorem there is $c$ with $f(x) = xc$ for all $x \in H$, and $\sigma(\alpha) = c^{-1}\alpha c$. Let $g(x) = f(x)c^{-1}$. Then $\mathbf{P}(g) = \varphi$, and $g$ is semilinear for $\alpha \mapsto c\sigma(\alpha)c^{-1} = \alpha$ (@ex:fprj-scalar). So $g$ is linear, and $g$ is the identity on $H$.
:::

::: solution exr:fprj-affine-two
1. The plane $\mathbb{F}_2^2$ has $4$ points, so it has $4! = 24$ bijections. The affine maps $x \mapsto Ax + b$ with $A \in \mathrm{GL}_2(\mathbb{F}_2)$ are $6 \cdot 4 = 24$ distinct bijections. So each bijection is affine.
2. A line of $\mathbb{F}_2^3$ is a set of two points, and each set of two points is a line. So each bijection maps lines onto lines. Let $\tau$ exchange two points and fix the other six. A plane of $\mathbb{F}_2^3$ has $4$ points, so the six fixed points are in no plane, and the smallest affine subspace that contains them is $\mathbb{F}_2^3$. An affine map that fixes them is the identity. So $\tau$ is not affine. There are $8 \cdot |\mathrm{GL}_3(\mathbb{F}_2)| = 8 \cdot 168 = 1344$ affine bijections among the $8! = 40320$ bijections.
:::

::: solution exr:fprj-harmonic-small
For $q = 3$ the line has the four points $\infty, 0, 1, 2$. The cross ratio of four distinct points is not $0$, since no factor is $0$, and it is not $1$, by the paragraph on characteristic $2$ in @sec:fprj-von-staudt. So it is $2 = -1$, and each order of the four points is a harmonic quadruple. So all $4! = 24$ bijections keep them. For $q = 5$ we have $2 \ne 0$. By @thm:fprj-von-staudt such a bijection is $\mathbf{P}(f)$, and $f$ is linear since $\operatorname{Aut}(\mathbb{F}_5) = 1$. Conversely each element of $\mathrm{PGL}_2(\mathbb{F}_5)$ keeps the cross ratio. So there are $|\mathrm{PGL}_2(\mathbb{F}_5)| = 5 \cdot 24 = 120$ of the $6! = 720$ bijections. The program finds the same numbers.
:::

::: solution exr:fprj-symplectic
1. The Gram matrix has the blocks $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, so $B$ is nondegenerate, and $B$ is alternating, so it is reflexive. Also $B(x, x) = x_1x_2 - x_2x_1 + x_3x_4 - x_4x_3 = 0$, so $[x] \subseteq [x]^{\perp}$.
2. Let $P = [x]$, and let $L$ be spanned by $x$ and by a vector $y$ of $[x]^{\perp}$. Then $B(x, x) = B(y, y) = B(x, y) = 0$, and $B(y, x) = -B(x, y) = 0$. So $L \subseteq L^{\perp}$. Both have dimension $2$, so $L^{\perp} = L$. The plane $\pi(P)$ is a copy of $\mathbf{P}^2(\mathbb{F}_q)$, so $q + 1$ such lines go through $P$.
3. By @thm:fprj-correlation, $\pi'$ comes from a nondegenerate reflexive form $B$. Each point is absolute, so $B(x, x) = 0$ for all $x$. By part 1 of @thm:fprj-birkhoff-von-neumann, $D$ is a field and $B$ is alternating.
:::

::: solution exr:fprj-seven
1. The form is bilinear, and $\det G = 1 \ne 0$. So it is nondegenerate, and part 1 of @thm:fprj-correlation applies.
2. No. We have $B(e_1, e_2) = G_{12} = 1$ but $B(e_2, e_1) = G_{21} = 0$. So $B$ is not reflexive, and part 4 of @thm:fprj-correlation applies.
3. Eight. We need $x_1^2 + x_1x_2 + x_2^2 + x_3^2 = 0$. Over $\mathbb{F}_7$ we have $x_1^2 + x_1x_2 + x_2^2 = (x_1 - 2x_2)(x_1 - 4x_2)$, since $-6 = 1$ and $8 = 1$. Let $u = x_1 - 2x_2$ and $v = x_1 - 4x_2$. These are new coordinates, and the equation is $uv = -x_3^2$. For $x_3 = 0$ we get the two points with $u = 0$ or $v = 0$. For $x_3 = 1$ we get $v = -u^{-1}$ with $u \ne 0$, that is, six points. The program finds $8$ as well.
:::

::: solution exr:fprj-polarities-two
1. The program finds $28$ polarities.
2. It finds $28$ matrices. By @thm:fprj-correlation each polarity comes from a nondegenerate reflexive form, and the factor $\lambda \in \mathbb{F}_2^{\times}$ is $1$. So the form is unique. The only anti-automorphism of $\mathbb{F}_2$ is the identity. The dimension $3$ is odd, so part 2 of @thm:fprj-birkhoff-von-neumann applies with $\delta = 1$, and $B$ is symmetric. Conversely each symmetric invertible matrix gives a reflexive nondegenerate form and so a polarity. So polarities and matrices correspond one to one.
3. Each polarity has three absolute points on one line. Indeed, $x_i^2 = x_i$ over $\mathbb{F}_2$, and the mixed terms of $B(x, x)$ come in equal pairs, since $G$ is symmetric. So $B(x, x) = \sum_i G_{ii}x_i$. The diagonal $(G_{11}, G_{22}, G_{33})$ is not $0$, since $B$ is not alternating. So the absolute points form a line.
:::

::: solution exr:fprj-lean-map
```lean
import Mathlib

open Projectivization

theorem map_injective_of_equiv {K V W : Type*} [DivisionRing K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (f : V ≃ₗ[K] W) :
    Function.Injective (map (f : V →ₗ[K] W) f.injective) := by
  intro p q h
  induction p using ind with
  | h v hv =>
  induction q using ind with
  | h w hw =>
  rw [map_mk, map_mk, mk_eq_mk_iff] at h
  obtain ⟨a, ha⟩ := h
  rw [mk_eq_mk_iff]
  refine ⟨a, f.injective ?_⟩
  simpa [Units.smul_def] using ha
```

The hypothesis says $f(v) = a \cdot f(w)$ for a unit $a$. Since $f$ is linear and injective, $v = a \cdot w$. The shorter proof is `map_injective _ f.injective`.
:::

::: hint exr:fprj-translations
A conjugate $h t_a h^{-1}$ fixes only $h(\infty)$, so $h$ fixes $\infty$ and has an upper triangular matrix with the diagonal $\alpha$, $\delta$. Compute $h t_a h^{-1} = t_{\alpha a/\delta}$. A map $\mathbf{P}(M)$ is in the image of $\mathrm{SL}_2(F)$ if and only if $\det M$ is a square, since $\det(\lambda M) = \lambda^2\det M$. Over $\mathbb{F}_5$ the squares are $1$ and $4$.
:::

::: hint exr:fprj-quaternion-automorphisms
The centre of $\mathbb{H}$ is $\mathbb{R}$, so $\tau$ maps $\mathbb{R}$ onto itself, and @lem:afg-real-automorphism applies. A quaternion $q$ has $q^2 \in \mathbb{R}$ and $q^2 \le 0$ if and only if its real part is $0$. For two such $u$, $v$ with $u^2 = v^2 = -1$ and $u + v \ne 0$, the element $c = u + v$ has $cu = vc$. First move $\tau(i)$ back to $i$ by such a $c$, or by $c = j$ if $\tau(i) = -i$. Then $\tau(j)$ becomes $j\cos\theta + k\sin\theta$, and $x \mapsto cxc^{-1}$ with $c = \cos(\theta/2) + i\sin(\theta/2)$ maps $j$ to this element. For part 3 use part 3 of @thm:fprj-frames and $[cxc^{-1}] = [cx]$.
:::

::: hint exr:fprj-staudt-two
In characteristic $2$ there are no harmonic quadruples, so the hypothesis holds for each bijection. Compare $9!$ with $|\mathrm{P}\Gamma\mathrm{L}_2(\mathbb{F}_8)| = 3 \cdot 8 \cdot 63$. For part 2 use @prop:fprj-line.
:::

::: hint exr:fprj-polarity-plane
For part 1 use @thm:fprj-correlation and @thm:fprj-birkhoff-von-neumann, and note that $3$ is odd. For part 2 try $\sum_i \bar x_iy_i$. For part 3 try $\alpha \mapsto i\bar\alpha i^{-1}$, and compute its values on $i$ and $j$.
:::
