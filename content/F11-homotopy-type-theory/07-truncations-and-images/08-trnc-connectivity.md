---
title: Connectivity of joins and spheres
---

The join $A * B$ of Chapter 6 glues each point of $A$ to each point of $B$. If $A$ and $B$ have no information up to some levels, then their join has none up to a higher level. This section proves the bound and draws the consequence for spheres: $S^n$ is $(n-1)$-connected. The tool is a lemma on precomposition, which Chapter 10 uses for the theorem of Freudenthal.

## Precomposition with a connected map

Part 1 of @thm:trnc-connected-induction says that precomposition with an $n$-connected map is an equivalence on sections of $n$-types. For families of $k$-types with $k \ge n$, it is not an equivalence, but its fibers are of a lower level. In the statement, $k - n - 2$ is the level $\ell \ge -2$ with $k = \ell + n + 2$.

::: lemma lem:trnc-precompose (Precomposition with a connected map) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so connectedness at levels above -1 has no counterpart there"}
Let $A, B : \mathcal{U}_i$.

1. Let $n \ge -2$ and $k \ge n$. Let $f : A \to B$ be $n$-connected, and let $P : B \to \mathcal{U}_j$ be a family of $k$-types. Then the map $\mathrm{pre}_f : \prod_{b} P(b) \to \prod_{a} P(f(a))$, $s \mapsto s \circ f$, is $(k - n - 2)$-truncated. This part uses function extensionality for $\mathcal{U}_{\max(i, j)}$.
2. Let $n \ge -1$ and $k \ge n - 1$. Let $B$ be $n$-connected with $b_0 : B$, and let $P : B \to \mathcal{U}_j$ be a family of $k$-types. Then the map $\mathrm{ev}_{b_0} : \prod_{b} P(b) \to P(b_0)$, $s \mapsto s(b_0)$, is $(k - n - 1)$-truncated. This part uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$, and function extensionality for $\mathcal{U}_{\max(i, j)}$.
:::

The proof uses a fact on squares of maps. Let $u : X \to Y$ and $v : X' \to Y'$, let $\alpha : X \to X'$ and $\beta : Y \to Y'$ be equivalences, and let $H : \prod_{x} \beta(u(x)) = v(\alpha(x))$. Then for each $y : Y$,
$$ \mathrm{fib}_u(y) \simeq \sum_{x : X} \beta(u(x)) = \beta(y) \simeq \sum_{x : X} v(\alpha(x)) = \beta(y) \simeq \mathrm{fib}_v(\beta(y)). $$
The first step is @thm:eqvt-ap-equivalence with part 1 of @thm:eqvt-total. The second is concatenation with $H(x)^{-1}$, an equivalence with inverse the concatenation with $H(x)$, again with @thm:eqvt-total. The third is part 1 of @prop:eqvt-type-formers, with half adjoint data for $\alpha$ from @thm:eqvt-adjointify. Each $y' : Y'$ has a path $\beta(\beta^{-1}(y')) = y'$, and transport along it is an equivalence of fibers. So each fiber of $v$ is equivalent to a fiber of $u$, and $u$ and $v$ are truncated at the same levels, by part 2 of @thm:ntyp-closure.

::: proof
Part 1. Fix $n$ and $f$. We prove the claim for all families of $k$-types over $B$ in $\mathcal{U}_j$, by induction on $\ell \ge -2$, where $k = \ell + n + 2$.

Let $\ell = -2$, so $k = n$. Then $\mathrm{pre}_f$ is an equivalence by part 1 of @thm:trnc-connected-induction. Its fibers are contractible by part 1 of @thm:eqvt-contractible-fibres with @thm:eqvt-adjointify, so it is $(-2)$-truncated.

Let the claim hold for $\ell$, and let $P$ be a family of $(k+1)$-types. By @prop:ntyp-truncated-maps at level $\ell + 1 \ge -1$, it is enough to show that each map
$$ \mathrm{ap}_{\mathrm{pre}_f} : (s = t) \to (s \circ f = t \circ f) $$
is $\ell$-truncated. Fix $s$ and $t$, and put $Q(b) := (s(b) = t(b))$. Each $Q(b)$ is a path type of the $(k+1)$-type $P(b)$, so a $k$-type by @def:ntyp-n-type. By the hypothesis of induction, the map $\mathrm{pre}'_f : \prod_{b} Q(b) \to \prod_{a} Q(f(a))$ is $\ell$-truncated.

Apply the fact on squares with $u := \mathrm{ap}_{\mathrm{pre}_f}$, $v := \mathrm{pre}'_f$, and with $\alpha$ and $\beta$ the maps $\mathrm{happly}$ for $s, t$ and for $s \circ f, t \circ f$. They are equivalences by @thm:uafe-funext. For $H$ we need $\mathrm{happly}(\mathrm{ap}_{\mathrm{pre}_f}(r)) = \mathrm{happly}(r) \circ f$ for each $r : s = t$. Based path induction on $r$, with $t$ free, reduces this to $r \equiv \mathrm{refl}_s$, where both sides are $\lambda a.\, \mathrm{refl}_{s(f(a))}$ by judgements. So $\mathrm{ap}_{\mathrm{pre}_f}$ is $\ell$-truncated, like $\mathrm{pre}'_f$.

Part 2. Let $\hat b_0 : \mathbf{1} \to B$ have the value $b_0$. It is $(n-1)$-connected by @prop:trnc-point-connected. Part 1 with $\hat b_0$ at level $n - 1$ shows that $\mathrm{pre}_{\hat b_0} : \prod_b P(b) \to \prod_{t : \mathbf{1}} P(b_0)$ is $(k - n - 1)$-truncated. The map $\varphi(g) := g(\star)$ is an equivalence by part 2 of @cor:uafe-universal-dependent, and $\varphi \circ \mathrm{pre}_{\hat b_0} \equiv \mathrm{ev}_{b_0}$. The fact on squares, with $\alpha := \mathrm{id}$, $\beta := \varphi$ and $H := \lambda s.\, \mathrm{refl}$, ends the proof.
:::

In Chapter 10, part 2 is used with two pointed types $A$ and $B$ that are $n$- and $m$-connected, with $n, m \ge 0$. For a family $P$ of $(n + m)$-types over $A \times B$, the map $\mathrm{ev}_{b_0}$ on $\prod_b P(a, b)$ is $(n - 1)$-truncated for each $a : A$. Its fibers form a family of $(n-1)$-types over $A$, and part 1 of @thm:trnc-connected-induction applies to this family along the $(n-1)$-connected map $\hat a_0 : \mathbf{1} \to A$.

## Joins

::: theorem thm:trnc-join-connectivity (Connectivity of a join) {lean="none: Lean has no higher inductive types, and its types are sets up to the proof irrelevant equality of Prop, so the join and its connectivity have no counterpart there"}
Let $n, m \ge -2$, and let $A, B : \mathcal{U}_i$ with $A$ $n$-connected and $B$ $m$-connected. Then $A * B$ is $(n + m + 2)$-connected. The proof uses function extensionality for $\mathcal{U}_i$.
:::

We use the converse half of @cor:trnc-connected-constant. So we show that $\mathrm{const} : Y \to (A * B \to Y)$ is an equivalence for each $(n+m+2)$-type $Y : \mathcal{U}_i$. A map out of $A * B$ is a pair of maps $h$ and $k$ with paths $h(a) = k(b)$. We first fix $k$. For each $a$ the remaining data form a fiber of $Y \to (B \to Y)$, an $n$-type by @lem:trnc-precompose, and then the connectivity of $A$ removes the dependence on $a$.

::: proof
Put $K := n + m + 2$, fix a $K$-type $Y : \mathcal{U}_i$, and let $c_B : Y \to (B \to Y)$, $c_B(y) := \lambda b.\, y$.

Step 1: the fibers of $c_B$ are $n$-types. The map $B \to \mathbf{1}$ is $m$-connected, since $B$ is $m$-connected. Apply part 1 of @lem:trnc-precompose to it and to the constant family $Y$ over $\mathbf{1}$, a family of $K$-types with $K \ge m$. So $\mathrm{pre} : (\mathbf{1} \to Y) \to (B \to Y)$ is $(K - m - 2)$-truncated, that is, $n$-truncated. Let $\psi(y) := \lambda t.\, y$, an equivalence $Y \simeq (\mathbf{1} \to Y)$ by part 2 of @cor:uafe-universal-dependent. Then $\mathrm{pre} \circ \psi \equiv c_B$. The fact on squares before the proof of @lem:trnc-precompose, with $\alpha := \psi$ and $\beta := \mathrm{id}$, shows that $c_B$ is $n$-truncated. Write $F(k) := \mathrm{fib}_{c_B}(k)$.

Step 2: a chain of equivalences. We have
$$ \begin{aligned} (A * B \to Y) &\simeq \textstyle\sum_{k : B \to Y} \sum_{h : A \to Y} \prod_{a, b} \bigl(h(a) = k(b)\bigr) \\ &\simeq \textstyle\sum_{k} \prod_{a} \sum_{y : Y} \prod_{b} \bigl(y = k(b)\bigr) \simeq \textstyle\sum_{k} \bigl(A \to F(k)\bigr) \\ &\simeq \textstyle\sum_{k} F(k) \simeq Y. \end{aligned} $$
The first step is part 1 of @prop:hits-joins-maps, with the order of $h$ and $k$ swapped. The second is @prop:uafe-choice in each fiber, with @thm:eqvt-total. The third uses $\mathrm{happly} : (c_B(y) = k) \simeq \prod_b (y = k(b))$ of @thm:uafe-funext, with @thm:eqvt-total and @cor:uafe-pi-fibrewise. The fourth is the inverse of $\mathrm{const} : F(k) \simeq (A \to F(k))$, from @cor:trnc-connected-constant, since $A$ is $n$-connected and $F(k)$ is an $n$-type. The last is @prop:eqvt-total-fibres.

Step 3: the chain is $\mathrm{const}$. Let $e : Y \to (A * B \to Y)$ be the inverse of the chain, an equivalence. Follow $y$ from the right. It goes to $(c_B(y), (y, \mathrm{refl}))$, then to $(c_B(y), \lambda a.\, (y, \mathrm{refl}))$ and $(c_B(y), \lambda a.\, (y, \lambda b.\, \mathrm{refl}))$, and then to the triple $(\lambda a.\, y, \lambda b.\, y, \lambda a.\, \lambda b.\, \mathrm{refl})$ of maps and paths. The map of @prop:hits-joins-maps sends $\mathrm{const}(y)$ to the triple with the paths $\mathrm{ap}_{\mathrm{const}(y)}(\mathrm{glue}(a, b))$. Each is $\mathrm{refl}_y$, by path induction: $\mathrm{ap}$ of a constant map sends each path to $\mathrm{refl}$. Function extensionality makes the two triples equal. So $e(y) = \mathrm{const}(y)$, and $\mathrm{const}$ is an equivalence by @lem:eqvt-homotopic-equivalence. @cor:trnc-connected-constant ends the proof.
:::

The proof starts at $n = m = -2$, and the low cases match the examples that we can check.

1. Let $n = m = -2$. The claim is that $A * B$ is $(-2)$-connected, which holds for every type.
2. Let $A$ be $n$-connected and $B := \mathbf{0}$, which is $(-2)$-connected and not $(-1)$-connected. The claim is that $A * \mathbf{0}$ is $n$-connected, and the bound is exact, since $A * \mathbf{0} \simeq A$. Indeed, the induction of @def:hits-pushout into the constant family $A$, with $\mathrm{id}_A$ and the empty map on $\mathbf{0}$, gives $g : A * \mathbf{0} \to A$ with $g(\mathrm{inl}(a)) \equiv a$. Induction gives $\mathrm{inl}(g(z)) = z$: take $\mathrm{refl}$ at $\mathrm{inl}(a)$, and the cases $\mathrm{inr}(b)$ and $\mathrm{glue}(a, b)$ have $b : \mathbf{0}$.
3. Let $A := B := \mathbf{0}$. The bound is $-2$, and it is exact. The same induction, into the constant family $\mathbf{0}$ with the empty map on both sides, gives a map $A * B \to \mathbf{0}$, so $A * B$ is not $(-1)$-connected.
4. Let $A$ and $B$ be merely inhabited, so $n = m = -1$. Then $A * B$ is $0$-connected. For $A := B := \mathbf{2}$ the join is $\Sigma \mathbf{2}$ by @prop:hits-join-two, that is, the circle (@thm:hits-circle-suspension). It is $0$-connected and not $1$-connected, by @ex:trnc-circle-truncations.

## Spheres

::: corollary cor:trnc-spheres (Suspensions and spheres) {lean="none: Lean has no higher inductive types, and its types are sets up to the proof irrelevant equality of Prop, so the spheres and their connectivity have no counterpart there"}

1. Let $n \ge -2$ and let $A : \mathcal{U}_i$ be $n$-connected. Then $\Sigma A$ is $(n+1)$-connected.
2. For each $n \ge 0$ the sphere $S^n$ is $(n-1)$-connected.

The proof uses function extensionality for $\mathcal{U}_i$, and for $\mathcal{U}_0$ in part 2.
:::

::: proof
Part 1. The type $\mathbf{2}$ is $(-1)$-connected, since $\lvert 0_{\mathbf{2}} \rvert$ is an element of $\lVert \mathbf{2} \rVert$. By @thm:trnc-join-connectivity, $\mathbf{2} * A$ is $(-1 + n + 2)$-connected, that is, $(n+1)$-connected. By @prop:hits-join-two, $\Sigma A \simeq \mathbf{2} * A$. Part 3 of @lem:trnc-functor gives $\lVert \Sigma A \rVert_{n+1} \simeq \lVert \mathbf{2} * A \rVert_{n+1}$, and part 2 of @thm:ntyp-closure makes the left side contractible.

Part 2, by induction on $n$. For $n = 0$, $S^0 \equiv \mathbf{2}$ is $(-1)$-connected. For $n = 1$, part 1 shows that $\Sigma \mathbf{2}$ is $0$-connected. The circle is not defined as $\Sigma \mathbf{2}$, so we use the equivalence $S^1 \simeq \Sigma \mathbf{2}$ of @thm:hits-circle-suspension and @lem:trnc-functor as in part 1. For $n \ge 1$, $S^{n+1} \equiv \Sigma S^n$ by @def:hits-spheres. The sphere $S^n$ is $(n-1)$-connected by the hypothesis of induction, so part 1 makes $S^{n+1}$ $n$-connected.
:::

The case $n = 1$ repeats the first half of @ex:trnc-circle-truncations by another route. The bound is exact for $n = 0$ and $n = 1$: $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ by @cor:trnc-of-ntype, and $S^1$ is not $1$-connected. For $n \ge 2$ the claim that $S^n$ is not $n$-connected needs a homotopy group, and Chapter 10 proves it.

::: example ex:trnc-join-table (Joins of spheres up to dimension 3)
Let $0 \le m, n \le 3$. The sphere $S^m$ is $(m-1)$-connected and $S^n$ is $(n-1)$-connected, by @cor:trnc-spheres. All spheres lie in $\mathcal{U}_0$, so @thm:trnc-join-connectivity applies, and $S^m * S^n$ is $(m + n)$-connected. @fig:trnc-join shows the sixteen values. By @cor:hits-join-of-spheres, $S^m * S^n \simeq S^{m+n+1}$, and @cor:trnc-spheres says that $S^{m+n+1}$ is $(m+n)$-connected. So the two routes give the same value. For $m = n = 1$ both say that $S^1 * S^1 \simeq S^3$ is $2$-connected.

The Go function `JoinTable` in `examples/F11/truncation` computes the table and compares each entry with the connectivity $m + n$ of $S^{m+n+1}$. This finite computation checks the arithmetic of the two routes. It says nothing about the types themselves, and it does not show that the bound is exact.

The function `FirstHomology` computes with a space and not only with the bound. It takes a finite complex and returns the first degree in which its reduced homology mod 2 is not zero. The join of the boundaries of two simplices is a finite model of $S^m * S^n$. For it this degree is $m + n + 1$ in all sixteen cases, one more than the connectivity in the table. Homology does not give connectivity by itself: in classical topology one also needs a trivial fundamental group. A finite model is an example, and it proves no theorem of type theory.
:::

::: figure fig:trnc-join {fig=f11-trnc-join width=0.7}
The connectivity of $S^m * S^n$ for $0 \le m, n \le 3$, from @thm:trnc-join-connectivity. The entry in row $m$ and column $n$ is $m + n$, and the darker cells have the higher values. The entry is the connectivity of $S^{m+n+1}$.
:::

```go file=examples/F11/truncation/truncation.go region=join
// SphereConnectivity returns n-1, the connectivity of the sphere S^n by
// cor:trnc-spheres.
func SphereConnectivity(n int) int { return n - 1 }

// JoinBound returns n+m+2, the connectivity of a join of an n-connected
// and an m-connected type by thm:trnc-join-connectivity.
func JoinBound(n, m int) int { return n + m + 2 }

// JoinTable returns the connectivity of S^m * S^n from the join theorem,
// for 0 <= m, n < size. It also reports whether each entry equals the
// connectivity of S^(m+n+1).
func JoinTable(size int) ([][]int, bool) {
    t := make([][]int, size)
    agree := true
    for m := range size {
        t[m] = make([]int, size)
        for n := range size {
            t[m][n] = JoinBound(SphereConnectivity(m), SphereConnectivity(n))
            if t[m][n] != SphereConnectivity(m+n+1) {
                agree = false
            }
        }
    }
    return t, agree
}
```

::: check chk:trnc-connectivity

1. The type $\mathbf{1}$ is $n$-connected for every $n$. What does @thm:trnc-join-connectivity say about $\mathbf{1} * B$?
2. In part 1 of @lem:trnc-precompose with $k = n$, at what level is $\mathrm{pre}_f$ truncated?
3. Why does the proof of @cor:trnc-spheres need @thm:hits-circle-suspension for $n = 1$?
:::
