---
title: Going down and dimension
---

Chapter 5 defined going down for an extension $A \subseteq B$ (@def:intx-lying-over). For any ring map $\varphi : A \to B$ we say in the same way that a prime $\mathfrak{q}$ of $B$ lies over $\mathfrak{p} = \varphi^{-1}(\mathfrak{q})$. The map $\varphi$ has going down when the following holds. For primes $\mathfrak{p}' \subseteq \mathfrak{p}$ of $A$ and a prime $\mathfrak{q}$ of $B$ over $\mathfrak{p}$ there is a prime $\mathfrak{q}' \subseteq \mathfrak{q}$ of $B$ over $\mathfrak{p}'$. In @thm:intx-going-down this came from an integrally closed base. Flatness gives it with no condition on the rings.

::: theorem thm:flt-going-down (Flat maps have going down)
Every flat ring map $\varphi : A \to B$ has going down. More generally, let $\mathfrak{p}_0 \subseteq \mathfrak{p}_1 \subseteq \dots \subseteq \mathfrak{p}_n$ be primes of $A$ and $\mathfrak{q}_n$ a prime of $B$ over $\mathfrak{p}_n$. Then there are primes $\mathfrak{q}_0 \subseteq \mathfrak{q}_1 \subseteq \dots \subseteq \mathfrak{q}_n$ of $B$ with $\mathfrak{q}_i$ over $\mathfrak{p}_i$ for all $i$.
:::

::: proof
Let $\mathfrak{p}' \subseteq \mathfrak{p}$ and $\mathfrak{q}$ over $\mathfrak{p}$. By part 3 of @prop:flt-base-change, the local homomorphism $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ is flat. By @cor:flt-local-faithful it is surjective on spectra. So some prime of $B_{\mathfrak{q}}$ lies over $\mathfrak{p}'A_{\mathfrak{p}}$. By @thm:lclz-prime-correspondence it is $\mathfrak{q}'B_{\mathfrak{q}}$ for a prime $\mathfrak{q}' \subseteq \mathfrak{q}$ of $B$. The compositions $A \to A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ and $A \to B \to B_{\mathfrak{q}}$ agree. Contracting along both gives $\varphi^{-1}(\mathfrak{q}') = \mathfrak{p}'$. For a chain, apply this step first to $\mathfrak{p}_{n - 1} \subseteq \mathfrak{p}_n$ and $\mathfrak{q}_n$, then to $\mathfrak{p}_{n - 2} \subseteq \mathfrak{p}_{n - 1}$ and the new prime, and so on (@fig:flt-going-down).
:::

::: lean thm:flt-going-down
:::

::: figure fig:flt-going-down {fig=a7-flt-going-down width=0.8}
Going down for the flat map $k[t] \to k[x, y]$ with $t \mapsto xy$. The chain $(0) \subset (t)$ below and the prime $\mathfrak{q}_1 = (x, y)$ over $(t)$ are given. The hollow dot is a prime that going down provides, $\mathfrak{q}_0 = (0)$, and the dashed line is the new inclusion.
:::

Going down does not imply flatness, not even for finite maps of domains (@exr:flt-cusp).

## The dimension formula

::: proposition prop:flt-dimension-formula (Dimension of a flat local homomorphism)
Let $\varphi : (A, \mathfrak{m}) \to (B, \mathfrak{n})$ be a local homomorphism of Noetherian local rings. If $\varphi$ has going down, in particular if $\varphi$ is flat, then
$$ \dim B = \dim A + \dim B/\mathfrak{m}B . $$ {#eq:flt-dimension}
:::

::: proof
The inequality $\le$ holds for every local homomorphism of Noetherian local rings, by @prop:kpit-fibre-dimension. For $\ge$, put $d = \dim A$ and $e = \dim B/\mathfrak{m}B$. Both are finite (@cor:kpit-local-finite), and $B/\mathfrak{m}B \neq 0$ since $\mathfrak{m}B \subseteq \mathfrak{n}$. So there is a chain $\mathfrak{q}_0 \subsetneq \dots \subsetneq \mathfrak{q}_e$ of primes of $B$ that contain $\mathfrak{m}B$. The prime $\varphi^{-1}(\mathfrak{q}_0)$ contains $\mathfrak{m}$, so it is $\mathfrak{m}$. Let $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_d$ be a chain of primes of $A$ of length $d$. It ends at $\mathfrak{p}_d = \mathfrak{m}$. By going down, starting from $\mathfrak{q}_0$ over $\mathfrak{p}_d$, there are primes $\mathfrak{q}'_0 \subseteq \dots \subseteq \mathfrak{q}'_{d - 1} \subseteq \mathfrak{q}_0$ with $\mathfrak{q}'_i$ over $\mathfrak{p}_i$. All inclusions are strict, because the contractions are different. Then
$$ \mathfrak{q}'_0 \subsetneq \dots \subsetneq \mathfrak{q}'_{d - 1} \subsetneq \mathfrak{q}_0 \subsetneq \mathfrak{q}_1 \subsetneq \dots \subsetneq \mathfrak{q}_e $$
has length $d + e$, so $\dim B \ge d + e$.
:::

::: lean prop:flt-dimension-formula
:::

@fig:flt-dimension shows the formula for the family $xy = t$.

::: figure fig:flt-dimension {fig=a7-flt-dimension width=0.85}
The dimension formula at the origin of the family $xy = t$. Total space: the plane, of dimension $2$, with the two axes as the fibre over $t = 0$. Base: the $t$-line, of dimension $1$. The fibre at the origin has dimension $1$, and $2 = 1 + 1$.
:::

This is the case of equality that Chapter 7 left open. It holds at every prime of a flat map $A \to B$ of Noetherian rings. If $\mathfrak{q}$ lies over $\mathfrak{p}$, then by @prop:flt-base-change and @prop:lclz-height
$$ \operatorname{ht}(\mathfrak{q}) = \operatorname{ht}(\mathfrak{p}) + \dim B_{\mathfrak{q}}/\mathfrak{p}B_{\mathfrak{q}} . $$ {#eq:flt-height}

::: example ex:flt-dimension (Three maps at a closed point)
1. For $k[t]_{(t)} \to k[x, y]_{(x, y)}$, $t \mapsto xy$, the fibre ring is $k[x, y]_{(x, y)}/(xy)$, of dimension $1$, and $2 = 1 + 1$. The map is flat by @eq:flt-xy-basis.
2. For the blow-up of @eq:flt-blow-up at the origins, the fibre ring is $k[u]_{(u)}$, of dimension $1$, and $2 < 2 + 1$. So $k[x, y] \to k[x, u]$ is not flat. The map does not even have going down. The prime $(x)$ of $k[x, y]$ lies in $(x, y)$, and $(x, u)$ lies over $(x, y)$. But a prime of $k[x, u]$ that contains $x$ contains $xu$, the image of $y$. So no prime of $k[x, u]$ lies over $(x)$.
3. For $k[x^2, x^3] \to k[x]$ at the origins, the fibre ring is $k[x]/(x^2)$, of dimension $0$, and $1 = 1 + 0$. The formula holds, but the map is not flat (@exr:flt-cusp).
:::

The third map shows that the formula is necessary for flatness and not sufficient.

::: check chk:flt-going-down
1. Check @eq:flt-dimension for $\mathbb{Z}_{(p)} \to \mathbb{Z}_{(p)}[x]_{(p, x)}$.
2. Let $A \to B$ be a flat local homomorphism of Noetherian local rings with $\mathfrak{m}B = \mathfrak{n}$. Compare the dimensions.
3. Does $\mathbb{Z} \to \mathbb{Z}/2$ have going down?
:::
