---
title: The affine Weyl group
---

For an untwisted affine matrix, $W$ is a finite Weyl group together with a lattice of translations. On the weights of $\langle \lambda, K \rangle = 1$ it acts by affine maps, and exactly one element takes a given alcove to any other.

In this section $A$ is an indecomposable affine matrix of type $X_\ell^{(1)}$, with the notation of Section 4.7 and the normalized form. Its Weyl group $W$ is the **affine Weyl group** of type $X_\ell$. We have $a_0 = a_0^\vee = 1$, so $(\theta \mid \theta) = (\alpha_0 \mid \alpha_0) = 2$ by @prop:ivbf-normalized, and $r_\theta(\lambda) = \lambda - (\lambda \mid \theta)\theta$.

## Coordinates

Let $\dot{\mathfrak{h}}^*$ be the span of $\alpha_1, \dots, \alpha_\ell$. Since $\alpha_0 = \delta - \theta$, the elements $\alpha_1, \dots, \alpha_\ell, \delta, \Lambda_0$ form a basis of $\mathfrak{h}^*$, and
$$ \mathfrak{h}^* = \dot{\mathfrak{h}}^* \oplus \mathbb{C}\delta \oplus \mathbb{C}\Lambda_0 . $$
By @prop:ivbf-normalized, $\delta$ and $\Lambda_0$ are orthogonal to $\dot{\mathfrak{h}}^*$, $(\delta \mid \delta) = (\Lambda_0 \mid \Lambda_0) = 0$ and $(\delta \mid \Lambda_0) = 1$. Since $\nu(K) = \delta$, we get $\langle \lambda, K \rangle = (\lambda \mid \delta)$, which is the coefficient of $\Lambda_0$ in $\lambda$. The form is positive definite on the real span of $\alpha_1, \dots, \alpha_\ell$.

For $\beta \in \dot{\mathfrak{h}}^*$ define $t_\beta$ on $\mathfrak{h}^*$ by
$$ t_\beta(\lambda) = \lambda + \langle \lambda, K \rangle\beta - \bigl((\lambda \mid \beta) + \tfrac12(\beta \mid \beta)\langle \lambda, K \rangle\bigr)\delta . $$ {#eq:rirt-translation}

::: lemma lem:rirt-translations (Rules for $t_\beta$) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Let $\beta, \gamma \in \dot{\mathfrak{h}}^*$ and $\dot w \in \dot W$.

1. $t_\beta t_\gamma = t_{\beta + \gamma}$, and $t_0 = 1$.
2. $\dot wt_\beta\dot w^{-1} = t_{\dot w\beta}$.
3. $r_0r_\theta = t_\theta$.
:::

::: proof
Let $k = \langle \lambda, K \rangle$. Since $(\beta \mid \delta) = (\delta \mid \delta) = 0$, the element $t_\gamma\lambda$ has the same $k$, and $(t_\gamma\lambda \mid \beta) = (\lambda \mid \beta) + k(\gamma \mid \beta)$. So
$$ \begin{aligned} t_\beta t_\gamma\lambda &= \lambda + k(\beta + \gamma) - \bigl((\lambda \mid \gamma) + \tfrac12(\gamma \mid \gamma)k + (\lambda \mid \beta) + k(\gamma \mid \beta) + \tfrac12(\beta \mid \beta)k\bigr)\delta \\ &= \lambda + k(\beta + \gamma) - \bigl((\lambda \mid \beta + \gamma) + \tfrac12(\beta + \gamma \mid \beta + \gamma)k\bigr)\delta . \end{aligned} $$
For part 2, $\dot w$ fixes $\delta$ and $\Lambda_0$, since $\langle \Lambda_0, \alpha_i^\vee \rangle = 0$ for $i \ge 1$, and it keeps the form. So it keeps $k$, and $\dot wt_\beta\dot w^{-1}\lambda = \lambda + k\dot w\beta - ((\lambda \mid \dot w\beta) + \frac12(\dot w\beta \mid \dot w\beta)k)\delta$. For part 3 let $\mu = r_\theta\lambda = \lambda - (\lambda \mid \theta)\theta$, so $(\mu \mid \theta) = -(\lambda \mid \theta)$. Since $(\alpha_0 \mid \alpha_0) = 2$, $r_0\mu = \mu - (\mu \mid \delta - \theta)(\delta - \theta) = \mu - (k + (\lambda \mid \theta))(\delta - \theta)$. This is $\lambda + k\theta - ((\lambda \mid \theta) + k)\delta = t_\theta\lambda$.
:::

The program checks these rules on random weights for $A_1^{(1)}$, $A_2^{(1)}$ and $C_2^{(1)}$. It writes $\beta$ as a sum of the $c\,u(\theta)$ and compares $t_\beta$ with the word $\prod u(r_0r_\theta)^cu^{-1}$ of $W$.

```go file=examples/A20/roots/roots_test.go region=translations
var word []int
beta := af.FromRoot(make(Root, len(a)))
for k := 0; k < 3; k++ {
    u := randWord(r, l, r.Intn(5))
    c := r.Intn(5) - 2
    ut := af.ApplyWord(u, theta)
    for i := range beta {
        beta[i].Add(beta[i], new(big.Rat).Mul(big.NewRat(int64(c), 1), ut[i]))
    }
    word = append(word, u...)
    for m := 0; m < abs(c); m++ {
        if c > 0 {
            word = append(word, t0...)
        } else {
            word = append(word, inverse(t0)...)
        }
    }
    word = append(word, inverse(u)...)
}
x := randVec(r, len(a)+1)
if !Equal(af.ApplyWord(word, x), af.Translate(beta, x)) {
    t.Errorf("%v: the word does not act as t_beta", a)
}
```

## The theorem

Let $M$ be the lattice spanned by $\dot W\theta$, and $T = \{t_\beta : \beta \in M\}$. Note that $\theta = \nu(\theta^\vee)$, since $(\theta \mid \theta) = 2$.

::: theorem thm:rirt-affine-weyl (The affine Weyl group) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
For an indecomposable affine matrix of type $X_\ell^{(1)}$, $T$ is a normal subgroup of $W$, $\beta \mapsto t_\beta$ is an isomorphism $M \to T$, and $W = T \rtimes \dot W$.
:::

The plan of the proof has four lines.

1. $t_\theta = r_0r_\theta$ lies in $W$, and so do its conjugates $t_{\dot w\theta}$.
2. The composition law makes $T$ a subgroup that is isomorphic to $M$.
3. $\dot W$ normalizes $T$, and $T\dot W$ contains every $r_i$.
4. $\dot W$ fixes $\Lambda_0$ and no $t_\beta \neq 1$ does, so $T \cap \dot W = 1$.

::: proof
By @lem:rirt-translations, $t_\theta \in W$, $t_{\dot w\theta} = \dot wt_\theta\dot w^{-1} \in W$, and $\beta \mapsto t_\beta$ is a homomorphism from $M$ into $W$. Its image is $T$. Since $t_\beta\Lambda_0 = \Lambda_0 + \beta - \frac12(\beta \mid \beta)\delta$, the kernel is $0$. By part 2 of the lemma, $\dot W$ normalizes $T$, so $T\dot W$ is a subgroup. It contains $r_1, \dots, r_\ell$ and $r_0 = t_\theta r_\theta$, so $T\dot W = W$, and $T$ is normal in $W$. Each $\dot w$ fixes $\Lambda_0$, so $T \cap \dot W = 1$. Now @thm:sdp-internal-semidirect gives $W = T \rtimes \dot W$.
:::

| $m$ | $t_{m\alpha_1}\Lambda_0$ | $\langle \cdot, \alpha_0^\vee \rangle$ | $\langle \cdot, \alpha_1^\vee \rangle$ |
| --- | --- | --- | --- |
| $-2$ | $\Lambda_0 - 2\alpha_1 - 4\delta$ | $5$ | $-4$ |
| $-1$ | $\Lambda_0 - \alpha_1 - \delta$ | $3$ | $-2$ |
| $0$ | $\Lambda_0$ | $1$ | $0$ |
| $1$ | $\Lambda_0 + \alpha_1 - \delta$ | $-1$ | $2$ |
| $2$ | $\Lambda_0 + 2\alpha_1 - 4\delta$ | $-3$ | $4$ |

For $A_1^{(1)}$, $\theta = \alpha_1$ and $M = \mathbb{Z}\alpha_1$, and $t_{m\alpha_1}\Lambda_0 = \Lambda_0 + m\alpha_1 - m^2\delta$. The table lists the first values; they lie on the parabola of @fig:ivbf-light-cone. For $A_2$ the orbit $\dot W\theta$ has all six roots, so $M = \dot Q$. For $C_2$ it has the four long roots $\pm\alpha_2$ and $\pm(2\alpha_1 + \alpha_2)$, so $M$ is the set of $x\alpha_1 + y\alpha_2$ with $x$ even, of index $2$ in $\dot Q$. The test `TestLatticeM` checks both orbits.

## Level one

Let $\mathfrak{h}^*_{\mathbb{R}}$ be the real span of $\alpha_0, \dots, \alpha_\ell, \Lambda_0$, and $V$ the real span of $\alpha_1, \dots, \alpha_\ell$, with the positive definite form. Since $W$ fixes $K$ and $\delta$, it maps the affine hyperplane $E_1 = \{\lambda : \langle \lambda, K \rangle = 1\}$ to itself and acts on $E_1$ modulo $\mathbb{R}\delta$. We identify $E_1$ modulo $\mathbb{R}\delta$ with $V$ by $\Lambda_0 + x + c\delta \mapsto x$. By @eq:rirt-translation, $t_\beta$ acts on $V$ as $x \mapsto x + \beta$. For $i \ge 1$, $r_i$ acts as the reflection in $(x \mid \alpha_i) = 0$, and $r_0 = t_\theta r_\theta$ acts as $x \mapsto x - ((x \mid \theta) - 1)\theta$, the reflection in the affine hyperplane $(x \mid \theta) = 1$.

So $W$ acts on $V$ by affine maps, with the translations $M$ and the linear parts $\dot W$. The weights with $\langle \lambda, K \rangle = 0$ do not show this: there $t_\beta\lambda = \lambda - (\lambda \mid \beta)\delta$, which is $\lambda$ modulo $\mathbb{R}\delta$. On $\langle \lambda, K \rangle = k \neq 0$ the translations are by $kM$, and $k = 1$ gives $M$ itself.

## Alcoves

Let $\alpha = \beta + n\delta$ be a real root, with $\beta \in \dot\Delta$. For $\lambda = \Lambda_0 + x + c\delta$ we have $(\lambda \mid \alpha) = (x \mid \beta) + n$. By @prop:rirt-real, $r_\alpha$ acts on $V$ as the reflection in the hyperplane $H_{\beta, -n} = \{x : (x \mid \beta) = -n\}$. The hyperplanes $H_{\beta, k}$ with $\beta \in \dot\Delta$ and $k \in \mathbb{Z}$ are the *walls*. Each wall comes from exactly one positive real root, since $H_{\beta, k} = H_{-\beta, -k}$ and $\beta - k\delta$ or $-\beta + k\delta$ is positive. Every bounded set meets only finitely many walls.

::: definition def:rirt-alcove (Alcove) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
An **alcove** is a connected component of the complement in $V$ of the union of all walls.
:::

Let $A_0 = \{x \in V : (x \mid \alpha_i) > 0 \text{ for } i \ge 1, (x \mid \theta) < 1\}$. Since $(\Lambda_0 + x \mid \alpha_0) = 1 - (x \mid \theta)$, the closure of $A_0$ corresponds to $\nu(C) \cap E_1$.

::: proposition prop:rirt-alcoves (Alcoves and the affine Weyl group) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
1. $A_0$ is an alcove.
2. For each alcove $U$ there is exactly one $w \in W$ with $w(A_0) = U$.
3. The number of walls between $A_0$ and $w(A_0)$ is $\ell(w)$.
:::

::: proof
*Part 1.* Let $x \in A_0$ and $\beta \in \dot\Delta_+$. Then $(x \mid \beta) > 0$, and $(x \mid \beta) \le (x \mid \theta) < 1$ since $\theta - \beta \in \dot Q_+$. So $A_0$ meets no wall, since $0 < (x \mid \beta) < 1$. It is convex, and it is not empty. Let $U$ be the alcove that contains $A_0$. If $U \neq A_0$, then $U$ meets the boundary of $A_0$, since $U$ is connected. But each boundary point lies on a wall $H_{\alpha_i, 0}$ or $H_{\theta, 1}$. So $U = A_0$.

*Part 2.* Since $r_{w\alpha} = wr_\alpha w^{-1}$ (@prop:rirt-real), $w$ maps the wall of $\alpha$ to the wall of $w\alpha$, so $W$ permutes the walls and the alcoves. Let $x \in U$. By @cor:rirt-affine-tits, $X$ contains all $h$ with $\langle \delta, h \rangle = 1$, and $\nu$ maps these onto $E_1$. By @prop:rirt-tits, $\Lambda_0 + x = w\mu$ with $\mu \in \nu(C) \cap E_1$, so $x = wy$ with $y$ in the closure of $A_0$. Since $x$ lies on no wall, neither does $y$, so $y \in A_0$ and $U = w(A_0)$. If $w(A_0) = A_0$, take $y \in A_0$. The element $h = \nu^{-1}(\Lambda_0 + y)$ has $\langle \alpha_i, h \rangle > 0$ for all $i$, and $wh \in C$, since adding $\delta$ does not change the products with the $\alpha_i$. By @lem:rirt-chamber, $w$ is a product of reflections that fix $h$, so $w = 1$.

*Part 3.* For a positive real root $\alpha$, the affine function $f_\alpha(x) = (\Lambda_0 + x \mid \alpha)$ is positive on $A_0$, and $f_\alpha(wy) = f_{w^{-1}\alpha}(y)$ for $y \in A_0$. So the wall of $\alpha$ lies between $A_0$ and $w(A_0)$ exactly when $w^{-1}\alpha$ is negative. By @prop:rirt-length, there are $\ell(w^{-1}) = \ell(w)$ such roots.
:::

@fig:rirt-alcoves shows the alcoves of type $A_2$ near $A_0$, and @fig:rirt-translation shows $t_\theta$ as two reflections in parallel walls. The test `TestA2Lengths` counts $1, 3, 6, 9, 12, 15, 18, 21$ elements of the lengths $0$ to $7$.

::: figure fig:rirt-alcoves {fig=a20-rirt-alcoves width=0.8}
The alcoves of type $A_2$ near $A_0$ (shaded). The walls of $A_0$ are the mirrors of $r_1$, $r_2$ and $r_0$. The number in each alcove $w(A_0)$ is $\ell(w)$, found by counting the walls between it and $A_0$.
:::

::: figure fig:rirt-translation {fig=a20-rirt-translation width=0.8}
The translation $t_\theta = r_0r_\theta$ of type $A_2$ on level one: a point $x$, its mirror image $r_\theta x$ in $H_{\theta, 0}$, and the mirror image $x + \theta$ of that point in $H_{\theta, 1}$.
:::

::: check chk:rirt-affine-weyl
1. For $A_1^{(1)}$, compute $t_{\alpha_1}(\alpha_1)$ and $t_{\alpha_1}(\delta)$ from @eq:rirt-translation.
2. For $A_2^{(1)}$, how many walls of the form $H_{\theta, k}$ lie between $A_0$ and $A_0 + 2\theta$?
:::
