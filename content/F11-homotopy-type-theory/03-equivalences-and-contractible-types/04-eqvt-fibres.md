---
title: Fibers
---

For a map of finite sets the preimage $f^{-1}(b)$ of a point $b$ is the set of all $x$ with $f(x) = b$. In type theory the equation $f(x) = b$ is a type of paths, so the preimage becomes a Σ-type that keeps the path together with the point. This section defines it and proves two rules for it.

## The fibers of a map of finite sets

::: example ex:eqvt-fin-fibres (A map from Fin(4) to Fin(3))
Let $f : \mathrm{Fin}(4) \to \mathrm{Fin}(3)$ have the values $f(0) := 0$, $f(1) := 2$, $f(2) := 0$ and $f(3) := 0$. @fig:eqvt-fibre draws the points of $\mathrm{Fin}(4)$ in columns above their images. The preimage of $0$ is $\{0, 2, 3\}$, the preimage of $1$ is empty, and the preimage of $2$ is $\{1\}$. The sizes are $3$, $0$ and $1$, and their sum is $4$, the size of $\mathrm{Fin}(4)$.

In type theory the column above $b$ is the type $\sum_{x : \mathrm{Fin}(4)} (f(x) = b)$, a sum of four path types in $\mathrm{Fin}(3)$. Apply @thm:pths-coproduct once for each letter $\mathrm{inl}$, and its mirror form for $\mathrm{inr}$. Then a path type $i = j$ in $\mathrm{Fin}(n)$ is equivalent to $\mathbf{0}$ when $i$ and $j$ have different names. It is equivalent to $\star = \star$ when they have the same name. The type $\star = \star$ is contractible (@sec:eqvt-contractible). So the column above $0$ has one element up to paths for each of $x = 0, 2, 3$, and the column above $1$ is a sum of four empty types.
:::

::: figure fig:eqvt-fibre {fig=f11-eqvt-fibre width=0.7}
The map $f : \mathrm{Fin}(4) \to \mathrm{Fin}(3)$ with the values $0, 2, 0, 0$. The bottom row is $\mathrm{Fin}(3)$. Above each point $b$ stands its fiber, the points $x$ with $f(x) = b$: three points above $0$, none above $1$ and one above $2$. The arrows go from each point down to its image.
:::

## The definition

::: definition def:eqvt-fibre (Homotopy fiber) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to B$ and $b : B$. The **homotopy fiber** of $f$ over $b$ is the type
$$\mathrm{fib}_f(b) := \sum_{x : A} \bigl(f(x) = b\bigr).$$
:::

We say "fiber" for short. An element of $\mathrm{fib}_f(b)$ is a pair $(x, p)$ of a point $x : A$ and a path $p : f(x) = b$. Two elements can have the same point $x$ and different paths. For example, let $A := \mathbf{1}$ and $f(\star) := b$. Then $\mathrm{fib}_f(b)$ has one element $(\star, p)$ for each loop $p : b = b$.

The next lemma gives paths in a fiber. A path from $(x, p)$ to $(x', p')$ needs a path $\gamma : x = x'$ of the points and a path that compares $p$ with $p'$ along $\gamma$.

::: lemma lem:eqvt-fibre-paths (Paths in a fiber) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to B$, $b : B$ and $(x, p), (x', p') : \mathrm{fib}_f(b)$. Each pair of a path $\gamma : x = x'$ and a path $\theta : p = \mathrm{ap}_f(\gamma) \bullet p'$ gives a path $(x, p) = (x', p')$ in $\mathrm{fib}_f(b)$.
:::

::: proof
We fix $x$ and $p$ and use based path induction on $\gamma$, with $x'$ free. The motive is
$$C(x', \gamma) := \prod_{p' : f(x') = b} \Bigl(\bigl(p = \mathrm{ap}_f(\gamma) \bullet p'\bigr) \to \bigl((x, p) = (x', p')\bigr)\Bigr).$$
In the case $x' \equiv x$ and $\gamma \equiv \mathrm{refl}_x$, we have $\mathrm{ap}_f(\gamma) \equiv \mathrm{refl}$, so $\theta : p = \mathrm{refl} \bullet p'$. The unit law $\mathrm{lu}_{p'} : \mathrm{refl} \bullet p' = p'$ of @def:pths-concatenation gives $\theta \bullet \mathrm{lu}_{p'} : p = p'$. Then $\mathrm{ap}$ of the map $q \mapsto (x, q)$ on this path is a path $(x, p) = (x, p')$.
:::

The map of the lemma has an inverse with two homotopies [@hottbook2013, Lemma 4.2.5]. It is the form of @thm:pths-sigma-paths for the family $z \mapsto (f(z) = b)$: transport in this family is $u \mapsto \mathrm{ap}_f(\gamma)^{-1} \bullet u$ (@exr:pths-transport-fixed-end), and @prop:pths-cancel moves $\mathrm{ap}_f(\gamma)$ to the other side. We need only the map.

## Two rules for fibers

Chapter 1 drew the Σ-type $\sum_{x : \mathrm{Fin}(4)} \mathrm{Fin}(x)$ as columns above the points of $\mathrm{Fin}(4)$. The column above $3$ is $\mathrm{Fin}(3)$. The first projection sends each pair to the point below it, so its fiber over $3$ should be the column $\mathrm{Fin}(3)$. The first rule says this in general.

::: proposition prop:eqvt-fibre-projection (Fibers of a projection) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $B : A \to \mathcal{U}$, let $\mathrm{pr}_1 : \sum_{x : A} B(x) \to A$ be the first projection, and let $a : A$. The maps
$$\varphi(((x, u), p)) := \mathrm{transport}^B(p, u), \qquad \psi(v) := ((a, v), \mathrm{refl}_a)$$
between $\mathrm{fib}_{\mathrm{pr}_1}(a)$ and $B(a)$ satisfy $\varphi(\psi(v)) \equiv v$, and there is a homotopy $\psi \circ \varphi \sim \mathrm{id}$. So $\mathrm{fib}_{\mathrm{pr}_1}(a) \simeq B(a)$.
:::

::: proof
An element of $\mathrm{fib}_{\mathrm{pr}_1}(a)$ is a pair of $(x, u)$ with $u : B(x)$ and a path $p : x = a$. So $\varphi$ is well typed. For $v : B(a)$ we have $\varphi(\psi(v)) \equiv \mathrm{transport}^B(\mathrm{refl}_a, v) \equiv v$ by the computation rule of transport, so $v \mapsto \mathrm{refl}_v$ is a homotopy $\varphi \circ \psi \sim \mathrm{id}$.

For the other homotopy we need $((a, \mathrm{transport}^B(p, u)), \mathrm{refl}_a) = ((x, u), p)$ for all $x$, $u$ and $p : x = a$. The end $a$ is fixed here, so we let it move and prove more. For $y : A$ the fiber of $\mathrm{pr}_1$ over $y$ makes sense, and we use path induction on $p$ with the motive
$$D(x, y, p) := \prod_{u : B(x)} \Bigl(\bigl((y, \mathrm{transport}^B(p, u)), \mathrm{refl}_y\bigr) = \bigl((x, u), p\bigr)\Bigr).$$
In the case $y \equiv x$ and $p \equiv \mathrm{refl}_x$, both sides are $((x, u), \mathrm{refl}_x)$, and $\mathrm{refl}$ proves the goal. At $y := a$ we get the homotopy $\psi \circ \varphi \sim \mathrm{id}$. So $\psi$ with the two homotopies is an inverse with two homotopies for $\varphi$, and part 2 of @lem:eqvt-biinv-inverse gives an element of $\mathrm{biinv}(\varphi)$.
:::

For the map $f$ of @ex:eqvt-fin-fibres the fibers have $3$, $0$ and $1$ elements, and the sum is the size of the domain. The second rule says that the fibers of each map fill its domain.

::: proposition prop:eqvt-total-fibres (The fibers fill the domain) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to B$. The maps
$$\alpha((b, (x, p))) := x, \qquad \beta(x) := \bigl(f(x), (x, \mathrm{refl}_{f(x)})\bigr)$$
between $\sum_{b : B} \mathrm{fib}_f(b)$ and $A$ satisfy $\alpha(\beta(x)) \equiv x$, and there is a homotopy $\beta \circ \alpha \sim \mathrm{id}$. So $\sum_{b : B} \mathrm{fib}_f(b) \simeq A$.
:::

::: proof
The first equation holds by the computation rule of the projection. For the second we need $(f(x), (x, \mathrm{refl}_{f(x)})) = (b, (x, p))$ for all $b : B$, $x : A$ and $p : f(x) = b$. We fix $x$ and use based path induction on $p$, which starts at $f(x)$, with $b$ free. The motive is $C(b, p) := ((f(x), (x, \mathrm{refl}_{f(x)})) = (b, (x, p)))$. In the case $b \equiv f(x)$ and $p \equiv \mathrm{refl}_{f(x)}$ the two sides agree, and $\mathrm{refl}$ proves it. So $\beta$ with the two homotopies is an inverse with two homotopies for $\alpha$, and part 2 of @lem:eqvt-biinv-inverse gives an element of $\mathrm{biinv}(\alpha)$.
:::

Both proofs use the same method. A path with a fixed end is part of a pair with a free end, and based path induction moves the free end.

::: check chk:eqvt-fibres

1. List the fibers of $f : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ with the values $1, 1, 0$.
2. Let $f : \mathbf{1} \to B$ with $f(\star) := b$. Why is $\mathrm{fib}_f(b)$ equivalent to the type of loops $b = b$?
3. In the proof of @prop:eqvt-total-fibres, why do we induct on $p$ and not on the point $x$?
:::
