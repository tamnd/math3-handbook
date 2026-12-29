---
title: Solutions
---

## Check yourself

::: answer chk:eqvt-opening
1. Drawn with lines, the digit 0 and the closed form of 4 have one hole each, so they fall in the group with one hole. The digit 8 has two holes and stands with B.
2. The type is $\prod_{x : A} (\mathrm{id}_A(\mathrm{id}_A(x)) = x)$, and $\mathrm{id}_A(\mathrm{id}_A(x))$ computes to $x$. So the type is $\prod_{x : A} (x = x)$, and $\mathrm{refl}_x : x = x$ for each $x$.
3. Let $g \circ f = \mathrm{id}$ and $f \circ g' = \mathrm{id}$. Then $g = g \circ (f \circ g') = (g \circ f) \circ g' = g'$. For maps of sets two maps are equal when they agree at each point.
:::

::: answer chk:eqvt-homotopies
1. It is $h(f(x)) = h(g(x))$, since $H(x) : f(x) = g(x)$ and $\mathrm{ap}_h$ moves a path to its image under $h$.
2. The path $\varepsilon(y)$ lies in $B$, while $g(y)$ and $h(y)$ lie in $A$. We apply $g$ to $\varepsilon(y)$ and get $\mathrm{ap}_g(\varepsilon(y)) : g(f(h(y))) = g(y)$. Then $\eta(h(y)) : g(f(h(y))) = h(y)$ closes the gap.
3. Here $g \equiv h \equiv \mathrm{id}_A$, $\eta \equiv \ell$ and $\varepsilon \equiv \ell'$. So $\gamma(y) \equiv \mathrm{ap}_{\mathrm{id}}(\ell'(y))^{-1} \bullet \ell(y)$, and law 4 of @prop:pths-ap-laws gives a path from it to $\ell'(y)^{-1} \bullet \ell(y)$. Then $\varepsilon'(y) \equiv \mathrm{ap}_{\mathrm{id}}(\gamma(y)) \bullet \ell'(y)$, which is equal to $(\ell'(y)^{-1} \bullet \ell(y)) \bullet \ell'(y)$ by the same law.
:::

::: answer chk:eqvt-contractible
1. The center is $(\star, \star)$. For $(u, v) : \mathbf{1} \times \mathbf{1}$ we use induction on the pair and then on $u$ and on $v$. In the case $(\star, \star)$ the path is $\mathrm{refl}$.
2. Based path induction applies to a family over all pairs $(x, p)$ with $p : a = x$. With $x$ fixed at $a$, the type $a = a$ is not of this form, and the rule gives nothing. In $\mathrm{singl}(a)$ the end point moves with the path.
3. Take $s := h : B \to A$, $r := f : A \to B$ and $H := \varepsilon : f \circ h \sim \mathrm{id}_B$. Then $B$ is a retract of $A$, so it is contractible, with the center $f(c)$ and the contraction $y \mapsto \mathrm{ap}_f(K(h(y))) \bullet \varepsilon(y)$.
:::

::: answer chk:eqvt-fibres
1. The fiber over $0$ is $\{2\}$, and the fiber over $1$ is $\{0, 1\}$.
2. A pair $(x, p)$ with $x : \mathbf{1}$ and $p : f(x) = b$ becomes $(\star, p)$ by induction on $x$, with $p : b = b$. The maps $(x, p) \mapsto p$ (after induction on $x$) and $p \mapsto (\star, p)$ are inverse. The composite on $b = b$ is the identity by a judgement, and the other homotopy holds by induction on $x$.
3. The point $x$ lies in an arbitrary type $A$, which has no induction rule. The path $p : f(x) = b$ has a free end $b$, so based path induction on $p$ applies. It reduces the element to $(f(x), (x, \mathrm{refl}))$, where $\beta(\alpha(-))$ computes.
:::

::: answer chk:eqvt-adjoint
1. Both sides have the type $f(g(f(x))) = f(x)$. The left side is $\mathrm{ap}_f(\eta(x))$ with $\eta(x) : g(f(x)) = x$, and the right side is $\varepsilon(f(x))$.
2. Only $\varepsilon$ changes. The map $g$ and the homotopy $\eta$ stay the same.
3. Take the data $(s, \eta, \varepsilon', \tau)$ of @ex:eqvt-swap, with $\varepsilon'(0_{\mathbf{2}}) \equiv \mathrm{refl}$ and $\varepsilon'(1_{\mathbf{2}}) \equiv \mathrm{refl}$. The center over $0_{\mathbf{2}}$ is $(s(0_{\mathbf{2}}), \varepsilon'(0_{\mathbf{2}})) \equiv (1_{\mathbf{2}}, \mathrm{refl}_{0_{\mathbf{2}}})$, and the center over $1_{\mathbf{2}}$ is $(0_{\mathbf{2}}, \mathrm{refl}_{1_{\mathbf{2}}})$.
4. The map $g$ and the homotopy $\varepsilon$ come from the centers only. For $\eta(x)$ we need a path from $g(f(x))$ to $x$. The center of the fiber over $f(x)$ has the first component $g(f(x))$, and the point $(x, \mathrm{refl}_{f(x)})$ has the first component $x$. One value of the contraction joins them, and $\mathrm{ap}_{\mathrm{pr}_1}$ gives the path.
:::

::: answer chk:eqvt-calculus
1. Use part 1 with $f := \mathrm{pred}$, $f' := \mathrm{succ}$, $g := \mathrm{succ}$ and $g' := \mathrm{pred}$, with $\eta$ and $\varepsilon$ of @ex:eqvt-successor. The inverse is $f' \circ g' = \mathrm{succ} \circ \mathrm{pred}$. Here $\eta_f = \varepsilon$, $\eta_g = \eta$, $\varepsilon_f = \eta$ and $\varepsilon_g = \varepsilon$. Both homotopies are $x \mapsto \mathrm{ap}_{\mathrm{succ}}(\eta(\mathrm{pred}(x))) \bullet \varepsilon(x)$, of the type $\mathrm{succ}(\mathrm{pred}(\mathrm{succ}(\mathrm{pred}(x)))) = x$.
2. A homotopy $\Psi \circ \Phi \sim \mathrm{id}$ needs a path $\Psi(\Phi(s)) = s$ in the type $\prod_{y : A'} B(y)$. The pointwise paths give only an element of $\Psi(\Phi(s)) \sim s$. To turn it into a path we need function extensionality.
3. By @thm:eqvt-ap-equivalence, $\mathrm{ap}_e$ has an inverse $\psi$, and $\psi$ sends the path to a path $x = y$. With an inverse $(g, \eta, \varepsilon)$ of $e$, the path is $\eta(x)^{-1} \bullet \mathrm{ap}_g(q) \bullet \eta(y)$ for $q : e(x) = e(y)$.
:::

::: answer chk:eqvt-families
1. It sends $(x, u)$ to $(x, u)$. On a variable $w$ it does not compute, since it is defined on pairs. Induction on pairs gives a homotopy $\mathrm{tot}(g) \sim \mathrm{id}$, with $\mathrm{refl}$ at each pair.
2. We get based path induction, @thm:mltt-based-induction. The computation rule $s(a, \mathrm{refl}_a) \equiv c$ of Chapter 1 becomes a path $s(a, \mathrm{refl}_a) = c$.
3. The type $\sum_{x : A} (a = x)$ is $\mathrm{singl}(a)$, which is contractible by @prop:eqvt-singleton. So statement 2 holds, and statement 1 makes each $\kappa_x$ an equivalence. Here $\kappa_x(p) \equiv \mathrm{transport}^{z \mapsto a = z}(p, \mathrm{refl}_a) \equiv \mathrm{refl}_a \bullet p$ by part 2 of @thm:pths-transport-paths. The left unit law gives a path from it to $p$, so $\kappa_x$ is homotopic to the identity.
:::

::: answer chk:eqvt-pullbacks
1. The fibers of $f = (0, 0, 1)$ are $\{0, 1\}$ and $\{2\}$, and those of $g = (0, 1, 1)$ are $\{0\}$ and $\{1, 2\}$. So there are $2 \cdot 1 + 1 \cdot 2 = 4$ pairs: $(0, 0)$, $(1, 0)$, $(2, 1)$ and $(2, 2)$.
2. $\pi_1 : A \times_C B \to A$, $\pi_2 : A \times_C B \to B$ and $\pi : f \circ \pi_1 \sim g \circ \pi_2$, that is, $\pi((a, b, \alpha)) : f(a) = g(b)$.
3. Both first components are $v(u(x))$ by a judgement. The map $\varphi^R_{i(a)}$ applies $v$ to the first component $u(x)$ of $\varphi^L_a((x, \alpha))$, and $\varphi^O_a$ applies $v \circ u$ to $x$.
:::

## Exercises

::: solution exr:eqvt-inverse-composite
By part 2 of @thm:eqvt-contractible-fibres, $f$ and $g$ have inverses with two homotopies $(f', \eta_f, \varepsilon_f)$ and $(g', \eta_g, \varepsilon_g)$. This is the step from contractible maps to inverses.

For the composite, part 1 of @prop:eqvt-two-of-three makes $f' \circ g'$ an inverse of $g \circ f$, with two homotopies. @thm:eqvt-adjointify changes the second homotopy and gives a half adjoint equivalence. Part 1 of @thm:eqvt-contractible-fibres then makes $g \circ f$ a contractible map.

For the inverse, $(f, \varepsilon_f, \eta_f)$ is an inverse with two homotopies for $f'$: here $\varepsilon_f : f \circ f' \sim \mathrm{id}_B$ is the first homotopy and $\eta_f : f' \circ f \sim \mathrm{id}_A$ is the second. Again @thm:eqvt-adjointify and part 1 of @thm:eqvt-contractible-fibres make $f'$ a contractible map.
:::

::: solution exr:eqvt-contractible-unit
Let $(c, K)$ be a center and a contraction of $A$. Put $g(u) := c$ for $u : \mathbf{1}$. Then $g(!_A(x)) \equiv c$, so $\eta := K$ is a homotopy $g \circ {!_A} \sim \mathrm{id}_A$. Define $\varepsilon(u) : {!_A}(g(u)) = u$ by induction on $u : \mathbf{1}$, with $\varepsilon(\star) := \mathrm{refl}_\star$, since ${!_A}(c) \equiv \star$. Part 2 of @lem:eqvt-biinv-inverse turns $(g, \eta, \varepsilon)$ into an element of $\mathrm{biinv}(!_A)$.

Conversely, let $((g, \eta), (h, \varepsilon)) : \mathrm{biinv}(!_A)$. Put $c := g(\star)$. For $x : A$ we have $g(!_A(x)) \equiv g(\star)$, so $\eta(x) : c = x$. So $(c, \eta)$ is a center and a contraction. Only the left inverse is used.
:::

::: solution exr:eqvt-unit-laws
For $\mathrm{pr}_1 : A \times \mathbf{1} \to A$ put $g(a) := (a, \star)$. Then $\mathrm{pr}_1(g(a)) \equiv a$, so $\varepsilon(a) := \mathrm{refl}_a$. For $\eta(w) : g(\mathrm{pr}_1(w)) = w$ we use induction on the pair $w \equiv (a, u)$ and then on $u$. In the case $(a, \star)$ both sides are $(a, \star)$, and $\eta := \mathrm{refl}$.

Let $m : \mathbf{0} + A \to A$ be defined by $m(\mathrm{inl}(z)) :=$ the eliminator of $\mathbf{0}$ at $z$, and $m(\mathrm{inr}(a)) := a$. The inverse is $\mathrm{inr}$. Then $m(\mathrm{inr}(a)) \equiv a$, and $\varepsilon(a) := \mathrm{refl}_a$. For $\eta(w) : \mathrm{inr}(m(w)) = w$ we use case analysis on $w$. The case $\mathrm{inl}(z)$ comes from the eliminator of $\mathbf{0}$ at $z$, and in the case $\mathrm{inr}(a)$ we take $\mathrm{refl}$.
:::

::: solution exr:eqvt-two-times
Define $\varphi : \mathbf{2} \times A \to A + A$ by induction on pairs and then on $\mathbf{2}$, with $\varphi((0_{\mathbf{2}}, a)) := \mathrm{inl}(a)$ and $\varphi((1_{\mathbf{2}}, a)) := \mathrm{inr}(a)$. Define $\psi : A + A \to \mathbf{2} \times A$ by $\psi(\mathrm{inl}(a)) := (0_{\mathbf{2}}, a)$ and $\psi(\mathrm{inr}(a)) := (1_{\mathbf{2}}, a)$.

For $\psi \circ \varphi \sim \mathrm{id}$ we use induction on the pair and on its first component. In both cases $\psi(\varphi((x, a))) \equiv (x, a)$, so the path is $\mathrm{refl}$. For $\varphi \circ \psi \sim \mathrm{id}$ we use case analysis on $\mathrm{inl}$ and $\mathrm{inr}$, and again both cases compute to $\mathrm{refl}$. Part 2 of @lem:eqvt-biinv-inverse gives $\mathbf{2} \times A \simeq A + A$.
:::

::: solution exr:eqvt-fin-five
The fiber over $0$ is $\{1, 4\}$, the fiber over $1$ is $\{3\}$ and the fiber over $2$ is $\{0, 2\}$. The sizes are $2$, $1$ and $2$, and their sum is $5$.

The fiber $\mathrm{fib}_f(0)$ has the elements $(1, \mathrm{refl}_0)$ and $(4, \mathrm{refl}_0)$. A path between them gives, by $\mathrm{ap}_{\mathrm{pr}_1}$, a path $1 = 4$ in $\mathrm{Fin}(5)$. As in @ex:eqvt-fin-fibres, @thm:pths-coproduct makes this path type equivalent to $\mathbf{0}$, since $1$ and $4$ have different names. A contraction $(c, K)$ of $\mathrm{fib}_f(0)$ would give the path $K((1, \mathrm{refl}))^{-1} \bullet K((4, \mathrm{refl}))$, so we have a map $\mathrm{isContr}(\mathrm{fib}_f(0)) \to \mathbf{0}$.

The program finds the fibers with one pass over the points.

```go file=examples/F11/equivalences/equivalences.go region=fibers
// Fibers returns the fibers of f : {0, ..., n-1} -> {0, ..., m-1}. The entry b lists, in increasing order,
// the points x with f[x] = b. The entry is empty when b has no preimage.
func Fibers(f []int, m int) [][]int {
    out := make([][]int, m)
    for b := range out {
        out[b] = []int{}
    }
    for x, b := range f {
        out[b] = append(out[b], x)
    }
    return out
}

// ContractibleFibers reports whether every fiber of f has exactly one point. This is the finite form of
// a contractible map.
func ContractibleFibers(f []int, m int) bool {
    for _, fib := range Fibers(f, m) {
        if len(fib) != 1 {
            return false
        }
    }
    return true
}
```

Its test checks the list `[[1 4] [3] [0 2]]`, and it checks that $f$ has a right inverse and no left inverse.
:::

::: solution exr:eqvt-retract-prop
Let $c(b, b') : b = b'$ for all $b, b' : B$. For $x, y : A$ put
$$H(x)^{-1} \bullet \mathrm{ap}_r\bigl(c(s(x), s(y))\bigr) \bullet H(y) : x = y.$$
The three pieces have the types $x = r(s(x))$, $r(s(x)) = r(s(y))$ and $r(s(y)) = y$.
:::

::: solution exr:eqvt-swap-not-id
By @ex:eqvt-swap there are data $(s, \eta, \varepsilon', \tau) : \mathrm{isHAE}(s)$ with $\varepsilon'(0_{\mathbf{2}}) \equiv \mathrm{refl}$ and $\varepsilon'(1_{\mathbf{2}}) \equiv \mathrm{refl}$. Part 1 of @thm:eqvt-contractible-fibres makes $s$ a contractible map. The center over $0_{\mathbf{2}}$ is $(1_{\mathbf{2}}, \mathrm{refl}_{0_{\mathbf{2}}})$, and the center over $1_{\mathbf{2}}$ is $(0_{\mathbf{2}}, \mathrm{refl}_{1_{\mathbf{2}}})$.

Let $H : s \sim \mathrm{id}_{\mathbf{2}}$. Then $H(0_{\mathbf{2}}) : s(0_{\mathbf{2}}) = 0_{\mathbf{2}}$, and $s(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. So $H(0_{\mathbf{2}})^{-1} : 0_{\mathbf{2}} = 1_{\mathbf{2}}$, and @prop:mltt-true-false turns it into an element of $\mathbf{0}$. The map $H \mapsto$ (this element) has the type $(s \sim \mathrm{id}_{\mathbf{2}}) \to \mathbf{0}$.
:::

::: solution exr:eqvt-two-of-six
Part 1 of @lem:eqvt-biinv-inverse gives inverses with two homotopies: $(k, \eta, \varepsilon)$ for $g \circ f$ and $(k', \eta', \varepsilon')$ for $h \circ g$.

The map $k' \circ h$ is a left inverse of $g$: we have $(k' \circ h) \circ g \equiv k' \circ (h \circ g)$, and $\eta' : k' \circ (h \circ g) \sim \mathrm{id}_B$. The map $f \circ k$ is a right inverse of $g$: we have $g \circ (f \circ k) \equiv (g \circ f) \circ k$, and $\varepsilon : (g \circ f) \circ k \sim \mathrm{id}_C$. So $((k' \circ h, \eta'), (f \circ k, \varepsilon)) : \mathrm{biinv}(g)$.

Now $g$ and $g \circ f$ are equivalences, and part 2 of @prop:eqvt-two-of-three makes $f$ an equivalence. Also $g$ and $h \circ g$ are equivalences, and part 3 of @prop:eqvt-two-of-three, applied to $g$ and $h$, makes $h$ an equivalence. Each step uses inverses with two homotopies, which part 1 of @lem:eqvt-biinv-inverse gives.
:::

::: solution exr:eqvt-coproduct-paths
Use @thm:eqvt-fundamental-identity with the base $A + B$, the point $\mathrm{inl}(a_0)$, the family $\mathrm{code}$ and $b := \mathrm{refl}_{a_0} : \mathrm{code}(\mathrm{inl}(a_0))$. We prove statement 2: the type $\sum_{z : A + B} \mathrm{code}(z)$ is contractible.

The center is $(\mathrm{inl}(a_0), \mathrm{refl}_{a_0})$. For $(z, c)$ we use induction on the pair and case analysis on $z$. If $z \equiv \mathrm{inr}(b')$, then $c : \mathbf{0}$, and the eliminator of $\mathbf{0}$ gives the path. If $z \equiv \mathrm{inl}(a)$, then $c : a_0 = a$, with the end $a$ free. Based path induction on $c$ reduces to $(\mathrm{inl}(a_0), \mathrm{refl}_{a_0})$, and the path is $\mathrm{refl}$.

Statement 1, applied to $\kappa$ with $\mathrm{refl}$, makes each $\kappa_z : (\mathrm{inl}(a_0) = z) \to \mathrm{code}(z)$ an equivalence.

The proof of @thm:pths-coproduct defines encode and decode and proves two families of paths, (E1) and (E2). Here we prove one contraction, by one case analysis and one based path induction. The theorem builds the inverse.
:::

::: solution exr:eqvt-composite-fibre
The left side is $\sum_{a : A} (g(f(a)) = c)$. The right side has elements $((b, \beta), (a, \alpha))$ with $\beta : g(b) = c$ and $\alpha : f(a) = b$. Define
$$\Phi((a, \gamma)) := \bigl((f(a), \gamma), (a, \mathrm{refl}_{f(a)})\bigr), \qquad \Psi\bigl(((b, \beta), (a, \alpha))\bigr) := \bigl(a, \mathrm{ap}_g(\alpha) \bullet \beta\bigr).$$
First, $\Psi(\Phi((a, \gamma))) \equiv (a, \mathrm{refl} \bullet \gamma)$, since $\mathrm{ap}_g(\mathrm{refl}) \equiv \mathrm{refl}$. The left unit path $\mathrm{lu}_\gamma : \mathrm{refl} \bullet \gamma = \gamma$ of @exr:pths-left-unit, moved by $\mathrm{ap}$ of $t \mapsto (a, t)$, gives $\Psi \circ \Phi \sim \mathrm{id}$.

Second,
$$\Phi(\Psi(((b, \beta), (a, \alpha)))) \equiv \bigl((f(a), \mathrm{ap}_g(\alpha) \bullet \beta), (a, \mathrm{refl})\bigr).$$
We need a path to $((b, \beta), (a, \alpha))$. The end $b$ of $\alpha$ is free, and $\beta$ depends on $b$, so we use based path induction on $\alpha$ for all $\beta$ at once. For $\alpha \equiv \mathrm{refl}_{f(a)}$ and $b \equiv f(a)$ the two sides are $((f(a), \mathrm{refl} \bullet \beta), (a, \mathrm{refl}))$ and $((f(a), \beta), (a, \mathrm{refl}))$. The path is $\mathrm{ap}$ of $t \mapsto ((f(a), t), (a, \mathrm{refl}))$ on $\mathrm{lu}_\beta$. So $\Phi \circ \Psi \sim \mathrm{id}$, and part 2 of @lem:eqvt-biinv-inverse gives the equivalence.
:::

::: solution exr:eqvt-total-counterexample
Define $\varphi : \sum_{x : \mathbf{2}} P(x) \to \sum_{x : \mathbf{2}} Q(x)$ by induction on pairs and case analysis on $x$. Put $\varphi((0_{\mathbf{2}}, u)) := (1_{\mathbf{2}}, \star)$, and in the case $(1_{\mathbf{2}}, u)$ apply the eliminator of $\mathbf{0}$ to $u$. Define $\psi$ in the same way, with $\psi((1_{\mathbf{2}}, v)) := (0_{\mathbf{2}}, \star)$ and the eliminator of $\mathbf{0}$ in the case $(0_{\mathbf{2}}, v)$.

Then $\psi(\varphi((0_{\mathbf{2}}, u))) \equiv (0_{\mathbf{2}}, \star)$, and a path to $(0_{\mathbf{2}}, u)$ comes from induction on $u : \mathbf{1}$. The case $(1_{\mathbf{2}}, u)$ is empty. In the same way $\varphi(\psi((1_{\mathbf{2}}, v))) = (1_{\mathbf{2}}, v)$ by induction on $v$. Part 2 of @lem:eqvt-biinv-inverse gives the equivalence.

For $k : \prod_{x : \mathbf{2}} (P(x) \to Q(x))$ we have $k(0_{\mathbf{2}}, \star) : Q(0_{\mathbf{2}}) \equiv \mathbf{0}$. So $k \mapsto k(0_{\mathbf{2}}, \star)$ is a map to $\mathbf{0}$.

@thm:eqvt-total starts from a family of maps $g$ and is about the map $\mathrm{tot}(g)$, which keeps the first component. The equivalence $\varphi$ moves $0_{\mathbf{2}}$ to $1_{\mathbf{2}}$, so it is not $\mathrm{tot}(g)$ for any $g$. No family of maps exists at all, so the hypothesis of part 2 cannot hold.
:::

::: solution exr:eqvt-qinv-id
Write $\mathrm{happly}_g := \mathrm{happly}_{g, \mathrm{id}_A}$. Then $\mathrm{happly}_{\mathrm{id}_A}(\mathrm{refl}) \equiv \lambda x.\, \mathrm{refl}_x$. The proof has three steps, and only step 2 uses the hypothesis.

Step 1: reassociate. Put $T := \sum_{g : A \to A} (g \sim \mathrm{id}_A)$ and $F((g, H)) := (g \sim \mathrm{id}_A)$. The maps $(g, (H, H')) \mapsto ((g, H), H')$ and $((g, H), H') \mapsto (g, (H, H'))$ are inverse. Both homotopies are $\mathrm{refl}$ after induction on the pairs. So the type of the exercise is equivalent to $\sum_{t : T} F(t)$.

Step 2: $T$ is contractible. The hypothesis gives an inverse with two homotopies for each $\mathrm{happly}_g$, and part 2 of @lem:eqvt-biinv-inverse turns it into an element of $\mathrm{biinv}(\mathrm{happly}_g)$. Part 1 of @thm:eqvt-total makes $\mathrm{tot}(\mathrm{happly})$ an equivalence from $\sum_{g} (g = \mathrm{id}_A)$ to $T$. Its second component is a right inverse $(h, \varepsilon)$. The type $\sum_{g} (g = \mathrm{id}_A)$ has paths that end at $\mathrm{id}_A$, so it is contractible by @sec:eqvt-contractible, with the center $(\mathrm{id}_A, \mathrm{refl})$. With $s := h$ and $r := \mathrm{tot}(\mathrm{happly})$, @prop:eqvt-retract-contractible makes $T$ contractible. Its center is $r((\mathrm{id}_A, \mathrm{refl})) \equiv (\mathrm{id}_A, \lambda x.\, \mathrm{refl}_x)$, which we call $t_0$. Let $K$ be a contraction.

Step 3: a sum over a contractible base. Put $K'(t) := K(t_0)^{-1} \bullet K(t)$, so that $K'(t) : t_0 = t$, and the inverse law gives a path $\omega : K'(t_0) = \mathrm{refl}$. Define
$$\Theta((t, u)) := \mathrm{transport}^F(K'(t)^{-1}, u), \qquad \Lambda(u) := (t_0, u),$$
between $\sum_{t : T} F(t)$ and $F(t_0)$. For $u : F(t_0)$, the path $\omega$, moved by $\mathrm{ap}$ of $q \mapsto \mathrm{transport}^F(q^{-1}, u)$, gives $\Theta(\Lambda(u)) = \mathrm{transport}^F(\mathrm{refl}, u) \equiv u$. For $(t, u)$ we need $(t_0, \Theta((t, u))) = (t, u)$. By @thm:pths-sigma-paths it is enough to give $K'(t) : t_0 = t$ and a path $\mathrm{transport}^F(K'(t), \mathrm{transport}^F(K'(t)^{-1}, u)) = u$. Law 2 of @prop:pths-transport-laws gives the second path.

So the type is equivalent to $F(t_0) \equiv (\mathrm{id}_A \sim \mathrm{id}_A) \equiv \prod_{x : A} (x = x)$. The composite of the equivalences of steps 1 and 3 is an equivalence by @prop:eqvt-two-of-three.
:::

::: solution exr:eqvt-transfer
Part 1 of @lem:eqvt-biinv-inverse gives an inverse $(g, \eta, \varepsilon)$ of $e$.

Contractible types. If $B$ is contractible, then $(e, g, \eta)$ makes $A$ a retract of $B$, and @prop:eqvt-retract-contractible makes $A$ contractible. If $A$ is contractible, then $(g, e, \varepsilon)$ makes $B$ a retract of $A$, with $\varepsilon : e \circ g \sim \mathrm{id}_B$, and the same proposition applies.

Paths between elements. Let $c(x, x') : x = x'$ for all $x, x' : A$. For $y, y' : B$ the path $\varepsilon(y)^{-1} \bullet \mathrm{ap}_e(c(g(y), g(y'))) \bullet \varepsilon(y')$ goes from $y$ to $y'$. This is @exr:eqvt-retract-prop for the retract $(g, e, \varepsilon)$. Conversely, let $d(y, y') : y = y'$ for all $y, y' : B$. For $x, x' : A$, @thm:eqvt-ap-equivalence gives an inverse $\psi$ of $\mathrm{ap}_e : (x = x') \to (e(x) = e(x'))$. Then $\psi(d(e(x), e(x'))) : x = x'$.
:::

::: solution exr:eqvt-count
By hand. A pair with $r \circ s = \mathrm{id}$ needs an injective $s$, since $s(0) = s(1)$ would give $0 = r(s(0)) = r(s(1)) = 1$. There are $3 \cdot 2 = 6$ injective maps $s$. The map $r$ is fixed on the two points $s(0)$ and $s(1)$, and the third point of $\mathrm{Fin}(3)$ can go to $0$ or to $1$. So there are $6 \cdot 2 = 12$ pairs.

A map $\mathrm{Fin}(4) \to \mathrm{Fin}(4)$ with exactly one point in each fiber is a bijection. A bijection sends $0, 1, 2, 3$ to distinct values, with $4 \cdot 3 \cdot 2 \cdot 1 = 24$ choices.

The program counts both numbers by a search through all maps.

```go file=examples/F11/equivalences/equivalences.go region=count
// RetractPairs counts the pairs (s, r) with s : {0, ..., a-1} -> {0, ..., b-1},
// r : {0, ..., b-1} -> {0, ..., a-1} and r[s[x]] = x for every x.
func RetractPairs(a, b int) int {
    count := 0
    for _, s := range AllMaps(a, b) {
        for _, r := range AllMaps(b, a) {
            if IsIdentity(Compose(s, r)) {
                count++
            }
        }
    }
    return count
}

// CountEquivalences counts the maps {0, ..., n-1} -> {0, ..., n-1} with exactly one point in each fiber.
func CountEquivalences(n int) int {
    count := 0
    for _, f := range AllMaps(n, n) {
        if ContractibleFibers(f, n) {
            count++
        }
    }
    return count
}
```

The test finds $12$ and $24$. It also runs the three tests of @sec:eqvt-adjoint, in their finite forms, on all maps between sets with at most three points. The tests ask for one point in each fiber, for a left and a right inverse, and for one two-sided inverse. On each map the three answers agree.
:::

::: solution exr:eqvt-identity-system
Fix $a : A$, and apply @thm:eqvt-fundamental-identity with $B := R(a, -)$ and $b := \rho(a)$. Statement 3 is the hypothesis, with $C := D$ and $c := d$. So statement 1 holds: each family $h_a$ with a path $h_a(a, \mathrm{refl}_a) = \rho(a)$ consists of equivalences $h_a(y, -) : (a = y) \to R(a, y)$.

For the uniqueness, let $\omega : h_a(a, \mathrm{refl}_a) = \rho(a)$ and $\omega' : h'_a(a, \mathrm{refl}_a) = \rho(a)$. We prove $h_a(y, p) = h'_a(y, p)$ for all $y$ and $p : a = y$ by based path induction on $p$. In the case $p \equiv \mathrm{refl}_a$ the path is $\omega \bullet \omega'^{-1}$. This part uses no hypothesis on $R$.
:::

::: solution exr:eqvt-pullback-composite
Write $P := B \times_C D$, with elements $(b, d, \gamma)$ where $\gamma : g(b) = k(d)$, and write $Q := A \times_B P$, with elements $(a, w, \alpha)$ where $\alpha : f(a) = \pi_1(w)$. Let $\varpi_1, \varpi_2, \varpi$ be the projections and the homotopy of $Q$.

We use the situation of @prop:eqvt-pullback-paste with $X := Q$, $Y := P$, $Z := D$, $i := f$, $j := g$, $p := \varpi_1$, $q := \pi_1$, $r := k$, $u := \varpi_2$ and $v := \pi_2$. The left square is $(Q, \varpi_1, \varpi_2, \varpi)$ over $f$ and $\pi_1$, with $K := \varpi : f \circ \varpi_1 \sim \pi_1 \circ \varpi_2$. The right square is $(P, \pi_1, \pi_2, \pi)$ over $g$ and $k$, with $L := \pi : g \circ \pi_1 \sim k \circ \pi_2$. Both are standard squares of pullbacks, so their gap maps are identities on triples, and both are pullback squares.

By @prop:eqvt-pullback-paste the outer square is a pullback square. It is $(Q, \varpi_1, \pi_2 \circ \varpi_2, M)$ over $g \circ f$ and $k$, with
$$M(x) := \mathrm{ap}_g(\varpi(x)) \bullet \pi(\varpi_2(x)) : g(f(\varpi_1(x))) = k(\pi_2(\varpi_2(x))).$$
So its gap map is an equivalence $Q \to A \times_C D$. On elements it computes to
$$\mathrm{gap}_M\bigl((a, (b, d, \gamma), \alpha)\bigr) \equiv \bigl(a, d, \mathrm{ap}_g(\alpha) \bullet \gamma\bigr).$$

An explicit inverse is $(a, d, \delta) \mapsto (a, (f(a), d, \delta), \mathrm{refl}_{f(a)})$. One composite gives $(a, d, \mathrm{refl} \bullet \delta)$, and $\mathrm{lu}_\delta$ gives the path to $(a, d, \delta)$. The other composite gives $(a, (f(a), d, \mathrm{ap}_g(\alpha) \bullet \gamma), \mathrm{refl})$. Based path induction on $\alpha$, for all $\gamma$ at once, reduces to $\alpha \equiv \mathrm{refl}$ and $b \equiv f(a)$, and then $\mathrm{lu}_\gamma$ gives the path. Each composite in this solution is read from right to left: $g \circ f$ applies $f$ first.
:::

::: solution exr:eqvt-lean-bijective
The hypothesis `h` is the right side of `Function.bijective_iff_existsUnique`, so `.mpr h` is a proof that `f` is bijective. `Equiv.ofBijective` turns it into an `Equiv`.

```lean
import Mathlib.Logic.Equiv.Defs
import Mathlib.Logic.Function.Basic

noncomputable example {α β : Type} (f : α → β) (h : ∀ b : β, ∃! a : α, f a = b) :
    α ≃ β := by
  exact Equiv.ofBijective f ((Function.bijective_iff_existsUnique f).mpr h)
```

Checked with Lean 4.36.0 and Mathlib on our test machine.

In Lean, `∃! a, f a = b` is a proposition, so it does not give the preimage as data. `Equiv.ofBijective` picks the preimage with the axiom of choice, and so the result is `noncomputable`. Lean's equality is a proposition with proof irrelevance, so a contraction of the fiber carries no information. In @thm:eqvt-contractible-fibres the center is data: the map $g$ is read off from it. The contraction is data too, since two paths in a type need not be equal, and the proof of $\eta$ uses it.
:::
