---
title: Classes of ideals
---

The ideal $\mathfrak{q}$ of @sec:idfn-opening has no generator, but its cube has one. In this section a group records such facts for all ideals of $K$ at once.

## The class group

Two nonzero fractional ideals $\mathfrak{a}$ and $\mathfrak{b}$ of $\mathcal{O}_K$ are in the same class, $\mathfrak{a} \sim \mathfrak{b}$, when $\mathfrak{a} = \lambda\mathfrak{b}$ for some nonzero $\lambda \in K$. The classes are the elements of the [[ideal-class-group]] $\operatorname{Cl}(\mathcal{O}_K)$ of A7, @def:dede-class-group. We write it $\operatorname{Cl}(K)$. Its product is $[\mathfrak{a}][\mathfrak{b}] = [\mathfrak{a}\mathfrak{b}]$, and its identity is the class of the principal ideals. Every class contains an ideal of $\mathcal{O}_K$, because $m\mathfrak{a} \subseteq \mathcal{O}_K$ for some positive integer $m$.

::: proposition prop:idfn-exact (Units, elements, ideals, classes)
Let $\mathcal{I}_K$ be the group of nonzero fractional ideals of $\mathcal{O}_K$. The sequence of groups
$$ 1 \to \mathcal{O}_K^\times \to K^\times \to \mathcal{I}_K \to \operatorname{Cl}(K) \to 1 $$ {#eq:idfn-exact}
is exact, where the maps are the inclusion, $\alpha \mapsto \alpha\mathcal{O}_K$ and $\mathfrak{a} \mapsto [\mathfrak{a}]$.
:::

::: proof
We must show that each kernel is the image of the map before it. This holds at $\mathcal{O}_K^\times$, since the inclusion is injective. At $K^\times$, $\alpha\mathcal{O}_K = \mathcal{O}_K$ holds exactly when $\alpha$ and $\alpha^{-1}$ are in $\mathcal{O}_K$. At $\mathcal{I}_K$, the kernel of the last map consists of the principal fractional ideals by the definition of $\operatorname{Cl}(K)$, and the last map is surjective.
:::

So the step from numbers to ideals loses the units, and it gains the classes. A number is known from its ideal up to a unit. An ideal comes from a number exactly when its class is $1$. The two ends of @eq:idfn-exact are the two obstacles of @sec:idfn-dedekind.

::: lemma lem:idfn-power-principal (When a power is principal)
Let $\mathfrak{a}$ be a nonzero fractional ideal and let $\mathfrak{a}^m$ be principal, $m \geq 1$. Then the order of $[\mathfrak{a}]$ is finite and divides $m$. If $\operatorname{Cl}(K)$ is finite and its order is prime to $m$, then $\mathfrak{a}$ is principal.
:::

::: proof
We have $[\mathfrak{a}]^m = 1$, so the order $e$ of $[\mathfrak{a}]$ divides $m$. In a finite group $e$ also divides the order of the group. If this order is prime to $m$, then $e = 1$.
:::

This is the step that the wrong proof missed. In $\mathbb{Z}[\sqrt{-5}]$ the class group has order $2$ (A7, @prop:dede-class-z-sqrt-5), and $2$ is prime to $3$. So there an ideal with a principal cube is principal, and the proof for $y^2 + 5 = x^3$ can be repaired.

## Which ideals are principal

By @prop:idfn-norm-principal a generator of $\mathfrak{a}$ is an element of $\mathfrak{a}$ of norm $\pm\operatorname{N}\mathfrak{a}$. In an imaginary quadratic field only finitely many elements have a given norm, so a search decides the question.

::: algorithm alg:idfn-generator (A generator of an ideal, imaginary quadratic case)
Input: a nonzero ideal $\mathfrak{a}$ of $\mathcal{O}_K = \mathbb{Z}[\omega]$ in Hermite normal form, where $\omega^2 = t\omega - m$ and $t^2 < 4m$. Output: a generator of $\mathfrak{a}$, or the answer that there is none.

```go file=examples/T2/ideals/ideals.go region=principal
// Generator looks for a generator of a in the ring Z[w] of integers of an
// imaginary quadratic field, where w^2 = t*w - m. The norm of u + vw is
// u^2 + tuv + mv^2, and 4 times it is (2u + tv)^2 + (4m - t^2)v^2.
func (r Ring) Generator(a Ideal) (Elem, bool) {
    m, t := r.F[0], -r.F[1]
    size := a.Norm()
    for v := int64(0); (4*m-t*t)*v*v <= 4*size; v++ {
        s := isqrt(4*size - (4*m-t*t)*v*v)
        for _, w := range []int64{s, -s} { // the candidates for 2u + tv
            g := Elem{(w - t*v) / 2, v}
            if g[0]*g[0]+t*g[0]*v+m*v*v == size && a.Has(g) {
                return g, true
            }
        }
    }
    return nil, false
}
```
:::

For $4$ times the norm of $u + v\omega$ we have $4(u^2 + tuv + mv^2) = (2u + tv)^2 + (4m - t^2)v^2$. So $v$ is bounded, and each $v \geq 0$ leaves at most two candidates. The program skips $v < 0$, because $-\alpha$ generates the same ideal as $\alpha$. When $4\operatorname{N}\mathfrak{a} - (4m - t^2)v^2$ is not a square, the candidate has a wrong norm, and the test rejects it.

The search also compares classes, by the next lemma. The conjugation of a quadratic field sends an ideal $\mathfrak{b}$ to an ideal $\mathfrak{b}'$ of the same norm.

::: lemma lem:idfn-conjugate (An ideal times its conjugate)
Let $K$ be a quadratic field and $\mathfrak{b}$ a nonzero ideal of $\mathcal{O}_K$. Then $\mathfrak{b}\mathfrak{b}' = (\operatorname{N}\mathfrak{b})$. So $[\mathfrak{b}'] = [\mathfrak{b}]^{-1}$, and $\mathfrak{a} \sim \mathfrak{b}$ exactly when $\mathfrak{a}\mathfrak{b}'$ is principal.
:::

::: proof
Let $N = \operatorname{N}\mathfrak{b}$. For $x \in \mathfrak{b}$ we have $x\mathcal{O}_K \subseteq \mathfrak{b}$, so $N$ divides $\operatorname{N}(x) = xx'$. Let $x, y \in \mathfrak{b}$. Then $N$ also divides $xy' + x'y = \operatorname{N}(x + y) - \operatorname{N}(x) - \operatorname{N}(y)$. So $xy'/N$ is a root of the monic polynomial
$$ T^2 - \frac{xy' + x'y}{N}\,T + \frac{\operatorname{N}(x)}{N} \cdot \frac{\operatorname{N}(y)}{N} $$
with coefficients in $\mathbb{Z}$, and it lies in $\mathcal{O}_K$. The products $xy'$ generate $\mathfrak{b}\mathfrak{b}'$, so $\mathfrak{b}\mathfrak{b}' \subseteq N\mathcal{O}_K$. Both ideals have norm $N^2$, so they are equal.
:::

## Small ideals in each class

::: proposition prop:idfn-class-bound (Small ideals in an imaginary quadratic field)
Let $K$ be an imaginary quadratic field with discriminant $d_K$. Every class of $\operatorname{Cl}(K)$ contains an ideal $\mathfrak{b}$ of $\mathcal{O}_K$ with $\operatorname{N}\mathfrak{b} \leq \sqrt{\lvert d_K \rvert/3}$. So $\operatorname{Cl}(K)$ is finite.
:::

::: proof
Fix an embedding of $K$ into $\mathbb{C}$. Then $\mathcal{O}_K$ is a lattice with the basis $1, \omega$. Its area is the imaginary part of $\omega$, up to sign, and this is $\sqrt{\lvert d_K \rvert}/2$ in both cases of @ex:nfld-quadratic. Given a class, choose an ideal $\mathfrak{a}$ of $\mathcal{O}_K$ in the inverse class. It is a lattice of area $\operatorname{N}\mathfrak{a} \cdot \sqrt{\lvert d_K \rvert}/2$. By A7, @lem:dede-short-vector, it contains $\alpha \neq 0$ with
$$ \operatorname{N}(\alpha) = \lvert \alpha \rvert^2 \leq \frac{2}{\sqrt 3} \cdot \operatorname{N}\mathfrak{a} \cdot \frac{\sqrt{\lvert d_K \rvert}}{2} = \operatorname{N}\mathfrak{a}\,\sqrt{\lvert d_K \rvert/3} . $$
Since $\alpha \in \mathfrak{a}$, the ideal $\mathfrak{b} = \alpha\mathfrak{a}^{-1}$ is contained in $\mathcal{O}_K$. It is in the given class, and $\operatorname{N}\mathfrak{b} = \operatorname{N}(\alpha)/\operatorname{N}\mathfrak{a}$ has the bound. There are finitely many such ideals by @prop:idfn-finite.
:::

Chapter 6 proves with the geometry of numbers that $\operatorname{Cl}(K)$ is finite for every number field $K$.

::: proposition prop:idfn-class-26 (The classes for $-26$ and $-13$)
1. The group $\operatorname{Cl}(\mathbb{Q}(\sqrt{-26}))$ is cyclic of order $6$. The class of $\mathfrak{q} = (3, 1 + \sqrt{-26})$ has order $3$, and the class of $\mathfrak{t} = (2, \sqrt{-26})$ has order $2$. The classes $c$ with $c^3 = 1$ are $1$, $[\mathfrak{q}]$ and $[\mathfrak{q}'] = [\mathfrak{q}]^{-1}$.
2. The group $\operatorname{Cl}(\mathbb{Q}(\sqrt{-13}))$ has order $2$.
:::

::: proof
1. Here $d_K = -104$, and $\sqrt{104/3} < 6$. So the ideals of norm at most $5$ represent all classes. By @prop:idfn-quadratic-ideals they come from $a \mid b^2 + 26$ and $ac^2 \leq 5$. For $a = 1, \dots, 5$ the values of $b$ are $0$; $0$; $1, 2$; none; $2, 3$. With $c = 2$ we get only $(2)$, which is principal. This leaves $(1)$, $\mathfrak{t}$, $\mathfrak{q}$, $\mathfrak{q}'$ and two ideals of norm $5$, so there are at most $6$ classes. By @sec:idfn-opening, $\mathfrak{q}$ is not principal and $\mathfrak{q}^3$ is, so $[\mathfrak{q}]$ has order $3$. By A7, @prop:dede-quadratic-primes, $\mathfrak{t}^2 = (2)$, and $\mathfrak{t}$ is not principal, since $a^2 + 26b^2 = 2$ has no solution. So $[\mathfrak{t}]$ has order $2$. The order of the group is divisible by $6$ and at most $6$. An abelian group of order $6$ is cyclic, and it has exactly three elements with $c^3 = 1$. The last equation is @lem:idfn-conjugate.
2. Here $d_K = -52$, and $\sqrt{52/3} < 5$. The condition $a \mid b^2 + 13$ has the solutions $b = 0$ for $a = 1$, $b = 1$ for $a = 2$, and none for $a = 3$ and $a = 4$. So every class is the class of $(1)$, $(2)$ or $(2, 1 + \sqrt{-13})$. The last ideal is not principal, since $a^2 + 13b^2 = 2$ has no solution.
:::

For $\mathbb{Q}(\sqrt{-5})$ @fig:idfn-classes sorts the ideals of norm at most $50$ into the two classes. Up to this norm, no number is a norm in both classes. Chapter 8 explains this with quadratic forms.

::: figure fig:idfn-classes {fig=t2-idfn-classes width=1.0}
The $73$ ideals of $\mathbb{Z}[\sqrt{-5}]$ with norm at most $50$, one dot for each. The $36$ principal ideals are above the line, and the $37$ ideals in the class of $\mathfrak{p}_2$ are below it.
:::

::: check chk:idfn-classes
1. Find the class of $\mathfrak{q}\mathfrak{t}$ in $\operatorname{Cl}(\mathbb{Q}(\sqrt{-26}))$ and its order.
2. Is the ideal $\mathfrak{p}_3\mathfrak{p}_7 = (3, 1 + \sqrt{-5})(7, 3 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$ principal? Use only the order of the class group.
3. Use @alg:idfn-generator by hand to show that $(2, \sqrt{-26})$ is not principal.
:::
