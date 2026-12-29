---
title: Homotopy pullbacks
---

For maps of sets $f : A \to C$ and $g : B \to C$, the fiber product is the set of pairs $(a, b)$ with $f(a) = g(b)$. In type theory the equation becomes a path, and we keep it as part of the data. This section defines the resulting type, says when a square of types is a pullback, and gives two tests for it.

## The pullback of two maps

::: example ex:eqvt-fin-pullback (A pullback of finite sets)
Let $f, g : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ have the values $f = (0, 1, 1)$ and $g = (1, 1, 0)$. A pair $(a, b)$ with $f(a) = g(b)$ has either the common value $0$, with $a = 0$ and $b = 2$, or the common value $1$, with $a \in \{1, 2\}$ and $b \in \{0, 1\}$. So there are $1 \cdot 1 + 2 \cdot 2 = 5$ pairs. In general the number of pairs is $\sum_{c} |f^{-1}(c)| \cdot |g^{-1}(c)|$. @fig:eqvt-pullback draws the five pairs as points of a grid.
:::

::: definition def:eqvt-pullback (Homotopy pullback) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to C$ and $g : B \to C$. The **homotopy pullback** of $f$ and $g$ is the type
$$A \times_C B := \sum_{a : A} \sum_{b : B} \bigl(f(a) = g(b)\bigr),$$
with the projections $\pi_1((a, b, \alpha)) := a$ and $\pi_2((a, b, \alpha)) := b$ and the homotopy $\pi((a, b, \alpha)) := \alpha$ from $f \circ \pi_1$ to $g \circ \pi_2$. A *square* over $f$ and $g$ is a type $X$ with maps $p_1 : X \to A$ and $p_2 : X \to B$ and a homotopy $K : f \circ p_1 \sim g \circ p_2$. Its gap map is
$$\mathrm{gap}_K : X \to A \times_C B, \qquad \mathrm{gap}_K(x) := \bigl(p_1(x), p_2(x), K(x)\bigr).$$
The square is a *pullback square* if $\mathrm{gap}_K$ is an equivalence.
:::

The square $(A \times_C B, \pi_1, \pi_2, \pi)$ is a pullback square. Its gap map sends $w$ to $(\mathrm{pr}_1 w, \mathrm{pr}_1(\mathrm{pr}_2 w), \mathrm{pr}_2(\mathrm{pr}_2 w))$, which is $w$ up to a path by @prop:mltt-sigma-eta. So the gap map is homotopic to the identity, and @lem:eqvt-homotopic-equivalence makes it an equivalence. Chapter 4 proves that a pullback square has the universal property of F6 for maps into it.

::: figure fig:eqvt-pullback {fig=f11-eqvt-pullback width=0.75}
The pullback of $f = (0, 1, 1)$ and $g = (1, 1, 0)$ from $\mathrm{Fin}(3)$ to $\mathrm{Fin}(2)$. The points of $A$ lie on the horizontal axis, and the points of $B$ on the vertical axis. The five filled points of the grid are the pairs $(a, b)$ with $f(a) = g(b)$. The fiber of $\pi_1$ over $a = 1$ is the marked column with two points, and it matches the fiber of $g$ over $f(1) = 1$, the two marked points $0$ and $1$ of $B$.
:::

## Pullbacks and fibers

In @fig:eqvt-pullback the column of pairs above $a$ is a copy of the fiber of $g$ over $f(a)$. The first test says that this property characterizes pullback squares. For a square $(X, p_1, p_2, K)$ and $a : A$, define the map of fibers
$$\varphi'_a : \mathrm{fib}_{p_1}(a) \to \mathrm{fib}_g(f(a)), \qquad \varphi'_a((x, \alpha)) := \bigl(p_2(x), K(x)^{-1} \bullet \mathrm{ap}_f(\alpha)\bigr).$$
It is well typed: $\alpha : p_1(x) = a$, so $\mathrm{ap}_f(\alpha) : f(p_1(x)) = f(a)$, and $K(x)^{-1} : g(p_2(x)) = f(p_1(x))$.

::: proposition prop:eqvt-pullback-fibres (Pullbacks have equal fibers) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
A square $(X, p_1, p_2, K)$ over $f : A \to C$ and $g : B \to C$ is a pullback square exactly when $\varphi'_a$ is an equivalence for each $a : A$. That is, an element of $\mathrm{biinv}(\mathrm{gap}_K)$ gives an element of $\mathrm{biinv}(\varphi'_a)$ for each $a$, and conversely.
:::

::: proof
Plan: we write $\varphi'_a$ as a composite of a map $\varphi_a$ that compares the fibers of $p_1$ and $\pi_1$ and a fixed equivalence $\rho_a$. Then we relate $\varphi_a$ to $\mathrm{gap}_K$ by @thm:eqvt-total. Write $P := A \times_C B$.

Step 1 (the standard square). For each $a$ let $\rho_a : \mathrm{fib}_{\pi_1}(a) \to \mathrm{fib}_g(f(a))$ be the map $\varphi'_a$ of the square $(P, \pi_1, \pi_2, \pi)$, so $\rho_a(((a', b, \beta), \alpha)) \equiv (b, \beta^{-1} \bullet \mathrm{ap}_f(\alpha))$. We show that $\rho_a$ is an equivalence. Let $E(a') := \sum_{b : B} (f(a') = g(b))$, so that $P \equiv \sum_{a' : A} E(a')$ and $\pi_1$ is the first projection. By @prop:eqvt-fibre-projection the map $\theta_a(((a', w), \alpha)) := \mathrm{transport}^E(\alpha, w)$ is an equivalence $\mathrm{fib}_{\pi_1}(a) \simeq E(a)$. The map $\nu_a((b, \beta)) := (b, \beta^{-1})$ from $E(a)$ to $\mathrm{fib}_g(f(a))$ has itself, with its domain and codomain exchanged, as an inverse, with homotopies from the law $(\beta^{-1})^{-1} = \beta$. Now $\rho_a \sim \nu_a \circ \theta_a$: by path induction on $\alpha$, with $a$ and $a'$ free, we take $\alpha \equiv \mathrm{refl}$, and both sides compute to $(b, \beta^{-1})$. By part 1 of @prop:eqvt-two-of-three and @lem:eqvt-homotopic-equivalence, $\rho_a$ is an equivalence.

Step 2 (the composite). Let $\varphi_a : \mathrm{fib}_{p_1}(a) \to \mathrm{fib}_{\pi_1}(a)$ be $\varphi_a((x, \alpha)) := (\mathrm{gap}_K(x), \alpha)$. It is well typed, since $\pi_1(\mathrm{gap}_K(x)) \equiv p_1(x)$. Then
$$\rho_a(\varphi_a((x, \alpha))) \equiv \bigl(p_2(x), K(x)^{-1} \bullet \mathrm{ap}_f(\alpha)\bigr) \equiv \varphi'_a((x, \alpha)).$$
Since $\rho_a$ is an equivalence, parts 1 and 2 of @prop:eqvt-two-of-three show that $\varphi'_a$ is an equivalence exactly when $\varphi_a$ is one.

Step 3 (the total spaces). Let $e_X(x) := (p_1(x), (x, \mathrm{refl}))$ and $e_P(w) := (\pi_1(w), (w, \mathrm{refl}))$. These are the maps $\beta$ of @prop:eqvt-total-fibres, so they are equivalences $X \simeq \sum_{a} \mathrm{fib}_{p_1}(a)$ and $P \simeq \sum_{a} \mathrm{fib}_{\pi_1}(a)$. For each $x$,
$$e_P(\mathrm{gap}_K(x)) \equiv \bigl(p_1(x), (\mathrm{gap}_K(x), \mathrm{refl})\bigr) \equiv \mathrm{tot}(\varphi)(e_X(x)).$$
Now we chain the steps. The map $\mathrm{gap}_K$ is an equivalence exactly when $e_P \circ \mathrm{gap}_K$ is one, by parts 1 and 2 of @prop:eqvt-two-of-three. This map is $\mathrm{tot}(\varphi) \circ e_X$, which is an equivalence exactly when $\mathrm{tot}(\varphi)$ is one, by parts 1 and 3. By @thm:eqvt-total this holds exactly when each $\varphi_a$ is an equivalence, and by Step 2 exactly when each $\varphi'_a$ is one.
:::

Two special squares show the definition at work. Let $f : A \to B$ and $b : B$, and let $\hat b : \mathbf{1} \to B$ be the map with value $b$. The fiber $\mathrm{fib}_f(b)$ with the maps $\mathrm{pr}_1$ and $w \mapsto \star$ and the homotopy $K((x, p)) := p$ is a pullback square over $f$ and $\hat b$. Its gap map is $(x, p) \mapsto (x, \star, p)$, and the inverse $(x, t, p) \mapsto (x, p)$ is defined by induction on $t : \mathbf{1}$. Both homotopies are $\mathrm{refl}$ after this induction. So fibers are pullbacks. In the same way, for $a : A$ let $\hat a : \mathbf{1} \to A$ have the value $a$. Then the type $\mathbf{1} \times_A \mathbf{1}$ of $\hat a$ and $\hat a$ is equivalent to $a = a$, by $(s, t, \alpha) \mapsto \alpha$ and induction on $s$ and $t$. So the loop space $\Omega(A, a)$ of @def:pths-loops is a pullback of two points.

## Pasting squares

Squares can be put side by side. Consider two squares
$$\begin{aligned} X \xrightarrow{u} Y \xrightarrow{v} Z, &\qquad p : X \to A, \quad q : Y \to B, \quad r : Z \to C, \\ A \xrightarrow{i} B \xrightarrow{j} C, &\qquad K : i \circ p \sim q \circ u, \quad L : j \circ q \sim r \circ v. \end{aligned}$$
The left square is $(X, p, u, K)$ over $i$ and $q$, and the right square is $(Y, q, v, L)$ over $j$ and $r$. The outer square is $(X, p, v \circ u, M)$ over $j \circ i$ and $r$, with the homotopy
$$M(x) := \mathrm{ap}_j(K(x)) \bullet L(u(x)) : j(i(p(x))) = r(v(u(x))).$$

::: proposition prop:eqvt-pullback-paste (Pasting pullbacks) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
In the situation above, let the right square be a pullback square. Then the left square is a pullback square exactly when the outer square is one.
:::

::: proof
We write $\varphi^L_a$, $\varphi^R_b$ and $\varphi^O_a$ for the maps of fibers of the three squares:
$$\begin{aligned} \varphi^L_a((x, \alpha)) &:= \bigl(u(x), K(x)^{-1} \bullet \mathrm{ap}_i(\alpha)\bigr), \\ \varphi^R_b((y, \beta)) &:= \bigl(v(y), L(y)^{-1} \bullet \mathrm{ap}_j(\beta)\bigr), \\ \varphi^O_a((x, \alpha)) &:= \bigl(v(u(x)), M(x)^{-1} \bullet \mathrm{ap}_{j \circ i}(\alpha)\bigr). \end{aligned}$$
Here $\varphi^L_a : \mathrm{fib}_p(a) \to \mathrm{fib}_q(i(a))$, $\varphi^R_b : \mathrm{fib}_q(b) \to \mathrm{fib}_r(j(b))$ and $\varphi^O_a : \mathrm{fib}_p(a) \to \mathrm{fib}_r(j(i(a)))$.

First we give a homotopy $\varphi^R_{i(a)} \circ \varphi^L_a \sim \varphi^O_a$. Both sides have the first component $v(u(x))$. The second components are
$$L(u(x))^{-1} \bullet \mathrm{ap}_j\bigl(K(x)^{-1} \bullet \mathrm{ap}_i(\alpha)\bigr) \quad \text{and} \quad M(x)^{-1} \bullet \mathrm{ap}_{j \circ i}(\alpha).$$
We use based path induction on $\alpha : p(x) = a$, with $a$ free. For $\alpha \equiv \mathrm{refl}$ the first one computes to $L(u(x))^{-1} \bullet \mathrm{ap}_j(K(x)^{-1})$, and the second one to $(\mathrm{ap}_j(K(x)) \bullet L(u(x)))^{-1}$. By @exr:pths-inverse-concat the second one is $L(u(x))^{-1} \bullet \mathrm{ap}_j(K(x))^{-1}$, and part 2 of @prop:pths-ap-laws gives $\mathrm{ap}_j(K(x)^{-1}) = \mathrm{ap}_j(K(x))^{-1}$. Then $\mathrm{ap}$ of $t \mapsto (v(u(x)), t)$ gives the path of pairs.

Now we chain. By @prop:eqvt-pullback-fibres each $\varphi^R_b$ is an equivalence. The left square is a pullback square exactly when each $\varphi^L_a$ is an equivalence. By parts 1 and 2 of @prop:eqvt-two-of-three, this holds exactly when each $\varphi^R_{i(a)} \circ \varphi^L_a$ is one. By @lem:eqvt-homotopic-equivalence, with the homotopy above and its inverse, this holds exactly when each $\varphi^O_a$ is one. By @prop:eqvt-pullback-fibres again, this holds exactly when the outer square is a pullback square.
:::

## What comes next

This chapter worked inside the rules of Chapter 1, with no axiom. It found the right notion of equivalence, in three forms that give each other. It cannot prove that two equivalent types are equal, or that two homotopic functions are equal. Chapter 4 adds the univalence axiom, which turns an equivalence $A \simeq B$ into a path $A = B$ in a universe. From it Chapter 4 derives function extensionality, and then it proves that each of the three types of data of @sec:eqvt-adjoint has at most one element up to paths.

::: check chk:eqvt-pullbacks

1. Count the pairs in the pullback of $f = (0, 0, 1)$ and $g = (0, 1, 1)$ from $\mathrm{Fin}(3)$ to $\mathrm{Fin}(2)$.
2. In @def:eqvt-pullback, what are the types of $\pi_1$, $\pi_2$ and $\pi$?
3. In the proof of @prop:eqvt-pullback-paste, why does the first component of the homotopy need no path?
:::
