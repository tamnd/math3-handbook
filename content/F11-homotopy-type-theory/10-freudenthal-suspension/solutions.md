---
title: Solutions
---

## Check yourself

::: answer chk:freu-opening

1. The group $\mathbb{Z}$ at each place, that is, $\pi_n(S^n) \cong \mathbb{Z}$ for $1 \le n \le 6$.
2. From $n = 2$ on: the stripe holds $0$ and then $\mathbb{Z}/2$ at each later place. The rule promises it only from $n = s + 2 = 4$ on.
3. No. Here $k = 7$ and $2n - 2 = 6$. The group is $\mathbb{Z} \times \mathbb{Z}/12$, and the next group down the stripe, $\pi_8(S^5) \cong \mathbb{Z}/24$, is different.
:::

::: answer chk:freu-statement

1. We have $\sigma(0_{\mathbf{2}}) \equiv m_{0_{\mathbf{2}}} \bullet m_{0_{\mathbf{2}}}^{-1}$, and $\sigma_0 \equiv \iota_{m_{0_{\mathbf{2}}}}$ is the inverse law at this meridian.
2. The inverse law $\iota_p$ comes from path induction on $p$. The meridian $m_{x_0}$ is a path constructor and not $\mathrm{refl}$, so neither $m_{x_0}^{-1}$ nor the concatenation computes.
3. Here $n = 1$, so $\pi_k(\sigma)$ is a bijection for $0 \le k \le 2$, by @cor:freu-suspension-groups. At $k = 3$ it is surjective.
:::

::: answer chk:freu-wedge

1. The connectivity $m$ of $B$ is used in Step 2, where it makes $\mathrm{ev}_a$ an $(n - 1)$-truncated map. The connectivity $n$ of $A$ is used in Step 3, to extend from $a_0$ to all of $A$.
2. $Q(a_0) \equiv \sum_{k : \prod_{b} P(a_0, b)} \big(k(b_0) = f(a_0)\big)$, and we extend the element $(g, p^{-1})$.
3. By part 2 of @cor:trnc-spheres, $S^2$ is $1$-connected and $S^3$ is $2$-connected. So the values of $P$ can be $3$-types.
:::

::: answer chk:freu-codes

1. In Step 1 the target $\mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1})$ is a $2n$-type. In Step 2 the claim is a path in a $2n$-type, and such paths form $2n$-types by @prop:ntyp-cumulative.
2. Step 3. It needs $X$ to be $0$-connected, so that $\hat x_0$ is $(-1)$-connected.
3. The type $R(y) \equiv (\mathrm{N} = y) \to \mathcal{U}_i$ of the values depends on $y$. A family with values in a type that varies needs induction.
:::

::: answer chk:freu-proof

1. Both ends of $q : \mathrm{N} = \mathrm{S}$ are fixed points, so based path induction does not apply. The path $q$ need not be a meridian either.
2. For a fixed $q$, the claim $d = c(q)$ is a path in the $2n$-type $\mathrm{Code}_{\mathrm{S}}(q)$. So it is a family of $2n$-types over $\mathrm{Code}_{\mathrm{S}}(q)$, and truncation induction applies.
3. Only the side $f$, through the path $H_1(x_1) : e(x_1, x_0) = \lvert (x_1, \beta_{x_1}) \rvert$.
:::

::: answer chk:freu-suspension

1. Because $\Omega^2(\Omega Y) \equiv \Omega^3(Y)$ by @def:pths-loops, and the products agree by the judgement $\lambda_2(Y) :\equiv \lambda_1(\Omega Y)$.
2. Here $n = 2$, so $\pi_k(\sigma)$ is an isomorphism for $1 \le k \le 4$.
3. That $\pi_0(\sigma) : \lVert X \rVert_0 \to \pi_1(\Sigma X)$ is a bijection. Both sides are trivial, since $X$ is $3$-connected and $\Sigma X$ is $4$-connected.
:::

::: answer chk:freu-spheres

1. Part 1 with $k := n$ needs $n \le 2n - 2$, that is, $n \ge 2$. For $n = 1$ it gives only a surjection $\pi_1(S^1) \to \pi_2(S^2)$.
2. For $1 \le k \le 6$. At $k = 7$ it is surjective.
3. The goal is the empty type, which is a proposition. So we may use a path $w : e(s_m) = s_n$ that exists merely, and the pair $(e, w)$ is pointed.
:::

::: answer chk:freu-known

1. From $n = 7$ on, since $n \ge s + 2$.
2. It is $2$-connected here: the classical count is one higher.
3. The diagonal $\pi_n(S^n) \cong \mathbb{Z}$, the trivial groups below the diagonal, the row $n = 1$, and $\pi_3(S^2) \cong \mathbb{Z}$.
:::

## Exercises

::: solution exr:freu-base-loop
Let $P(y, r) := \big(r \bullet r^{-1} = \mathrm{refl}\big)$ for $y : \Sigma X$ and $r : \mathrm{N} = y$. By based path induction it suffices to give $P(\mathrm{N}, \mathrm{refl})$. Here $\mathrm{refl}^{-1} \equiv \mathrm{refl}$ and $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$, since concatenation is defined by induction on the second path. So $\mathrm{refl}$ is an element of $P(\mathrm{N}, \mathrm{refl})$. Apply the result to $y := \mathrm{S}$ and $r := m_{x_0}$, which gives $\sigma(x_0) = \mathrm{refl}$.

For $X := \mathbf{1}$ the base point is $\star$. By induction on $x : \mathbf{1}$ it suffices to give a path $\sigma(\star) = \mathrm{refl}$, and the first part gives it. So $\sigma$ is homotopic to the constant map.
:::

::: solution exr:freu-s5
By part 2 of @cor:trnc-spheres, $S^5$ is $4$-connected. Part 1 of @thm:freu-spheres with $n = 5$ gives isomorphisms for $1 \le k \le 2 \cdot 5 - 2 = 8$ and a surjection for $k = 9$. Behind it are @thm:freu-freudenthal, which makes $\sigma$ an $8$-connected map, and @prop:hfib-connected-map, through @cor:freu-suspension-groups.
:::

::: solution exr:freu-below
By part 2 of @cor:trnc-spheres, $S^n$ is $(n - 1)$-connected. Since $1 \le k \le n - 1$, part 2 of @prop:scir-vanishing says that $\pi_k(S^n)$ is trivial.
:::

::: solution exr:freu-not-truncated
For $n = 0$, a $(-1)$-type is a proposition. If $\mathbf{2}$ were one, we would have $0_{\mathbf{2}} = 1_{\mathbf{2}}$, which is false.

For $n = 1$, a $0$-type is a set. If $S^1$ were a set, then $\mathrm{base} = \mathrm{base}$ would be a proposition. By @thm:scir-loops it is equivalent to $\mathbb{Z}$, and $0 \ne 1$ in $\mathbb{Z}$.

For $n \ge 2$, assume that $S^n$ is an $(n - 1)$-type. Then $\pi_n(S^n)$ is trivial by part 1 of @prop:scir-vanishing, since $n > n - 1$. But part 2 of @thm:freu-spheres gives $\pi_n(S^n) \cong \mathbb{Z}$, which has two different elements.
:::

::: solution exr:freu-pi4-cyclic
By part 1 of @cor:freu-dimension, $\pi_3(S^2) \cong \mathbb{Z}$, so it is cyclic with a generator $a$. Part 1 of @thm:freu-spheres with $n = 2$ and $k = 2n - 1 = 3$ says that $\pi_3(\sigma) : \pi_3(S^2) \to \pi_4(S^3)$ is surjective. It is a homomorphism by part 5 of @prop:scir-groups. Each element of $\pi_4(S^3)$ is the image of some $a^z$, and so it is equal to $\pi_3(\sigma)(a)^z$. So $\pi_3(\sigma)(a)$ generates $\pi_4(S^3)$.
:::

::: solution exr:freu-stem-one
Part 1 of @thm:freu-spheres with $k := n + 1$ applies when $n + 1 \le 2n - 2$, that is, when $n \ge 3$. So $\pi_{n+1}(S^n) \cong \pi_{n+2}(S^{n+1})$ for each $n \ge 3$. By induction on $n$, starting at $n = 3$, $\pi_{n+1}(S^n) \cong \pi_4(S^3)$. Brunerie proved $\pi_4(S^3) \cong \mathbb{Z}/2$ in type theory, so the group is $\mathbb{Z}/2$. This book cites that result and does not prove it.
:::

::: solution exr:freu-degree
Part 2 of @thm:hits-suspension-loops gives an equivalence $(S^n \to_\bullet S^n) \simeq \Omega^n(S^n)$, with function extensionality. By part 3 of @lem:trnc-functor its truncation is an equivalence
$$ \lVert S^n \to_\bullet S^n \rVert_0 \simeq \lVert \Omega^n(S^n) \rVert_0 \equiv \pi_n(S^n) . $$
Part 2 of @thm:freu-spheres gives a bijection of $\pi_n(S^n)$ with $\mathbb{Z}$.
:::

::: solution exr:freu-truncations
By @thm:freu-freudenthal the map $\sigma : X \to \Omega \Sigma X$ is $2n$-connected. By @cor:trnc-connected-truncation, the map $\lVert \sigma \rVert_{2n}$ is an equivalence.
:::

::: solution exr:freu-suspension-connected
Step 1. We show that $T_0 := \lVert \Sigma X \rVert_0$ is contractible, with center $\lvert \mathrm{N} \rvert_0$. Paths in the set $T_0$ form propositions. So by truncation induction it suffices to give $\lvert \mathrm{N} \rvert_0 = \lvert y \rvert_0$ for $y : \Sigma X$. By suspension induction, take $\mathrm{refl}$ at $\mathrm{N}$ and $\mathrm{ap}_{\lvert \cdot \rvert_0}(m_{x_0})$ at $\mathrm{S}$. The paths over the meridians exist, since the family is a family of propositions.

Step 2. By @thm:freu-freudenthal and @lem:trnc-connected-lower, $\sigma$ is $n$-connected. By @cor:trnc-connected-truncation, $\lVert X \rVert_n \simeq \lVert \Omega \Sigma X \rVert_n$. The left side is contractible, so $\Omega \Sigma X$ is $n$-connected.

Step 3. Put $T := \lVert \Sigma X \rVert_{n+1}$ and $t_0 := \lvert \mathrm{N} \rvert_{n+1}$. By @cor:trnc-loops with $k = 1$, $(t_0 = t_0) \simeq \lVert \Omega \Sigma X \rVert_n$, which is contractible by Step 2. Let $t : T$. Being contractible is a proposition, so to show that $t_0 = t$ is contractible we may use a mere path $t_0 = t$. Such a path exists: by @lem:trnc-twice, $\lVert T \rVert_0 \simeq T_0$ is contractible, and @thm:trnc-paths turns $\lvert t_0 \rvert_0 = \lvert t \rvert_0$ into $\lVert t_0 = t \rVert_{-1}$. Path induction on that path reduces the claim to the case $t \equiv t_0$, which we have. So $T$ is contractible with center $t_0$, and $\Sigma X$ is $(n + 1)$-connected.
:::

::: solution exr:freu-false-bound
The square law. Use based path induction on $\gamma$ with $a'$ free and on $\delta$ with $b'$ free. At $\gamma \equiv \mathrm{refl}$ and $\delta \equiv \mathrm{refl}$ both sides are $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$.

Now assume $h$, $H_1$, $H_2$ and a path $H_1(\mathrm{base})^{-1} \bullet H_2(\mathrm{base}) = \mathrm{refl}$. Put $w := H_1(\mathrm{base})$. Then $H_2(\mathrm{base}) = w$. By @prop:pths-naturality for the homotopy $H_1$ from $h(-, \mathrm{base})$ to $f$, and the computation rule $\mathrm{ap}_f(\mathrm{loop}) = \ell_0$,
$$ \mathrm{ap}_{h(-, \mathrm{base})}(\mathrm{loop}) = w \bullet \ell_0 \bullet w^{-1} , \qquad \mathrm{ap}_{h(\mathrm{base}, -)}(\mathrm{loop}) = w \bullet \ell_1 \bullet w^{-1} . $$
The second path comes from $H_2$ in the same way. The square law with $\gamma := \delta := \mathrm{loop}$ gives $w \ell_0 w^{-1} \bullet w \ell_1 w^{-1} = w \ell_1 w^{-1} \bullet w \ell_0 w^{-1}$. Cancel $w$ with the groupoid laws, and get $\ell_0 \bullet \ell_1 = \ell_1 \bullet \ell_0$.

The type $\mathbf{2}$ has decidable equality, so @thm:scir-bouquet applies. Part 1 sends $\ell_0 \bullet \ell_1$ to the reduced word $0\,1$ and $\ell_1 \bullet \ell_0$ to the reduced word $1\,0$. These words are different, so the two loops are different. This is a contradiction.

The circle is $0$-connected, and $W_{\mathbf{2}}$ is a $1$-type by part 2 of @thm:scir-bouquet. With $n = m = 0$, the constant family $P := W_{\mathbf{2}}$ is a family of $(n + m + 1)$-types. If the theorem held with $n + m + 1$ in place of $n + m$, it would give $h$, $H_1$, $H_2$ and the corner path for $p :\equiv \mathrm{refl}$. They do not exist.
:::

::: solution exr:freu-not-injective
By part 1 of @cor:freu-dimension, $\pi_3(S^2) \cong \mathbb{Z}$. A homomorphism $\varphi : \mathbb{Z} \to \mathbb{Z}/2$ satisfies $\varphi(2) = \varphi(1) + \varphi(1) = 0$, and $2 \ne 0$ in $\mathbb{Z}$. So no homomorphism $\pi_3(S^2) \to \pi_4(S^3)$ is injective, and in particular $\pi_3(\sigma)$ is not.

For $n = 2$ the range of isomorphisms ends at $k = 2n - 2 = 2$. The next place is $k = 3 = 2n - 1$, and there $\pi_3(\sigma)$ is not an isomorphism. So the range cannot be longer.
:::

::: solution exr:freu-unit-type
Take the center $\mathrm{N}$. We give $K : \prod_{y : \Sigma \mathbf{1}} (\mathrm{N} = y)$ by suspension induction, with $K(\mathrm{N}) := \mathrm{refl}$ and $K(\mathrm{S}) := m_\star$. Over $m_x$ we need a path $\mathrm{transport}^{y \mapsto \mathrm{N} = y}(m_x, \mathrm{refl}) = m_\star$. By induction on $x : \mathbf{1}$ we may take $x \equiv \star$. By part 2 of @thm:pths-transport-paths the transport is $\mathrm{refl} \bullet m_\star$ by a judgement, and $\mathrm{lu}_{m_\star}$ joins it to $m_\star$.

So $\Omega(\Sigma \mathbf{1}, \mathrm{N})$ is contractible, by @prop:ntyp-cumulative. Let $g : \Omega(\Sigma \mathbf{1}) \to \mathbf{1}$ be the constant map. Then $g \circ \sigma \sim \mathrm{id}$ by induction on $\mathbf{1}$, and $\sigma \circ g \sim \mathrm{id}$ since any two elements of a contractible type are equal. So $\sigma$ is an equivalence.

The type $\mathbf{1}$ is $n$-connected for every $n$. So the theorem says that $\sigma$ is $2n$-connected for every $n \ge 0$. This agrees with the direct proof, since an equivalence has contractible fibers.
:::

::: solution exr:freu-zero-sphere
By @thm:eqvt-ap-equivalence and @thm:scir-loops, the map $z \mapsto \mathrm{ap}_\varphi(\mathrm{loop}^z)$ is an equivalence $\mathbb{Z} \simeq \Omega(\Sigma \mathbf{2}, \mathrm{N})$, where $\varphi$ is from @thm:hits-circle-suspension. We have $\sigma(0_{\mathbf{2}}) = \mathrm{refl} = \mathrm{ap}_\varphi(\mathrm{loop}^0)$ by $\sigma_0$. Also
$$ \sigma(1_{\mathbf{2}}) \equiv m_{1_{\mathbf{2}}} \bullet m_{0_{\mathbf{2}}}^{-1} = \big(m_{0_{\mathbf{2}}} \bullet m_{1_{\mathbf{2}}}^{-1}\big)^{-1} = \mathrm{ap}_\varphi(\mathrm{loop})^{-1} = \mathrm{ap}_\varphi(\mathrm{loop}^{-1}) . $$
The steps use the groupoid laws, the path $\mathrm{ap}_\varphi(\mathrm{loop}) = m_{0_{\mathbf{2}}} \bullet m_{1_{\mathbf{2}}}^{-1}$, and @prop:pths-ap-laws for the inverse, with $\mathrm{loop}^{-1} \equiv \mathrm{loop}^{\mathrm{neg}(0)}$ by @eq:scir-powers. So the integers are $0$ and $-1$.

Assume that $\sigma$ is surjective. Then the fiber over $\mathrm{ap}_\varphi(\mathrm{loop}^1)$ is merely inhabited. The goal $\mathbf{0}$ is a proposition, so we may take $x : \mathbf{2}$ with $\sigma(x) = \mathrm{ap}_\varphi(\mathrm{loop}^1)$. For $x \equiv 0_{\mathbf{2}}$ this gives $0 = 1$ in $\mathbb{Z}$, and for $x \equiv 1_{\mathbf{2}}$ it gives $-1 = 1$. Both are false.

The hypothesis $n \ge 0$ fails: $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ is not contractible, so $\mathbf{2}$ is only $(-1)$-connected. A surjection is a $(-1)$-connected map, and $2n \ge -1$ needs $n \ge 0$. So the theorem would need $X$ to be $0$-connected.
:::

::: solution exr:freu-extension-level
Step 2 of the proof of @thm:freu-wedge-connectivity, now with $k := n + m + r$, makes $\mathrm{ev}_a$ an $(n + r - 1)$-truncated map. So each $Q(a)$ is an $(n + r - 1)$-type, that is, an $((n - 1) + r)$-type. The map $\hat a_0 : \mathbf{1} \to A$ is $(n - 1)$-connected. By part 1 of @lem:trnc-precompose with $k := (n - 1) + r$, the map $\mathrm{pre}_{\hat a_0} : \prod_{a} Q(a) \to (\mathbf{1} \to Q(a_0))$ is $(r - 2)$-truncated. The type of extensions is equivalent to its fiber over the constant map with value $(g, p^{-1})$, by function extensionality on $\mathbf{1} \to Q(a_0)$. So the type is an $(r - 2)$-type.

For $r = 0$ it is a $(-2)$-type, so contractible. For $r = 1$ it is a $(-1)$-type, a proposition.

For an empty case, take $A := B := S^1$ with $n = m = 0$, the family $P := W_{\mathbf{2}}$ of $1$-types, so $r = 1$, and $f$, $g$ and $p :\equiv \mathrm{refl}$ as in @exr:freu-false-bound. An extension would give $h$, $H_1$, $H_2$ and the corner path, as in Steps 4 and 5 of the proof. By @exr:freu-false-bound these do not exist.
:::

::: solution exr:freu-stable-table
The test `TestRanges` prints the ends $0, 2, 4, 6, 8, 10, 12$ for $n = 1, \dots, 7$. Take the places $(n, k)$ with $1 \le k \le 2n - 2$, $k \le 7$ and $n \le 5$. There are $2$ of them for $n = 2$, $4$ for $n = 3$, $6$ for $n = 4$, and $7$ for $n = 5$, where $k = 8$ is cut off. There is none for $n = 1$. So there are $19$ places, and the test `TestStablePlaces` finds that the two groups agree at each of them. The test `TestChanges` lists the places where a stripe changes, and each of them has $k \ge 2n - 1$. All tests pass on our test machine.

```go file=examples/F11/stable/stable.go region=agree
// StablePlaces returns the places (n, k) with 1 <= k <= 2n - 2 for which both pi_k(S^n) and pi_{k+1}(S^{n+1}) are
// in the table, and reports whether the two groups have the same name at each of them.
func StablePlaces() (places []Place, agree bool) {
    agree = true
    for n := 1; n < MaxN; n++ {
        for k := 1; k <= RangeEnd(n) && k < MaxK; k++ {
            places = append(places, Place{n, k})
            a, _ := Group(n, k)
            b, _ := Group(n+1, k+1)
            if a != b {
                agree = false
            }
        }
    }
    return places, agree
}
```
:::

::: solution exr:freu-lean-ranges
Both claims are linear arithmetic on $\mathbb{N}$, with truncated subtraction, and `omega` proves them.

```lean
import Mathlib.Data.Nat.Notation

theorem range_diag (n : ℕ) (h : 2 ≤ n) : n ≤ 2 * n - 2 := by
  omega

theorem range_stem (s n : ℕ) (h : s + 2 ≤ n) : n + s ≤ 2 * n - 2 := by
  omega
```

Checked with Lean 4.36.0 and Mathlib on our test machine.
:::
