---
title: Solutions
---

## Check yourself

::: answer chk:redu-opening
1. The product $dQ \wedge dP$ gives $\frac{m_1}{m_{\mathrm{tot}}}$, and $dr \wedge dp$ gives $-\frac{m_1}{m_{\mathrm{tot}}}$. The sum is $0$.
2. The group $\mathbb{R}^3$ has the dimension $3$, so the result is $18 - 6 = 12$.
3. The level has the coordinates $(p_1, q_2, p_2)$, and the restricted form is $dq_2 \wedge dp_2$. The flow changes only $p_1$. So the quotient is the plane of the $(q_2, p_2)$ with $dq_2 \wedge dp_2$.
:::

::: answer chk:redu-quotient
1. The field of the action is $\partial_x$. The forms $dy$ and $f(y)\,dy$ are invariant and vanish on $\partial_x$, so they are basic. The form $dx$ has the value $1$ on $\partial_x$, so it is not.
2. No. The point $0$ does not move. A slice $S$ would give a diffeomorphism from $S^1 \times S$ to an open set with $(t, 0) \mapsto 0$ for all $t$, and this is not injective.
3. In step 1 it is used twice. It shows that $\xi \mapsto \xi_P(x)$ is injective, and it gives $h = e$ in the limit.
:::

::: answer chk:redu-coisotropic
1. No. The set $C$ is the plane of the $(q_2, p_2)$, and the restricted form $dq_2 \wedge dp_2$ has the kernel $0$. The symplectic complement of $TC$ is the plane of the $(q_1, p_1)$, which does not lie in $TC$.
2. The kernel is spanned by $\partial_{q_n}$. So $B = \mathbb{R}^{2n-2}$, the map $\rho$ forgets $q_n$, and $\omega_B = \sum_{i<n} dq_i \wedge dp_i$.
3. The restricted form is $0$, so the kernel is all of $TC$ and $C$ is one leaf. Then $B$ is a point, and $\omega_B = 0$.
:::

::: answer chk:redu-mwm
1. The level is a sphere $S^5$ of dimension $5$, and the reduced space $\mathbb{C}P^2$ has dimension $4$.
2. If $\mu^{-1}(0)$ is nonempty and the action is free on it, then the reduced space is a nonempty manifold. Its dimension $\dim M - 2\dim G$ is not negative.
3. The function $H$ is constant on the level, so the reduced Hamiltonian is constant. Every point is at rest.
:::

::: answer chk:redu-examples
1. For $k = n$ the level is $U(n)$, and the action has one orbit. So the reduced space is a point. For $k > n$ no $k$ vectors in $\mathbb{C}^n$ are orthonormal. The level is empty.
2. The moment map is $0$, as $\mathfrak{g} = 0$. So $(T^*Q)/G$ is symplectomorphic to $T^*(Q/G)$.
3. The two triangles give $1 \le d \le 7$ and $0.5 \le d \le 10.5$. So $d$ fills $[1, 7]$, and the area is $12\pi$. No polygon lies on a line, since only one side is not a whole number.
:::

::: answer chk:redu-stages
1. The stabilizer of $\eta \ne 0$ is a circle. So the dimension is $\dim M - 3 - 1 = \dim M - 4$.
2. The group $G_2$ has to act freely on $\mu_2^{-1}(0)$.
3. The left side is $x'\,dp_x - p_x'\,dx + y'\,dp_y - p_y'\,dy - cb\,(x'\,dy - y'\,dx)$. The coefficient of $dx$ in $dh$ is $0$, so $-p_x' + cb\,y' = 0$. The coefficient of $dp_y$ gives $y' = p_y$. So $p_x' = cb\,p_y$.
:::

::: answer chk:redu-duistermaat-heckman
1. The reduced space at the level $c$ is $\mathbb{C}P^2$ with $\frac c\pi\omega_{\mathrm{FS}}$. Its volume is $\frac{c^2}{\pi^2} \cdot \frac{\pi^2}{2} = \frac{c^2}{2}$, a polynomial of degree $2$.
2. The area is linear in the level, so it is $4$.
3. The area at the level $t$ is $t$, so $-\int_B \beta = 1$. The integral is $-1$.
:::

::: answer chk:redu-cuts
1. The stabilizer of the points with $z_1 = 0$ has three elements. So the angle is $\frac{2\pi}{3}$.
2. Each cut is a closed half of the sphere whose boundary circle became one point. That is a sphere of area $2\pi$. Its moment map has the image $[0, 2\pi]$ or $[-2\pi, 0]$.
3. The step on freeness fails for $w = 0$. The points $(x, 0)$ of the level are kept by $t = \frac12$.
:::

## Exercises

::: solution exr:redu-translation
The field of the action is $\partial_{q_1}$, and $\omega_0(\partial_{q_1}, \cdot) = dp_1$. So $\mu = p_1$. The level $p_1 = c$ has the coordinates $q_1$ and $(q_i, p_i)$ for $i \ge 2$. The restricted form is $\sum_{i \ge 2} dq_i \wedge dp_i$. The group is not compact, but the quotient is seen in coordinates: forget $q_1$. So the reduced space is $\mathbb{R}^{2n-2}$ with $\omega_0$ for each $c$.
:::

::: solution exr:redu-sphere-levels
The image of $\mu$ is $[-2\pi, 2\pi]$. The level is empty for $\lvert c\rvert > 2\pi$, and then the reduced space is empty. For $c = \pm 2\pi$ the level is a pole, which is a fixed point. For $\lvert c\rvert < 2\pi$ the level is one circle, the action on it is free, and the reduced space is a point. This agrees with $\dim M - 2\dim G = 0$.
:::

::: solution exr:redu-poles
The circle moves the base point of a covector as on $S^2$. So a stabilizer of $(q, p)$ is contained in that of $q$, and it is trivial if $q$ is not a pole. Let $q$ be a pole. An angle $t \ne 0$ turns the plane $T_q^*S^2$ by a nontrivial rotation, which fixes only $p = 0$. So exactly the zero covectors at the two poles have a nontrivial stabilizer, namely the whole circle. Since $\mu(q, p) = p(\xi_{S^2}(q))$ is $0$ there, both lie in $\mu^{-1}(0)$.
:::

::: solution exr:redu-stiefel-dimension
The space of the $n \times k$ matrices has the real dimension $2nk$, and $\dim U(k) = k^2$. So the dimension is $2nk - 2k^2 = 2k(n - k)$. For $1 \le k \le n$ it is $0$ exactly if $k = n$. Then the space is one point, the plane $\mathbb{C}^n$ itself.
:::

::: solution exr:redu-two-spheres
A point $(u, v)$ is moved by all $t \ne 0$ unless both $u$ and $v$ are poles. The four pairs of poles are fixed points, with the values $4\pi$, $0$, $0$ and $-4\pi$ of $\mu$. So the action is free on the nonempty levels with $c \ne 0$ and $\lvert c\rvert < 4\pi$.

Let $0 < c < 4\pi$. The reduced space is a compact surface. The rotation of the first factor commutes with the action, so it acts on the reduced space with the Hamiltonian $H_1 = 2\pi h_1$. On the level $H_1 + H_2 = c$ we have $H_2 \le 2\pi$, so $H_1$ fills $[c - 2\pi, 2\pi]$. Over an inner value both $u$ and $v$ are on circles of latitude. The torus $T^2$ acts on the product of the two circles freely and with one orbit. So the points of the reduced space over this value are one free orbit of the first circle, with the period $1$. Over each end one of the two points is a pole, and there is one point. So the last two steps in the proof of @prop:redu-polygon apply, with the period $1$ in place of $2\pi$. The space is a sphere, and its area is the length of the interval, $4\pi - c$. For $c < 0$ apply the map $(u, v) \mapsto (Ru, Rv)$ with a half turn $R$ around a horizontal axis. It keeps the form and changes the sign of $\mu$, so the area is $4\pi - \lvert c\rvert$.
:::

::: solution exr:redu-scaled-fs
The level is the sphere $\lvert z\rvert = r$. The map $f(z) = rz$ from the unit sphere to it is a diffeomorphism that commutes with the circle. So it induces a diffeomorphism from $\mathbb{C}P^n$ to the reduced space. Since $f^*\omega_0 = r^2\omega_0$, the reduced form goes to a form whose pullback to the unit sphere is the restriction of $r^2\omega_0$. This form is $r^2\omega_{\mathrm{FS}}$, because the pullback is injective. A line has the area $\pi$ for $\omega_{\mathrm{FS}}$, so here it has the area $\pi r^2$.
:::

::: solution exr:redu-central-force
Rotate space such that $\eta = \ell e_3$. If $q \times p = \eta$, then $q$ and $p$ are orthogonal to $e_3$. Write $q = r(\cos\varphi\,e_1 + \sin\varphi\,e_2)$ and split $p$ into a part along $q$ and an orthogonal part. The equation gives
$$ p = p_r\,\frac{q}{r} + \frac{\eta \times q}{r^2} . $$
So $(r, \varphi, p_r)$ with $r > 0$ are coordinates on the level. The stabilizer $G_\eta$ consists of the rotations around $e_3$, which act freely by $\varphi \mapsto \varphi + \gamma$. So $(r, p_r)$ are coordinates on the quotient. The unit vector $\eta \times q/(\ell r)$ is the direction in which $\varphi$ grows. So on the level
$$ \lambda = p \cdot dq = p_r\,dr + \ell\,d\varphi , \qquad \omega = -d\lambda = dr \wedge dp_r . $$
The two parts of $p$ are orthogonal, so $\lvert p\rvert^2 = p_r^2 + \ell^2/r^2$. This gives the energy. The term $\ell^2/(2mr^2)$ pushes the body away from the center.
:::

::: solution exr:redu-triangles
By the hypothesis $\pm r_1 \pm r_2 \pm r_3 \ne 0$ for all signs. So @prop:redu-polygon gives a manifold of dimension $6 - 6 = 0$, or the empty set. A triangle with these sides exists. Let $(u_1, u_2, u_3)$ and $(v_1, v_2, v_3)$ be two of them. Then $\lvert u_1\rvert = \lvert v_1\rvert$, $\lvert u_2\rvert = \lvert v_2\rvert$, and from $\lvert u_1 + u_2\rvert = r_3$ we get $u_1 \cdot u_2 = v_1 \cdot v_2$. The vectors $u_1$ and $u_2$ are independent. So the rotation that takes the frame $u_1, u_2, u_1 \times u_2$ to $v_1, v_2, v_1 \times v_2$ exists, and it takes $u_3$ to $v_3$. All triangles are one orbit.
:::

::: solution exr:redu-lagrangian
The group acts freely on $L$, so $L/G$ is a manifold of dimension $\frac12\dim M - \dim G$ by @thm:redu-quotient. This is half of $\dim M//G$. The inclusion induces a smooth injective map $j \colon L/G \to M//G$. If a tangent vector $v$ of $L$ is tangent to an orbit of $G$, then it is tangent to an orbit in $L$, since $L$ is invariant. So $j$ is an immersion. A closed subset of $L/G$ comes from a closed invariant subset of the level, so $j$ is a closed map. Hence $j$ is an embedding. The pullback of $j^*\omega_{\mathrm{red}}$ to $L$ is the restriction of $\omega$, which is $0$. So $j^*\omega_{\mathrm{red}} = 0$, and $L/G$ is Lagrangian.
:::

::: solution exr:redu-torus
We have $T^*T^n = T^n \times \mathbb{R}^n$ with the coordinates $(q, p)$. The translations move $q$, and the moment map is $\mu(q, p) = p$. Each level $\mu = c$ is one torus $T^n \times \{c\}$, on which the group acts freely with one orbit. So each reduced space is one point.
:::

::: solution exr:redu-ellipsoid
The set $C$ is the level $1$ of $H = \pi\lvert z_1\rvert^2/a + \pi\lvert z_2\rvert^2/b$. By @prop:hflw-characteristics its leaves are the orbits of the flow of $H$, which is $(z_1, z_2) \mapsto (e^{-2\pi it/a}z_1, e^{-2\pi it/b}z_2)$. If $z_2 = 0$ or $z_1 = 0$, the leaf is a circle and it is closed. Otherwise the leaf lies in the torus with fixed $\lvert z_1\rvert$ and $\lvert z_2\rvert$. In the angles it is a line of irrational slope $a/b$, so it is dense in the torus (@prop:sie-dense-line). The closure is the torus.

The torus is not one leaf, because a leaf is the image of a line and has measure $0$ in the torus. Take two leaves $l \ne l'$ in it. An open set of $C$ that contains $l$ and is a union of leaves meets the torus in an open nonempty set, so it meets the dense leaf $l'$. Then it contains $l'$. So $l$ and $l'$ have no disjoint neighborhoods in the space of the leaves.
:::

::: solution exr:redu-hopf-class
The field of the action is $\xi(z) = -2\pi iz$, so $\alpha(\xi) = \langle -iz, -iz\rangle = 1$ for $\lvert z\rvert = 1$. A unitary map $u$ satisfies $\langle -iuz, uv\rangle = \langle -iz, v\rangle$, so $\alpha$ is invariant. From $\omega_0(v, w) = \langle iv, w\rangle$ we get $\alpha = -\frac{1}{2\pi}\omega_0(z, \cdot) = -\frac{1}{2\pi}\sum_j (q_j\,dp_j - p_j\,dq_j)$. So $d\alpha = -\frac1\pi\omega_0$ on $S^3$. The restriction of $\omega_0$ is the pullback of $\omega_{\mathrm{FS}}$, so $\beta = -\frac1\pi\omega_{\mathrm{FS}}$. The area of $\mathbb{C}P^1$ is $\pi$, so the integral of $\beta$ is $-1$.
:::

::: solution exr:redu-finite
A finite group is a compact Lie group of dimension $0$. By @thm:redu-quotient $M/\Gamma$ is a manifold of the dimension of $M$, and $\pi$ is a submersion between manifolds of equal dimension, so a local diffeomorphism. The form $\omega$ is invariant and there are no directions of orbits, so it is basic. By @lem:redu-basic-forms $\omega = \pi^*\bar\omega$ for a closed form $\bar\omega$, and it is nondegenerate because $d\pi$ is an isomorphism at each point.

The antipodal map $x \mapsto -x$ of $S^2$ takes $\sigma_u(v, w) = u \cdot (v \times w)$ to $(-u) \cdot (v \times w)$. So it changes the sign of $\sigma$ and is not a symplectomorphism. No other form helps, since the quotient is the real projective plane, which is not orientable.
:::

::: solution exr:redu-equal-sides
A rotation $R \ne I$ keeps a polygon exactly if all sides lie on its axis. So the action is free at all polygons that do not lie on a line. On a line with the unit vector $e$ the sides are $u_j = \varepsilon_je$ with $\varepsilon_j = \pm 1$ and $\sum \varepsilon_j = 0$. There are $6$ choices of the signs. Rotations take $e$ to every unit vector, also to $-e$. So the choices $\varepsilon$ and $-\varepsilon$ give the same orbit, and no others do, since the products $\varepsilon_i\varepsilon_j = u_i \cdot u_j$ are invariant. So there are $3$ points. They are determined by the side that is equal to $u_1$.

- If $u_2 = u_1$, then $d = \lvert u_1 + u_2\rvert = 2$.
- If $u_3 = u_1$ or $u_4 = u_1$, then $u_2 = -u_1$ and $d = 0$.
:::

::: solution exr:redu-monopole
By @prop:redu-magnetic with $Q = S^3$ and the connection form of @exr:redu-hopf-class, the form is $\omega_{\mathrm{can}} - c\,\tau^*\beta = \omega_{\mathrm{can}} + \frac c\pi\tau^*\omega_{\mathrm{FS}}$.

A covector at the level $c$ is $p = p_0 + c\,\alpha$ with $p_0(\xi) = 0$. The covector $\alpha_z$ belongs to the tangent vector $-iz/(2\pi)$, a multiple of $\xi(z)$, with the length $\frac{1}{2\pi}$. So $p_0$ and $\alpha$ are orthogonal, and
$$ \frac12\lvert p\rvert^2 = \frac12\lvert p_0\rvert^2 + \frac{c^2}{8\pi^2} . $$
Give $\mathbb{C}P^1$ the metric for which $d\rho$ is an isometry on the orthogonal complement of $\xi$. Then $\lvert p_0\rvert = \lvert\bar p\rvert$. So the function becomes $\frac12\lvert\bar p\rvert^2$ plus the constant $\frac{c^2}{8\pi^2}$. The motion is that of a charged particle on a sphere in a constant magnetic field.

The form is exact exactly for $c = 0$. For $c = 0$ it is $-d\lambda$. For $c \ne 0$ restrict it to the zero section. There $\omega_{\mathrm{can}}$ is $0$, and the integral of $\frac c\pi\omega_{\mathrm{FS}}$ is $c \ne 0$. By @prop:stk-exact-zero the form is not exact.
:::

::: solution exr:redu-two-cuts
1. Write $z = (z', z_{n+1})$. The action is $t \cdot [z' : z_{n+1}] = [e^{-2\pi it}z' : z_{n+1}]$, by @prop:momt-projective. If $t$ keeps the point, then $e^{-2\pi it}z' = sz'$ and $z_{n+1} = sz_{n+1}$ for a number $s$. For $0 < \mu < \pi$ both $z'$ and $z_{n+1}$ are not $0$, so $s = 1$ and $t = 0$.

2. For the part $\mu \le c$ we use $\mu + \pi\lvert w\rvert^2 = c$ on $\mathbb{C}P^n \times \mathbb{C}$. Only points with $\mu \le c$ occur. They lie in the ball of @prop:darb-ball-in-cpn, where $\mu = \pi\lvert z\rvert^2$. So the level is the sphere $\pi(\lvert z\rvert^2 + \lvert w\rvert^2) = c$ in $\mathbb{C}^{n+1}$ with the usual action. By @exr:redu-scaled-fs the reduced space is $(\mathbb{C}P^n, \frac c\pi\omega_{\mathrm{FS}})$.

   The other cut is covered by two open sets. One is the image of $\{\mu > c\}$, and the other is the cut of the open ball $\{\mu < \pi\}$. They meet in the shell $c < \mu < \pi$. This is @def:redu-blow-up for the embedding $\Psi$ of the ball $B(1)$ and $\pi r^2 = c$. So the cut is the blow-up of $\mathbb{C}P^n$ at $[0 : 1]$ of size $c$.

3. By @exr:darb-volume-cpn the first volume is $\frac{c^n}{\pi^n} \cdot \frac{\pi^n}{n!} = \frac{c^n}{n!}$. The second is $\frac{\pi^n - c^n}{n!}$ by @prop:redu-blow-up-volume. The sum is $\frac{\pi^n}{n!}$, the volume of $\mathbb{C}P^n$. The reason is that each open part keeps its volume and the level has measure $0$.

4. Let $Z = \mu^{-1}(c)$. At a point $(x, 0)$ the tangent space of the level in $M \times \mathbb{C}$ is $T_xZ \oplus \mathbb{C}$, because the derivative of $\lvert w\rvert^2$ is $0$ at $w = 0$. The submanifold is $(Z \times \{0\})/S^1$. So its normal bundle is $(Z \times \mathbb{C})/S^1$. The circle acts on $\mathbb{C}$ by $e^{2\pi it}$ for the cut $\mu \ge c$ and by $e^{-2\pi it}$ for the cut $\mu \le c$. The map $[x, w] \mapsto [x, \bar w]$ takes one bundle to the other, and it is conjugate linear on the fibers.
:::

::: solution exr:redu-sampling
Choose four independent unit vectors, each with a height that is uniform in $[-1, 1]$ and a uniform angle. The product of the four spheres has the volume $\prod_j 4\pi r_j$ for the forms of @ex:momt-so3. If the part $\kappa$ of the samples lies in $\lvert\sum r_ju_j\rvert < \varepsilon$, then
$$ A \approx \frac{\kappa\prod_j 4\pi r_j}{8\pi^2 \cdot \frac{4\pi}{3}\varepsilon^3} . $$

The program uses $10^7$ samples with a fixed seed and $\varepsilon = 0.3$.

```go file=examples/G16/reduction/reduction.go region=sampling
// SampleArea estimates the area of the space of the quadrilaterals
// with the sides l from n random points of the four spheres. It also
// returns the number of the samples whose sum is shorter than eps.
func SampleArea(rng *rand.Rand, l [4]float64, eps float64, n int) (float64, int) {
    hits, volume := 0, 1.0
    for _, r := range l {
        volume *= 4 * math.Pi * r
    }
    for range n {
        var x, y, z float64
        for _, r := range l {
            h, a := 2*rng.Float64()-1, 2*math.Pi*rng.Float64()
            s := r * math.Sqrt(1-h*h)
            x, y, z = x+s*math.Cos(a), y+s*math.Sin(a), z+r*h
        }
        if x*x+y*y+z*z < eps*eps {
            hits++
        }
    }
    ball := 4 * math.Pi / 3 * eps * eps * eps
    share := float64(hits) / float64(n)
    return share * volume / (8 * math.Pi * math.Pi * ball), hits
}
```

It gives $A \approx 12.50$, and @eq:redu-diagonal-range gives $2\pi(3 - 1) = 4\pi \approx 12.57$. The error has two sources. About $4500$ samples count, so the statistical error is near $1.5$ percent. The volume in the ball is not exactly proportional to $\varepsilon^3$, and this error falls with $\varepsilon$. A smaller $\varepsilon$ needs more samples.
:::

::: solution exr:redu-lean-quotient
An alternating form is skew. For $w \in W$ the map $\omega(\cdot, w)$ is $0$ on $W^\omega$, so it gives a linear map on the quotient $W/(W \cap W^\omega)$. This map depends linearly on $w$ and is $0$ for $w \in W^\omega$. So it goes to the quotient in the second place too. If $\omega(v, w) = 0$ for all $w \in W$, then $v \in W^\omega$, so its class is $0$.

```lean
example (V : Type*) [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (alt : ∀ v, B v v = 0)
    (W K : Submodule ℝ V) (hK : ∀ v, v ∈ K ↔ ∀ w ∈ W, B v w = 0) :
    ∃ C : (W ⧸ K.comap W.subtype) →ₗ[ℝ]
          (W ⧸ K.comap W.subtype) →ₗ[ℝ] ℝ,
      (∀ v w : W, C (Submodule.Quotient.mk v)
          (Submodule.Quotient.mk w) = B v w) ∧
      ∀ x, (∀ y, C x y = 0) → x = 0 := by
  have skew : ∀ v w, B v w = -B w v := by
    intro v w
    have h := alt (v + w)
    simp only [map_add, LinearMap.add_apply, alt] at h
    linarith
  -- the restriction of the form to W, first argument on the quotient
  let R : W →ₗ[ℝ] W →ₗ[ℝ] ℝ := B.domRestrict₁₂ W W
  let C₁ : (W ⧸ K.comap W.subtype) →ₗ[ℝ] W →ₗ[ℝ] ℝ :=
    (K.comap W.subtype).liftQ R (by
      intro v hv
      ext w
      exact (hK v).1 hv w w.2)
  let C₂ : (W ⧸ K.comap W.subtype) →ₗ[ℝ]
      (W ⧸ K.comap W.subtype) →ₗ[ℝ] ℝ :=
    (K.comap W.subtype).liftQ C₁.flip (by
      intro w hw
      apply LinearMap.ext
      intro x
      obtain ⟨v, rfl⟩ := Submodule.Quotient.mk_surjective _ x
      change B v w = 0
      rw [skew, (hK w).1 hw v v.2, neg_zero])
  refine ⟨C₂.flip, fun v w => rfl, ?_⟩
  intro x hx
  obtain ⟨v, rfl⟩ := Submodule.Quotient.mk_surjective _ x
  rw [Submodule.Quotient.mk_eq_zero]
  exact (hK v).2 fun w hw =>
    hx (Submodule.Quotient.mk ⟨w, hw⟩)
```
:::
