---
title: The classical map
---

The types of this chapter have names from topology. This section shows the spaces behind the names: the map of Hopf from the $3$-sphere to the $2$-sphere, its fibers, and how they link. No theorem of this volume is about topological spheres, and no proof in it rests on facts about spaces. The topology here explains the names and the pictures, and it gives results to compare.

## The map and its fibers

Let $S^3 := \{(z, w) \in \mathbb{C}^2 : |z|^2 + |w|^2 = 1\}$ and $S^2 := \{(c, t) \in \mathbb{C} \times \mathbb{R} : |c|^2 + t^2 = 1\}$. Put
$$ h(z, w) := \bigl(2 z \bar w, \ |z|^2 - |w|^2\bigr) . $$
For all $z, w \in \mathbb{C}$ the identity
$$ |2 z \bar w|^2 + \bigl(|z|^2 - |w|^2\bigr)^2 = \bigl(|z|^2 + |w|^2\bigr)^2 $$ {#eq:hfib-hopf-identity}
holds, since both sides expand to $|z|^4 + 2|z|^2|w|^2 + |w|^4$. So $h$ sends $S^3$ to $S^2$. This continuous map $h : S^3 \to S^2$ is the Hopf map of Volume G4 in words. Hopf studied it in 1931 [@hopf1931].

For $|\lambda| = 1$ we have $h(\lambda z, \lambda w) = h(z, w)$, since $\lambda \bar\lambda = 1$. Conversely, let $h(z, w) = h(z', w')$ on $S^3$. The second entries and $|z|^2 + |w|^2 = 1$ give $|z| = |z'|$ and $|w| = |w'|$. If $z \ne 0$, put $\lambda := z'/z$, so $|\lambda| = 1$. From $z \bar w = z' \bar w'$ we get $\bar w' = \bar w / \lambda = \bar\lambda \bar w$, so $w' = \lambda w$. If $z = 0$, then $z' = 0$, $|w| = |w'| = 1$, and $\lambda := w'/w$ works. So each fiber $h^{-1}(c, t)$ is a circle $\{(\lambda z, \lambda w) : |\lambda| = 1\}$. In this sense $h$ is a family of circles over $S^2$ with total space $S^3$, the shape of @thm:hfib-hopf. The fiber over $(0, 1)$ is the circle of points $(\lambda, 0)$.

## Linking

Two disjoint closed curves in $\mathbb{R}^3$ have a linking number: the signed number of times one curve winds around the other. One formula for it is the double integral of Gauss over the two curves. This is the linking number of Volume G9 in words. To see fibers of $h$ in $\mathbb{R}^3$, remove the point $(0, i)$ from $S^3$ and use the stereographic projection
$$ (z, w) \mapsto \frac{(\operatorname{Re} z, \ \operatorname{Im} z, \ \operatorname{Re} w)}{1 - \operatorname{Im} w} . $$
The fiber over $(0, 1)$ becomes the unit circle in the plane of the first two coordinates. The fiber over $(1, 0)$ becomes a circle through that plane, once inside and once outside the unit circle. The two circles link once, as in @fig:hfib-linking. Each two fibers of $h$ that avoid the removed point link once in this sense, and Hopf used the linking to show that $h$ is not homotopic to a constant map.

::: figure fig:hfib-linking {fig=f11-hfib-linking width=0.8}
Two fibers of the map of Hopf under the stereographic projection. The fiber over $(0, 1)$ is the unit circle in the horizontal plane. The fiber over $(1, 0)$ is a tilted circle that passes once through the disk of the first circle. Their linking number is $1$.
:::

The program below computes the sum of Gauss for polygons with $400$ points on the two fibers over $(0, 1)$ and $(1, 0)$. On our test machine it gives $1.000049495$. With one fiber reversed it gives a value near $-1$, and for the other pair in the test a value within $0.001$ of $1$. Two fibers that lie close together need more points. Like the other finite models in this chapter, this computation shows an example and proves no theorem, neither of type theory nor of topology.

```go file=examples/F11/coverings/coverings.go region=hopf
// Fibre returns m points of the fiber of h over (c, t), the points (e^(is) z, e^(is) w) for s = 2 pi j / m, sent to
// R^3 by the stereographic projection from the point (0, i) of the 3-sphere.
func Fibre(c complex128, t float64, m int) [][3]float64 {
    z, w := FibrePoint(c, t)
    out := make([][3]float64, m)
    for j := range m {
        l := cmplx.Exp(complex(0, 2*math.Pi*float64(j)/float64(m)))
        a, b := l*z, l*w
        d := 1 - imag(b)
        out[j] = [3]float64{real(a) / d, imag(a) / d, real(b) / d}
    }
    return out
}

// Linking returns the double sum of Gauss for two closed polygons p and q in R^3, with the midpoints and the edge
// vectors of the polygons. For the fibers in the test the error falls by a factor of about 4 when the number of
// points doubles.
func Linking(p, q [][3]float64) float64 {
    sum := 0.0
    for i := range p {
        a0, a1 := p[i], p[(i+1)%len(p)]
        for j := range q {
            b0, b1 := q[j], q[(j+1)%len(q)]
            var r, da, db [3]float64
            for k := range 3 {
                r[k] = (a0[k]+a1[k])/2 - (b0[k]+b1[k])/2
                da[k] = a1[k] - a0[k]
                db[k] = b1[k] - b0[k]
            }
            cross := [3]float64{da[1]*db[2] - da[2]*db[1], da[2]*db[0] - da[0]*db[2], da[0]*db[1] - da[1]*db[0]}
            n := math.Sqrt(r[0]*r[0] + r[1]*r[1] + r[2]*r[2])
            sum += (r[0]*cross[0] + r[1]*cross[1] + r[2]*cross[2]) / (n * n * n)
        }
    }
    return sum / (4 * math.Pi)
}
```

## The Hopf invariant

Volume G5 gives a second proof that $h$ is not homotopic to a constant map. It writes the map as $h(z_1, z_2) = [z_1 : z_2]$ with values in $\mathbb{C}P^1$, which is homeomorphic to $S^2$. For a map $f : S^3 \to S^2$, the Hopf invariant $H(f)$ of @def:cup-hopf-invariant is an integer, defined up to sign, read off from the cup product in the cohomology of the cofiber $C_f$. By part 2 of @prop:cw-projective, $\mathbb{C}P^2$ is $\mathbb{C}P^1$ with one $4$-cell attached along $h$. So @thm:cup-hopf-map shows that $C_h$ is $\mathbb{C}P^2$ and $H(h) = \pm 1$, and so $h$ is not nullhomotopic. Classically $\pi_3(S^2) \cong \mathbb{Z}$ with the class of $h$ as a generator, and the long exact sequence of the fiber bundle $S^1 \to S^3 \to S^2$ gives $\pi_2(S^2) \cong \mathbb{Z}$ [@hatcher2002, Section 4.2]. Our @cor:hfib-sphere-groups is the same computation for types.

## Two more fibrations

The construction of @sec:hfib-hopf-construction needs an H-space. The $3$-sphere carries one in topology, from the product of unit quaternions. Buchholtz and Rijke build this H-space on the type $S^3$ by a Cayley-Dickson construction, and get a family of $3$-spheres over $S^4$ with total space $S^7$ [@buchholtzrijke2018]. Buchholtz and Rijke also define the real projective spaces as types, together with a family over $\mathbb{R}P^n$ of sets with two elements whose total space is $S^n$ [@buchholtzrijke2017]. We state these results and do not prove them in this volume.

## Coverings, compared

The classical classification @thm:covr-classification needs a space that is path-connected, locally path-connected and semilocally simply connected. It then matches connected coverings, up to isomorphism, with conjugacy classes of subgroups of $\pi_1(X, x_0)$. @thm:hfib-coverings needs only a pointed $0$-connected type, and it matches all coverings with sets with an action of $\pi_1$. By @ex:hfib-transitive, the connected coverings are those with a transitive action, and the stabilizers of transitive actions give the subgroups. The local conditions disappear because a type has no topology beyond its paths. Mimram and Oleon formalize this correspondence of Galois in type theory [@mimramoleon2026].

## What comes next

We now know $\pi_1(S^1)$ and $\pi_2(S^2)$, and we have reduced $\pi_k(S^2)$ to $\pi_k(S^3)$ for $k \ge 3$. Chapter 10 proves the theorem of Freudenthal, which connects the groups of all spheres. It gives $\pi_n(S^n) \cong \mathbb{Z}$ for each $n \ge 1$, and with @cor:hfib-sphere-groups it gives $\pi_3(S^2) \cong \mathbb{Z}$.

::: check chk:hfib-classical

1. Which points $(z, w)$ of $S^3$ lie over $(0, -1)$?
2. Why is the value $1.000049495$ not a proof that the two fibers link once?
3. Which hypothesis of @thm:covr-classification has no counterpart in @thm:hfib-coverings?
:::
