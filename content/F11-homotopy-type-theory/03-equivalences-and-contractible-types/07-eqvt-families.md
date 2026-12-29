---
title: Families of maps and total spaces
---

A family of maps between two families of types gives one map between their total spaces. This section shows that the family consists of equivalences exactly when the total map is an equivalence. Then it applies this to the paths from a point and gets the fundamental theorem of identity types, the tool to find a path type.

## The total map

Let $P, Q : A \to \mathcal{U}$ and let $g : \prod_{x : A} (P(x) \to Q(x))$. We write $g_x$ for $g(x)$. The *total map* of $g$ is
$$\mathrm{tot}(g) : \sum_{x : A} P(x) \to \sum_{x : A} Q(x), \qquad \mathrm{tot}(g)((x, u)) := (x, g_x(u)).$$
It keeps the point $x$ of the base and applies $g_x$ in the column above it, as @fig:eqvt-total shows. The family $g$ is a **fiberwise equivalence** if each $g_x$ is an equivalence.

::: figure fig:eqvt-total {fig=f11-eqvt-total width=0.85}
A family of maps over a base with three points. Above each point $x$ of the base stand the column $P(x)$ on the left and the column $Q(x)$ on the right. The arrows between them draw the map $g_x$, and together they form the map $\mathrm{tot}(g)$ of the total spaces. The fiber of $\mathrm{tot}(g)$ over the point $(1, 0)$, the lowest point of the column $Q(1)$, is marked. It has two points, as the fiber of $g_1$ over $0$ has.
:::

For finite sets the picture says that $\mathrm{tot}(g)$ is a bijection exactly when each $g_x$ is one. Take $A := \mathbf{2}$, $P(0_{\mathbf{2}}) := Q(0_{\mathbf{2}}) := \mathrm{Fin}(2)$, $P(1_{\mathbf{2}}) := Q(1_{\mathbf{2}}) := \mathrm{Fin}(1)$, the swap as $g_{0_{\mathbf{2}}}$ and the identity as $g_{1_{\mathbf{2}}}$. Then $\mathrm{tot}(g)$ exchanges $(0_{\mathbf{2}}, 0)$ and $(0_{\mathbf{2}}, 1)$ and fixes $(1_{\mathbf{2}}, 0)$. The fiber of $\mathrm{tot}(g)$ over a point $(x, v)$ consists of pairs with first component $x$, so it is a copy of the fiber of $g_x$ over $v$. The next lemma proves this in type theory.

::: lemma lem:eqvt-fibres-agree (The fibers of a total map) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $g : \prod_{x : A} (P(x) \to Q(x))$, $x : A$ and $v : Q(x)$. Then $\mathrm{fib}_{\mathrm{tot}(g)}((x, v)) \simeq \mathrm{fib}_{g_x}(v)$, by maps $\psi$ and $\varphi$ that send $((x, u), \mathrm{refl})$ and $(u, \mathrm{refl})$ to each other.
:::

::: proof
We define $\varphi$ and $\psi$ over every $w : \sum_{x : A} Q(x)$, so that the ends of the paths are free.

The map $\varphi_w : \mathrm{fib}_{g_{\mathrm{pr}_1 w}}(\mathrm{pr}_2 w) \to \mathrm{fib}_{\mathrm{tot}(g)}(w)$ is defined by Σ-elimination on $w \equiv (x, v)$:
$$\varphi_{(x, v)}((u, p)) := \bigl((x, u), \mathrm{ap}_{\iota_x}(p)\bigr), \qquad \iota_x(q) := (x, q).$$
It is well typed, since $p : g_x(u) = v$ gives $\mathrm{ap}_{\iota_x}(p) : (x, g_x(u)) = (x, v)$, and $(x, g_x(u)) \equiv \mathrm{tot}(g)((x, u))$.

The map $\psi_w$ goes the other way. An element of $\mathrm{fib}_{\mathrm{tot}(g)}(w)$ is a pair of $(x', u)$ and a path $e : (x', g_{x'}(u)) = w$. We fix $(x', u)$ and use based path induction on $e$, with $w$ free, and the motive $C(w, e) := \mathrm{fib}_{g_{\mathrm{pr}_1 w}}(\mathrm{pr}_2 w)$. In the case $e \equiv \mathrm{refl}$ we put $\psi(((x', u), \mathrm{refl})) := (u, \mathrm{refl}_{g_{x'}(u)})$.

First homotopy: $\psi(\varphi((u, p))) = (u, p)$ for $p : g_x(u) = v$. By based path induction on $p$, with $v$ free, we take $p \equiv \mathrm{refl}$. Then $\varphi((u, \mathrm{refl})) \equiv ((x, u), \mathrm{refl})$, since $\mathrm{ap}$ of $\mathrm{refl}$ is $\mathrm{refl}$, and $\psi$ of this is $(u, \mathrm{refl})$ by the computation rule. So $\mathrm{refl}$ proves it.

Second homotopy: $\varphi(\psi(t)) = t$ for $t \equiv ((x', u), e)$. By based path induction on $e$, with $w$ free, we take $e \equiv \mathrm{refl}$. Both sides compute to $((x', u), \mathrm{refl})$, and $\mathrm{refl}$ proves it. So $\varphi_w$ is an inverse with two homotopies for $\psi_w$, and @lem:eqvt-biinv-inverse gives the equivalence.
:::

::: theorem thm:eqvt-total (Fiberwise and total equivalences) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $g : \prod_{x : A} (P(x) \to Q(x))$.

1. If each $g_x$ is an equivalence, then $\mathrm{tot}(g)$ is an equivalence.
2. If $\mathrm{tot}(g)$ is an equivalence, then each $g_x$ is an equivalence.
:::

::: proof
Both parts go through contractible fibers, by the cycle of @sec:eqvt-adjoint.

Part 1. Each $g_x$ is a contractible map. Let $w : \sum_{x : A} Q(x)$, and by Σ-elimination let $w \equiv (x, v)$. The fiber $\mathrm{fib}_{g_x}(v)$ is contractible. By @lem:eqvt-fibres-agree the fiber $\mathrm{fib}_{\mathrm{tot}(g)}((x, v))$ is a retract of it, with $s := \psi$, $r := \varphi$ and the second homotopy of the lemma. So it is contractible by @prop:eqvt-retract-contractible. Hence $\mathrm{tot}(g)$ is a contractible map, and part 2 of @thm:eqvt-contractible-fibres makes it bi-invertible.

Part 2. Now $\mathrm{tot}(g)$ is a contractible map. Let $x : A$ and $v : Q(x)$. The fiber $\mathrm{fib}_{g_x}(v)$ is a retract of the contractible type $\mathrm{fib}_{\mathrm{tot}(g)}((x, v))$, with $s := \varphi$, $r := \psi$ and the first homotopy of the lemma. So it is contractible. Hence $g_x$ is a contractible map, and so it is bi-invertible.
:::

The theorem needs a family of maps over the identity of $A$. Two families can have equivalent total spaces and still have no family of maps between them at all. @exr:eqvt-total-counterexample gives such a pair over $\mathbf{2}$.

## The fundamental theorem of identity types

Fix $a : A$, a family $B : A \to \mathcal{U}$ and an element $b : B(a)$. Transport of $b$ gives a canonical family of maps
$$\kappa : \prod_{x : A} \bigl((a = x) \to B(x)\bigr), \qquad \kappa_x(p) := \mathrm{transport}^B(p, b).$$
It sends $\mathrm{refl}_a$ to $b$ by a judgement. A *family of maps that sends $\mathrm{refl}$ to $b$* is a pair of a family $h : \prod_{x : A} ((a = x) \to B(x))$ and a path $h_a(\mathrm{refl}_a) = b$. Each such pair agrees with $\kappa$ up to a homotopy. For $p : a = x$ we get $h_x(p) = \kappa_x(p)$ by based path induction on $p$. In the case $p \equiv \mathrm{refl}_a$ the given path $h_a(\mathrm{refl}_a) = b \equiv \kappa_a(\mathrm{refl}_a)$ proves it.

::: theorem thm:eqvt-fundamental-identity (Fundamental theorem of identity types) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $a : A$, $B : A \to \mathcal{U}$ and $b : B(a)$. Each of the following three statements gives the other two.

1. For each family of maps $h$ that sends $\mathrm{refl}$ to $b$, each $h_x : (a = x) \to B(x)$ is an equivalence.
2. The type $\sum_{x : A} B(x)$ is contractible.
3. For each $C : \prod_{x : A} (B(x) \to \mathcal{U})$ and each $c : C(a, b)$ there is $s : \prod_{x : A} \prod_{u : B(x)} C(x, u)$ with a path $s(a, b) = c$.
:::

Statement 3 is the rule of based path induction for $B$ in place of the paths from $a$, with one change. Its computation rule $s(a, b) = c$ holds only up to a path, while the rule of @thm:mltt-based-induction is a judgement. The theorem is the **fundamental theorem of identity types**. To prove $(a = x) \simeq B(x)$ for all $x$, it is enough to contract the type $\sum_{x : A} B(x)$.

::: proof
We prove statement 1 ⇒ 2 ⇒ 3 ⇒ 2 ⇒ 1 and give the data of each step.

1 ⇒ 2. Apply statement 1 to $\kappa$ with the path $\mathrm{refl}_b$. Each $\kappa_x$ gets an inverse $\lambda_x$ with homotopies $\eta_x$ and $\varepsilon_x$, by part 1 of @lem:eqvt-biinv-inverse. Then $\sum_{x : A} B(x)$ is a retract of $\mathrm{singl}(a)$, with $s((x, u)) := (x, \lambda_x(u))$, $r := \mathrm{tot}(\kappa)$ and the homotopy $(x, u) \mapsto \mathrm{ap}_{\iota_x}(\varepsilon_x(u))$, where $\iota_x(u) := (x, u)$ as before. By @prop:eqvt-singleton and @prop:eqvt-retract-contractible it is contractible, with the center $r((a, \mathrm{refl}_a)) \equiv (a, b)$.

2 ⇒ 3. Let $K$ be a contraction of $\sum_{x : A} B(x)$, and put $K'(w) := K((a, b))^{-1} \bullet K(w)$. Then $K'(w) : (a, b) = w$, and the inverse law gives a path $\ell : K'((a, b)) = \mathrm{refl}$. Let $\hat C((x, u)) := C(x, u)$ and
$$s(x, u) := \mathrm{transport}^{\hat C}\bigl(K'((x, u)), c\bigr).$$
Then $\mathrm{ap}$ of $q \mapsto \mathrm{transport}^{\hat C}(q, c)$ on $\ell$ is a path $s(a, b) = \mathrm{transport}^{\hat C}(\mathrm{refl}, c) \equiv c$.

3 ⇒ 2. Take $C(x, u) := ((a, b) = (x, u))$ and $c := \mathrm{refl}_{(a, b)}$. Statement 3 gives $s(x, u) : (a, b) = (x, u)$ for all $x$ and $u$, and by Σ-elimination this is a contraction with the center $(a, b)$.

2 ⇒ 1. The map $\mathrm{tot}(\kappa) : \mathrm{singl}(a) \to \sum_{x : A} B(x)$ goes between two contractible types. Each such map $f : X \to Y$ is an equivalence. Let $(c_X, K_X)$ and $(c_Y, K_Y)$ be centers and contractions, and let $g$ be the constant map with value $c_X$. Then $K_X(x) : g(f(x)) = x$, and $K_Y(f(c_X))^{-1} \bullet K_Y(y) : f(g(y)) = y$. So $\mathrm{tot}(\kappa)$ is an equivalence, and part 2 of @thm:eqvt-total makes each $\kappa_x$ an equivalence. Let $h$ be a family of maps that sends $\mathrm{refl}$ to $b$. It agrees with $\kappa$ up to a homotopy, by the paragraph before the theorem, so each $h_x$ is an equivalence by @lem:eqvt-homotopic-equivalence.
:::

::: example ex:eqvt-nat-codes (The codes of the natural numbers again)
Chapter 2 proved $(m = n) \simeq \mathrm{code}(m, n)$ with the encode-decode method of @lem:pths-encode-decode (@prop:pths-nat-codes). That proof defines $\mathrm{decode}$ and proves (E1) and (E2). Here we fix $m$ and use statement 2 with $B := \mathrm{code}(m, -)$ and $b := r(m)$. Then $\kappa_n(p) \equiv \mathrm{encode}_m(n, p)$, and the theorem makes each $\mathrm{encode}_m(n, -)$ an equivalence. We only need to contract $\sum_{n : \mathbb{N}} \mathrm{code}(m, n)$ with the center $(m, r(m))$, by induction on $m$.

For $m \equiv 0$, the center is $(0, \star)$. For $(n, c)$ we use induction on $n$. If $n \equiv 0$, then $c : \mathbf{1}$, and by induction on $c$ we take $c \equiv \star$ and use $\mathrm{refl}$. If $n \equiv \mathrm{succ}(n')$, then $c : \mathbf{0}$, and the eliminator of $\mathbf{0}$ gives the path.

For $m \equiv \mathrm{succ}(m')$, the type $\sum_{n} \mathrm{code}(\mathrm{succ}(m'), n)$ is a retract of $\sum_{n} \mathrm{code}(m', n)$. Put $\rho((n, c)) := (\mathrm{succ}(n), c)$, which is well typed since $\mathrm{code}(\mathrm{succ}(m'), \mathrm{succ}(n)) \equiv \mathrm{code}(m', n)$. Define $\sigma$ by cases on the first component: $\sigma((0, c))$ comes from the eliminator of $\mathbf{0}$, and $\sigma((\mathrm{succ}(n), c)) := (n, c)$. Then $\rho(\sigma((\mathrm{succ}(n), c))) \equiv (\mathrm{succ}(n), c)$, and the case $0$ is empty. By the induction hypothesis and @prop:eqvt-retract-contractible the type is contractible, with the center $(\mathrm{succ}(m'), r(m'))$.

The two proofs use the same family and the same center. This proof needs no $\mathrm{decode}$, because the theorem makes the inverse from the contraction.
:::

::: check chk:eqvt-families

1. Let $g_x := \mathrm{id}_{P(x)}$ for each $x$. What is $\mathrm{tot}(g)$?
2. In statement 3 of @thm:eqvt-fundamental-identity, take $B(x) := (a = x)$ and $b := \mathrm{refl}_a$. Which rule of Chapter 1 do you get, and what changes?
3. Use the theorem to prove that $\kappa_x$ is an equivalence for $B(x) := (a = x)$ and $b := \mathrm{refl}_a$. What is $\kappa_x(p)$ here?
:::
