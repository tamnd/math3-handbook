---
title: The statement
---

Fix a pointed type $(X, x_0)$ in $\mathcal{U}_i$. Its suspension $\Sigma X$ is pointed at the north pole $\mathrm{N}$. We name the inverse laws of @sec:pths-concatenation for a path $p$:
$$ \iota_p : p \bullet p^{-1} = \mathrm{refl} , \qquad \iota'_p : p^{-1} \bullet p = \mathrm{refl} . $$
Both are defined by path induction on $p$, with the value $\mathrm{refl}$ at $\mathrm{refl}$. In this chapter we write $m_x := \mathrm{merid}(x) : \mathrm{N} = \mathrm{S}$ for $x : X$.

::: definition def:freu-unit (The suspension unit map) {lean="none: Lean has no higher inductive types, so the suspension of a type and its meridians have no counterpart there"}
The **suspension unit map** of $(X, x_0)$ is the map
$$ \sigma : X \to \Omega(\Sigma X, \mathrm{N}) , \qquad \sigma(x) := m_x \bullet m_{x_0}^{-1} . $$
It is pointed by the path $\sigma_0 := \iota_{m_{x_0}} : \sigma(x_0) = \mathrm{refl}_{\mathrm{N}}$.
:::

The loop $\sigma(x)$ goes from $\mathrm{N}$ to $\mathrm{S}$ along the meridian of $x$, and back along the meridian of $x_0$ (@fig:freu-sigma). This is the map $\sigma$ of @sec:hits-suspensions, with the same formula, so the definition only gives it a name and a pointing. The path $\sigma_0$ is an inverse law and not a judgement: $m_{x_0} \bullet m_{x_0}^{-1}$ does not compute, since concatenation computes only when its second path is $\mathrm{refl}$.

::: figure fig:freu-sigma {fig=f11-freu-sigma width=0.6}
The suspension of $X$ with its two poles. The loop $\sigma(x)$ goes along the meridian $m_x$ from $\mathrm{N}$ to $\mathrm{S}$, and comes back along the meridian $m_{x_0}$ of the base point.
:::

Why is $\sigma$ called a unit? By part 1 of @thm:hits-suspension-loops, a pointed map $(f, f_0) : \Sigma X \to_\bullet (B, b_0)$ corresponds to a pointed map $X \to_\bullet \Omega(B, b_0)$, whose first component is equal to $x \mapsto f_0^{-1} \bullet \mathrm{ap}_f(\sigma(x)) \bullet f_0$. Take $B := \Sigma X$, $b_0 := \mathrm{N}$ and $(f, f_0) := (\mathrm{id}, \mathrm{refl})$. Since $q \bullet \mathrm{refl} \equiv q$ and $\mathrm{refl}^{-1} \equiv \mathrm{refl}$, the formula gives $\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\sigma(x))$. This is equal to $\sigma(x)$ by $\mathrm{lu}$ and part 4 of @prop:pths-ap-laws. So $\sigma$ is the map that corresponds to the identity of $\Sigma X$.

## The theorem in words

The **Freudenthal suspension theorem** (@thm:freu-freudenthal) says: if $X$ is $n$-connected with $n \ge 0$, then $\sigma$ is $2n$-connected. Each fiber $\mathrm{fib}_\sigma(u)$ of a loop $u : \mathrm{N} = \mathrm{N}$ has a contractible $2n$-truncation. With @prop:hfib-connected-map it gives a bijection
$$ \pi_k(X) \to \pi_k(\Omega \Sigma X) \equiv \pi_{k+1}(\Sigma X) \qquad (k \le 2n) , $$
and a surjection for $k = 2n + 1$. Based path induction does not apply here, because a fiber of $\sigma$ is not a type of paths with one free end. The proof builds a family of codes over $\Sigma X$, as Chapter 8 built a family over the circle.

::: example ex:freu-circle (The circle)
Take $X := S^1$, pointed at $\mathrm{base}$. It is $0$-connected by @ex:trnc-circle-truncations, so the theorem gives a $0$-connected map $\sigma : S^1 \to \Omega \Sigma S^1$, and $\Sigma S^1 \equiv S^2$ by @def:hits-spheres. By part 2 of @prop:hfib-connected-map with $n = 0$, the homomorphism $\pi_1(\sigma) : \pi_1(S^1) \to \pi_2(S^2)$ is surjective. The groups agree with those of @prop:scir-groups, as @sec:freu-suspension shows.

Both groups are isomorphic to $\mathbb{Z}$, by @cor:scir-circle-groups and @cor:hfib-sphere-groups. A surjective homomorphism $h : \mathbb{Z} \to \mathbb{Z}$ is multiplication by $h(1)$, and its image contains $1$ only if $h(1) = \pm 1$. So $\pi_1(\sigma)$ is an isomorphism. The theorem gives only the surjection, and Chapter 9 gives the rest.

The bound $2n = 0$ cannot be raised here. If $\sigma$ were $1$-connected, then $\pi_2(\sigma) : \pi_2(S^1) \to \pi_3(S^2)$ would be surjective. But $\pi_2(S^1)$ is trivial by @cor:scir-circle-groups, and $\pi_3(S^2) \cong \mathbb{Z}$ by @cor:freu-dimension, whose proof does not use this example.
:::

::: check chk:freu-statement

1. Give $\sigma(x_0)$ and the path $\sigma_0$ for the pointed type $(\mathbf{2}, 0_{\mathbf{2}})$.
2. Why is $\sigma_0$ not $\mathrm{refl}$ by a judgement?
3. For a $1$-connected $X$, up to which $k$ is $\pi_k(X) \to \pi_{k+1}(\Sigma X)$ a bijection?
:::
