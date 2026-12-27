---
title: The theorem and what stays possible
---

This section states the theorem and its first consequences. Then it shows two maps that look like counterexamples and tells what each of them breaks.

## Symplectic embeddings

::: definition def:nsqz-embedding (Symplectic embedding) {lean="none: Mathlib has no symplectic manifolds"}
Let $U \subseteq \mathbb{R}^{2n}$ be open and let $(M, \omega)$ be a symplectic manifold of the same dimension $2n$. A **symplectic embedding** of $U$ in $M$ is a smooth injective map $\varphi \colon U \to M$ with $\varphi^*\omega = \omega_0$.
:::

Smooth and injective is enough here. Since $\varphi^*\omega = \omega_0$, each derivative $d\varphi_x$ is injective, and so it is bijective. By @thm:inverse-function the map $\varphi$ is open, and its inverse on $\varphi(U)$ is smooth. So $\varphi$ is a [[symplectomorphism]] from $U$ to the open set $\varphi(U)$. The map need not extend to the closure of $U$.

The ball $B^{2n}(r) = \{ |z| < r \}$ and the cylinder $Z(R) = \{ |z_1| < R \}$ are open, as in Chapter 1.

::: theorem thm:nsqz-gromov (Gromov's non-squeezing theorem) {lean="none: Mathlib has no symplectic embeddings, and the proof uses degrees of maps of spheres"}
Let $n \ge 1$ and $r, R > 0$. If there is a symplectic embedding of the ball $B^{2n}(r)$ in the cylinder $Z(R) \subset \mathbb{R}^{2n}$, then $r \le R$.
:::

::: proof
@sec:nsqz-periodic-orbits derives the theorem from the existence of a fast orbit (@prop:nsqz-periodic-implies). @sec:nsqz-loops to @sec:nsqz-limit prove that this orbit exists (@thm:nsqz-periodic). @sec:nsqz-curves gives another proof, which rests on a stated theorem on holomorphic spheres.
:::

This is the **non-squeezing theorem**. The bound is sharp, since $B^{2n}(R) \subseteq Z(R)$. For $n = 1$ the cylinder $Z(R)$ is the disc of radius $R$, and the theorem says that a map that keeps area does not put a disc into a smaller one. This follows from $\pi r^2 = \operatorname{area}(\varphi(B^2(r))) \le \pi R^2$. For $n \ge 2$ the cylinder has an infinite volume, and the theorem says something that the volume does not see.

## Shadows

The *shadow* of a set in $\mathbb{R}^{2n}$ is its image under the projection to the plane of $(q_1, p_1)$.

::: corollary cor:nsqz-shadow (The shadow of a ball) {lean="none: follows from the non-squeezing theorem, which this library has not stated yet"}
Let $\varphi \colon B^{2n}(r) \to \mathbb{R}^{2n}$ be a symplectic embedding. Then the shadow of $\varphi(B^{2n}(r))$ lies in no disc with an area less than $\pi r^2$.
:::

::: proof
Suppose that the shadow lies in a disc with the center $c$ and a radius $s < r$. Take $s'$ with $s < s' < r$. The translation by $-c$ in the plane of $(q_1, p_1)$ is symplectic. After it the shadow lies in the open disc $|z_1| < s'$. So we have a symplectic embedding of $B^{2n}(r)$ in $Z(s')$, and $s' < r$. This contradicts @thm:nsqz-gromov.
:::

So at each time the cloud of @sec:nsqz-opening has a shadow that does not fit into a disc of a radius less than $1$. The corollary speaks of discs and not of the area of the shadow. A long snake could have a small area and still fit into no small disc. In fact this does not happen. *Stated*: the area of the shadow is at least $\pi r^2$ for each symplectic embedding, and this is a reformulation of Gromov's theorem [@abbondandolo2013]. The step from the corollary to this statement uses an embedding of the shadow in the plane. It keeps area and puts a shadow of small area into a small disc. The shadow can have holes, so this embedding need not extend to the plane.

One can ask the same for the projection to the space of $(z_1, \dots, z_k)$ with $1 < k < n$ and its volume of dimension $2k$. For linear symplectic maps the volume of the shadow is at least that of the ball $B^{2k}(r)$. For general embeddings it can be as small as we like. Both facts are in the same paper, and we do not use them.

::: example ex:nsqz-shear (A long thin shadow)
Let $V(q_1, q_2)$ be a smooth function on $\mathbb{R}^2$. The shear
$$ \varphi(q_1, p_1, q_2, p_2) = \Bigl(q_1,\ p_1 + \frac{\partial V}{\partial q_1},\ q_2,\ p_2 + \frac{\partial V}{\partial q_2}\Bigr) $$ {#eq:nsqz-shear}
is the flow of $-V$ at the time $1$, so it is symplectic. Take $V = aq_1q_2 + \frac43q_1^3$. The new $p_1$ is $p_1 + aq_2 + 4q_1^2$. For a fixed $q_1$ with $|q_1| < 1$ the number $p_1 + aq_2$ runs over the interval of all $x$ with $x^2 < (1 + a^2)(1 - q_1^2)$. So the shadow of $B^4(1)$ is the set
$$ \bigl\{ (q_1, y) : |q_1| < 1,\ |y - 4q_1^2| < \sqrt{(1 + a^2)(1 - q_1^2)} \bigr\} , $$ {#eq:nsqz-shear-shadow}
and its area is $\pi\sqrt{1 + a^2}$. For $a = 0$ the shadow is a bent strip from the height $-1$ to more than $4$, and near $q_1 = .9$ a segment shorter than $\frac1{10}$ crosses it from edge to edge. Its area is $\pi$.

For each $V$ the shadow of the ball under @eq:nsqz-shear has at least the area $\pi$. The points of the ball with a fixed $q_1$ and $q_2 = 0$ give an interval of the length $2\sqrt{1 - q_1^2}$ in the shadow, and the integral of these lengths is $\pi$. This argument needs no theorem, but it uses the special form of the map.
:::

The program below finds the area of such a shadow, slice by slice, for a given function $\partial V/\partial q_1$. The test compares it with $\pi\sqrt{1 + a^2}$.

```go file=examples/G16/squeezing/squeezing.go region=shadow
// ShadowArea returns the area of the shadow on the (q1, p1) plane of the
// image of the unit ball of R^4 under p1 -> p1 + g(q1, q2).
func ShadowArea(g func(q1, q2 float64) float64, steps int) float64 {
    area, d := 0.0, 2/float64(steps)
    for i := 0; i < steps; i++ {
        q1 := -1 + (float64(i)+0.5)*d
        r := math.Sqrt(1 - q1*q1)
        lo, hi := math.Inf(1), math.Inf(-1)
        for j := 0; j <= steps; j++ {
            a := math.Pi * float64(j) / float64(steps)
            c := g(q1, r*math.Cos(a)) // the slice is an interval
            lo = min(lo, c-r*math.Sin(a))
            hi = max(hi, c+r*math.Sin(a))
        }
        area += (hi - lo) * d
    }
    return area
}
```

::: corollary cor:nsqz-cylinders (Cylinders of different radii) {lean="none: follows from the non-squeezing theorem, which this library has not stated yet"}
If $r \ne R$, then there is no symplectomorphism from $Z(r)$ to $Z(R)$.
:::

::: proof
Let $R < r$; in the other case we take the inverse map. A symplectomorphism $\varphi \colon Z(r) \to Z(R)$ would restrict to a symplectic embedding of $B^{2n}(r) \subseteq Z(r)$ in $Z(R)$, against @thm:nsqz-gromov.
:::

For $n \ge 2$ the linear map $(z_1, z_2, \dots) \mapsto (cz_1, c^{-1}z_2, \dots)$ with $c = R/r$ sends $Z(r)$ onto $Z(R)$ and keeps the volume. So the two cylinders are the same for the geometry of volume and different for symplectic geometry.

## Two ways around the theorem

::: proposition prop:nsqz-flexible (Maps that squeeze) {lean="none: planned for the Lean file of this chapter"}
Let $n \ge 2$, $r > 0$ and $\varepsilon > 0$.

1. There is a linear map of $\mathbb{R}^{2n}$ with the determinant $1$ that sends $B^{2n}(r)$ into $Z(\varepsilon)$.
2. There is a linear symplectic map that sends $B^{2n}(r)$ into the cylinder $\{ q_1^2 + q_2^2 < \varepsilon^2 \}$.
:::

::: proof
Let $c = \varepsilon/r$. For part 1 multiply $q_1$ and $p_1$ by $c$, and $q_2$ and $p_2$ by $1/c$, and keep the other coordinates. The determinant is $c^2c^{-2} = 1$, and $|z_1| < r$ becomes $|cz_1| < \varepsilon$.

For part 2 take $(q, p) \mapsto (cq, p/c)$ in all coordinates. Each term $dq_j \wedge dp_j$ is multiplied by $c \cdot c^{-1} = 1$, so the map is symplectic. A point of the ball has $q_1^2 + q_2^2 < r^2$, and its image has $q_1^2 + q_2^2 < c^2r^2 = \varepsilon^2$.
:::

In part 1 the map is not symplectic if $c \ne 1$, since $dq_1 \wedge dp_1$ is multiplied by $c^2$. The theorem is a theorem on $\omega_0$ and not on the volume. In part 2 the map is symplectic, but the cylinder is another one. Both cylinders in @fig:nsqz-cylinders have the form *disc times plane*. In (a) the disc lies in the plane of $(q_1, p_1)$, on which $\omega_0$ is the area form. In (b) it lies in the plane of $(q_1, q_2)$, on which $\omega_0$ is $0$. No linear map that keeps $\omega_0$ moves one of these planes to the other.

::: figure fig:nsqz-cylinders {fig=g16-nsqz-cylinders width=0.95}
Shadows of the ball $B^4(1)$, blue, and of its images under symplectic maps, orange. (a) The plane of $(q_1, p_1)$. A linear map gives an ellipse with the area $\pi$, and none gives less. (b) The plane of $(q_1, q_2)$. The map $(q, p) \mapsto (cq, p/c)$ with $c = \frac14$ gives a disc of the radius $\frac14$.
:::

For $c = \frac1{10}$ the second map is $(q, p) \mapsto (\frac1{10}q, 10p)$. It sends $B^4(1)$ into $\{ q_1^2 + q_2^2 < \frac1{100} \}$. So we can know both *positions* well at the same time, if we give up the momenta. We cannot know the position and the momentum *of the same particle* well.

::: pitfall
This sounds like the uncertainty relation of quantum mechanics, and it is not the same statement. The theorem speaks of a set of classical states and of its shadow. It has no wave function and no constant of nature, and the number $\pi r^2$ comes from the cloud that we start with. The volume on quantum information treats the uncertainty relation.
:::

::: check chk:nsqz-theorem
1. Does a symplectic embedding of $E(3, 7)$ in $Z(1)$ exist?
2. For which $a$ and $b$ does the linear map $(q_1, p_1, q_2, p_2) \mapsto (aq_1, bp_1, q_2/a, p_2/b)$ keep the volume, and for which does it keep $\omega_0$?
3. A square has the side $1.4$, and another one has the side $1.9$. Which of them does @cor:nsqz-shadow exclude as the shadow of a symplectic image of $B^4(1)$?
4. Find a symplectic linear map that sends $B^4(5)$ into $\{ q_1^2 + p_2^2 < 1 \}$.
:::
