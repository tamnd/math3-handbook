---
title: The proof
---

We keep the pointed $n$-connected type $(X, x_0)$ with $n \ge 0$, the codes of @lem:freu-codes, the section $e$ and the paths $H_1$ and $\beta_{x_1}$ of @sec:freu-codes. @fig:freu-proof shows the results of earlier chapters that the proof uses.

::: figure fig:freu-proof {fig=f11-freu-proof width=0.8}
The results that feed the proof. Chapter 6 gives the suspension and paths over in a family of functions, Chapter 7 gives truncations and connected maps, and Chapter 4 gives univalence. The wedge connectivity lemma and the codes combine them, and the theorem follows. The arrows show the main uses only: the codes and the last step use truncations too.
:::

::: theorem thm:freu-freudenthal (Freudenthal suspension theorem) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so suspensions and connected maps of types have no counterpart there"}
Let $(X, x_0)$ be a pointed type in $\mathcal{U}_i$ that is $n$-connected, with $n \ge 0$. Then the suspension unit map $\sigma : X \to \Omega(\Sigma X, \mathrm{N})$ is $2n$-connected. The map $\mathrm{merid} : X \to (\mathrm{N} = \mathrm{S})$ is $2n$-connected too. The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$, and function extensionality for these two universes.
:::

The proof has four steps.

1. Give each type $\mathrm{Code}_{\mathrm{S}}(q)$ an element $c(q)$, by transport in $\mathrm{Code}$.
2. Compute $c(m_{x_1})$, with univalence and the path $H_1$.
3. Show that each element of $\mathrm{Code}_{\mathrm{S}}(q)$ is equal to $c(q)$, by truncation induction and path induction.
4. Move the result to $\mathrm{Code}_{\mathrm{N}}(u)$ with the equivalence $E_{x_0, u}$.

::: proof
Step 1: the center. Put $c_0 := \lvert (x_0, \sigma_0) \rvert : \mathrm{Code}_{\mathrm{N}}(\mathrm{refl})$. Let $q : \mathrm{N} = \mathrm{S}$. By @lem:freu-codes, $\mathrm{apd}_{\mathrm{Code}}(q)$ is a path over $q$ from $\mathrm{Code}_{\mathrm{N}}$ to $\mathrm{Code}_{\mathrm{S}}$. So $L_q(\mathrm{apd}_{\mathrm{Code}}(q))(\mathrm{refl})$ is a path $\mathrm{Code}_{\mathrm{N}}(\mathrm{refl}) = \mathrm{Code}_{\mathrm{S}}(\mathrm{refl} \bullet q)$. Define
$$ c(q) := \mathrm{transport}^{\mathrm{Code}_{\mathrm{S}}}\Big(\mathrm{lu}_q,\ \mathrm{transport}^{Z \mapsto Z}\big(L_q(\mathrm{apd}_{\mathrm{Code}}(q))(\mathrm{refl}),\ c_0\big)\Big) . $$
This is a definition by two transports for every $q$, with no induction on $q$.

Step 2: the center at a meridian. Let $x_1 : X$ and $q \equiv m_{x_1}$. Apply $\mathrm{happly}$ at $\mathrm{refl}$ to the path of @lem:freu-codes, and then part 1 of @lem:uafe-transport-ua. We get
$$ \mathrm{transport}^{Z \mapsto Z}\big(L_{m_{x_1}}(\mathrm{apd}_{\mathrm{Code}}(m_{x_1}))(\mathrm{refl}),\ c_0\big) = E_{x_1, \mathrm{refl}}(c_0) . $$
We compute the right side in four steps.

1. By @lem:freu-codes, $E_{x_1, \mathrm{refl}}(c_0) \equiv \mathrm{transport}^{v \mapsto \mathrm{Code}_{\mathrm{S}}(v \bullet m_{x_1})}(\sigma_0, e(x_1, x_0))$.
2. The path $H_1(x_1)$ turns this into the transport of $\lvert (x_1, \beta_{x_1}) \rvert$ along $\sigma_0$.
3. By @eq:freu-transport with $h := \mathrm{merid}$ and $k := - \bullet m_{x_1}$, that transport is $\lvert (x_1, \beta_{x_1} \bullet \mathrm{ap}_{- \bullet m_{x_1}}(\sigma_0)) \rvert$.
4. By the definition of $\beta_{x_1}$ and the groupoid laws, the path in it is equal to $\mathrm{lu}_{m_{x_1}}^{-1}$.

So the inner transport in $c(m_{x_1})$ is equal to $\lvert (x_1, \mathrm{lu}_{m_{x_1}}^{-1}) \rvert$. By @eq:freu-transport with $k := \mathrm{id}$, and part 4 of @prop:pths-ap-laws, $c(m_{x_1})$ is equal to $\lvert (x_1, \mathrm{lu}_{m_{x_1}}^{-1} \bullet \mathrm{lu}_{m_{x_1}}) \rvert$, and so to $\lvert (x_1, \mathrm{refl}) \rvert$.

Step 3: the contraction. We show $d = c(q)$ for all $q : \mathrm{N} = \mathrm{S}$ and $d : \mathrm{Code}_{\mathrm{S}}(q)$. For a fixed $q$ these are paths in a $2n$-type, so by truncation induction we may take $d \equiv \lvert (x_1, r) \rvert$ with $r : m_{x_1} = q$. The end $q$ of $r$ is free, so based path induction on $r$ reduces the claim to $q \equiv m_{x_1}$ and $r \equiv \mathrm{refl}$. This is the path of Step 2, read backwards. So each $\mathrm{Code}_{\mathrm{S}}(q) \equiv \lVert \mathrm{fib}_{\mathrm{merid}}(q) \rVert_{2n}$ is contractible, and $\mathrm{merid}$ is $2n$-connected.

Step 4: the fibers of $\sigma$. For $u : \mathrm{N} = \mathrm{N}$, the equivalence $E_{x_0, u}$ of @lem:freu-codes goes from $\mathrm{Code}_{\mathrm{N}}(u) \equiv \lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ to the contractible type $\mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_0})$. By part 2 of @thm:ntyp-closure, $\lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ is contractible. So $\sigma$ is $2n$-connected.

The axioms are those of @lem:freu-codes, and Step 2 uses univalence for $\mathcal{U}_i$ in @lem:uafe-transport-ua.
:::

The family $\mathrm{Code}$ over all of $\Sigma X$ is needed in Step 1 only. A path $q : \mathrm{N} = \mathrm{S}$ need not be a meridian, so the center at $q$ must come from transport along $q$ itself. Step 3 needs only the values $c(m_{x_1})$: once an element $\lvert (x_1, r) \rvert$ is given, path induction moves $q$ to a meridian.

The proof needs the hypothesis $n \ge 0$ in Step 3 of the proof of @lem:freu-codes. The statement of @thm:freu-wedge-connectivity asks for it too, but its proof also works for $n = -1$. For $n = -1$ the claim would be that $\sigma$ is $(-2)$-connected, which holds for every map.

::: check chk:freu-proof

1. Why does Step 1 use transport along $q$ and not path induction on $q$?
2. In Step 3, why may we take $d \equiv \lvert (x_1, r) \rvert$?
3. Which part of the section $e$ does Step 2 use?
:::
