---
title: Tate's theorem
---

We can now answer the question of Section 2.1. The answer needs the hypotheses for all subgroups, not only for $G$. Then the cup product with $u$ is an isomorphism in every degree, and the degree $-2$ gives $G^{\mathrm{ab}} \cong C^G/N_GC$.

::: theorem thm:clfm-tate (Tate's theorem) {lean="none: Mathlib has no cup product on Tate cohomology, so the map of the theorem is not defined there"}
Let $G$ be a finite group, let $C$ be a $G$-module, and let $u \in H^2(G, C)$. Suppose that for each subgroup $H$ of $G$

1. $H^1(H, C) = 0$, and
2. $H^2(H, C)$ is cyclic of order $\lvert H \rvert$, with the generator $\operatorname{res}^G_H u$.

Then for every integer $q$ the map
$$ \widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+2}(G, C) , \qquad a \mapsto a \cup u $$
is an isomorphism. The same holds for each subgroup $H$, with $\operatorname{res}^G_H u$ in the place of $u$.
:::

Here $\mathbb{Z} \otimes C = C$, so $a \cup u$ lies in $\widehat{H}^{q+2}(G, C)$. The hypotheses pass to each subgroup $H$, since the subgroups of $H$ are subgroups of $G$ and restriction is transitive. So the last sentence follows from the first.

::: remark rem:clfm-tate-generator (The generator comes for free)
In hypothesis 2 it is enough that $u$ generates $H^2(G, C)$ and that each $H^2(H, C)$ has order $\lvert H \rvert$. Indeed $\operatorname{cor} \circ \operatorname{res} = [G : H]$ by @prop:tcoh-cor-res, so $\operatorname{cor}(\operatorname{res} u) = [G : H]u$ has the order $\lvert G \rvert/[G : H] = \lvert H \rvert$. So the order of $\operatorname{res} u$ is at least $\lvert H \rvert$, and $\operatorname{res} u$ generates the group $H^2(H, C)$ of order $\lvert H \rvert$.
:::

## The splitting module

The proof turns the class $u$ into a module. Let $\varphi\colon G \times G \to C$ be an inhomogeneous cocycle for $u$, so
$$ \tau\varphi(\tau', \sigma) - \varphi(\tau\tau', \sigma) + \varphi(\tau, \tau'\sigma) - \varphi(\tau, \tau') = 0 \qquad (\tau, \tau', \sigma \in G) . $$ {#eq:clfm-cocycle}
With $\tau = \tau' = 1$ this gives $\varphi(1, \sigma) = \varphi(1, 1)$, and with $\tau' = \sigma = 1$ it gives $\varphi(\tau, 1) = \tau\varphi(1, 1)$. The constant cochain $c(\tau) = \varphi(1, 1)$ has the coboundary $(dc)(\tau, \tau') = \tau\varphi(1, 1)$. So $\varphi - dc$ is a cocycle for $u$ with the value $0$ at all pairs $(1, \sigma)$ and $(\tau, 1)$. From now on $\varphi$ has this property.

::: definition def:clfm-splitting-module (Splitting module) {lean="none: Mathlib has no splitting module of a cohomology class"}
The *splitting module* of $\varphi$ is the abelian group
$$ C(u) = C \oplus \bigoplus_{\sigma \in G,\ \sigma \neq 1} \mathbb{Z}x_\sigma , $$
with $x_1 = 0$ and with the action of $G$ that is the given action on $C$ and
$$ \tau x_\sigma = x_{\tau\sigma} - x_\tau + \varphi(\tau, \sigma) \qquad (\tau, \sigma \in G) . $$ {#eq:clfm-splitting-action}
The map $\alpha\colon C(u) \to I_G$ is $0$ on $C$ and sends $x_\sigma$ to $\sigma - 1$.
:::

The formula @eq:clfm-splitting-action is a group action. It is compatible with $x_1 = 0$, since $\tau x_1 = x_\tau - x_\tau + \varphi(\tau, 1) = 0$. The element $1$ acts as the identity, since $\varphi(1, \sigma) = 0$. For $\tau, \tau' \in G$,
$$ \tau(\tau'x_\sigma) = x_{\tau\tau'\sigma} - x_{\tau\tau'} + \big(\varphi(\tau, \tau'\sigma) - \varphi(\tau, \tau') + \tau\varphi(\tau', \sigma)\big) , $$
and by @eq:clfm-cocycle the bracket is $\varphi(\tau\tau', \sigma)$. So $\tau(\tau'x_\sigma) = (\tau\tau')x_\sigma$. The map $\alpha$ is $G$-linear: $\alpha(\tau x_\sigma) = (\tau\sigma - 1) - (\tau - 1) = \tau(\sigma - 1)$. The elements $\sigma - 1$ with $\sigma \neq 1$ are a basis of the free abelian group $I_G$. So $\alpha$ is onto with the kernel $C$, and we have the exact sequence of @fig:clfm-tate, top row,
$$ 0 \to C \to C(u) \xrightarrow{\ \alpha\ } I_G \to 0 . $$ {#eq:clfm-splitting-sequence}

::: figure fig:clfm-tate {fig=t6-clfm-tate width=0.95}
The two exact sequences of the proof. The top row is @eq:clfm-splitting-sequence with the splitting module in the middle. The bottom row is the augmentation sequence with the induced module $\mathbb{Z}[G]$ in the middle. The two middle modules have no Tate cohomology, so the two connecting maps are isomorphisms. Their composite is the cup product with $u$.
:::

## The proof

::: proof
We prove @thm:clfm-tate. The plan has four steps.

1. Build the exact sequence @eq:clfm-splitting-sequence, which is done above.
2. Show that $H^1(H, C(u)) = H^2(H, C(u)) = 0$ for each subgroup $H$.
3. Conclude with @thm:tcoh-vanishing that the connecting maps of @eq:clfm-splitting-sequence and of $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ are isomorphisms.
4. Show that their composite is $a \mapsto a \cup u$.

*Step 2.* Fix a subgroup $H$. The module $\mathbb{Z}[G] = \mathbb{Z}[G] \otimes \mathbb{Z}$ is induced, so it has no Tate cohomology over $H$ by @prop:tcoh-induced-trivial. So the connecting maps $\delta_I$ of $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ give
$$ H^1(H, I_G) \cong \widehat{H}^0(H, \mathbb{Z}) = \mathbb{Z}/\lvert H \rvert , \qquad H^2(H, I_G) \cong H^1(H, \mathbb{Z}) = \operatorname{Hom}(H, \mathbb{Z}) = 0 . $$
The class $e_H = \delta_I(1)$ generates $H^1(H, I_G)$. To compute it, lift the constant cocycle $1$ to $1 \in \mathbb{Z}[G]$. Its coboundary is the crossed homomorphism $f(s) = s \cdot 1 - 1 = s - 1$ on $H$, so $e_H = [f]$.

Now we compute the connecting map $\delta_C\colon H^1(H, I_G) \to H^2(H, C)$ of @eq:clfm-splitting-sequence on $e_H$. The cochain $\tilde f(s) = x_s$ lifts $f$, since $\alpha(x_s) = s - 1$. By @eq:clfm-splitting-action its coboundary is
$$ (d\tilde f)(s, t) = s x_t - x_{st} + x_s = \big(x_{st} - x_s + \varphi(s, t)\big) - x_{st} + x_s = \varphi(s, t) \qquad (s, t \in H) . $$
This lies in $C$, and it is the restriction of $\varphi$ to $H \times H$. So $\delta_C(e_H) = \operatorname{res}^G_H u$. This is why the generator goes to $\operatorname{res} u$: the lift $x_s$ of $s - 1$ fails to be a crossed homomorphism by exactly $\varphi$.

The long exact sequence of @eq:clfm-splitting-sequence over $H$ contains
$$ 0 = H^1(H, C) \to H^1(H, C(u)) \to H^1(H, I_G) \xrightarrow{\ \delta_C\ } H^2(H, C) \to H^2(H, C(u)) \to H^2(H, I_G) = 0 . $$
The map $\delta_C$ sends the generator $e_H$ of the cyclic group $H^1(H, I_G)$ of order $\lvert H \rvert$ to the generator $\operatorname{res} u$ of the cyclic group $H^2(H, C)$ of order $\lvert H \rvert$. So $\delta_C$ is an isomorphism. By exactness $H^1(H, C(u))$ is the kernel of $\delta_C$, and $H^2(H, C(u))$ is the cokernel of $\delta_C$. Both are $0$.

*Step 3.* By step 2 and @thm:tcoh-vanishing the module $C(u)$ is cohomologically trivial. So the connecting maps of @eq:clfm-splitting-sequence over $G$ are isomorphisms $\delta_C\colon \widehat{H}^{q+1}(G, I_G) \to \widehat{H}^{q+2}(G, C)$ for all $q$. The connecting maps $\delta_I\colon \widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+1}(G, I_G)$ are isomorphisms as well, since $\mathbb{Z}[G]$ has no Tate cohomology.

*Step 4.* Let $a \in \widehat{H}^q(G, \mathbb{Z})$, and let $e = e_G = \delta_I(1)$. We use property 3 of @thm:clfm-cup in the second variable, where $\delta$ brings the sign $(-1)^q$. The two sequences stay exact after $\mathbb{Z} \otimes$. So
$$ \delta_I(a) = \delta_I(a \cup 1) = (-1)^q\, a \cup \delta_I(1) = (-1)^q\, a \cup e , $$
$$ \delta_C\delta_I(a) = (-1)^q\, \delta_C(a \cup e) = (-1)^q (-1)^q\, a \cup \delta_C(e) = a \cup u . $$
The two signs cancel, and $a \mapsto a \cup u$ is the composite of the two isomorphisms of step 3.
:::

For $q = -2$ the theorem answers the question of Section 2.1. We use the classes $\bar g$ of @eq:clfm-gbar.

::: corollary cor:clfm-tate-ab (The abelianized group) {lean="none: Mathlib has no cup product on Tate cohomology, so the map of the corollary is not defined there"}
Under the hypotheses of @thm:clfm-tate the map
$$ G^{\mathrm{ab}} \to C^G/N_GC , \qquad g \mapsto \bar g \cup u $$
is an isomorphism of groups.
:::

::: proof
By @prop:tcoh-agree and @prop:grco-h1-homology, $g \mapsto \bar g$ is an isomorphism $G^{\mathrm{ab}} \cong \widehat{H}^{-2}(G, \mathbb{Z})$. By @thm:clfm-tate with $q = -2$, the cup product with $u$ is an isomorphism $\widehat{H}^{-2}(G, \mathbb{Z}) \to \widehat{H}^0(G, C)$. By @prop:tcoh-agree, $\widehat{H}^0(G, C) = C^G/N_GC$. The composite is the map of the corollary.
:::

::: pitfall pit:clfm-tate-choice (The isomorphism depends on u)
The map $g \mapsto \bar g \cup u$ depends on the choice of the generator $u$. If we replace $u$ by $ku$ with $k$ prime to $\lvert G \rvert$, then $ku$ is again a generator, and the map is multiplied by $k$. For the layer of degree $n$ over a finite field with $u = \delta\chi_0$, the map sends the Frobenius to $1$. With $-u$ it sends the Frobenius to $-1$. So Tate's theorem by itself gives no natural isomorphism. A class formation, in Section 2.4, fixes $u$ by its invariant.
:::

::: example ex:clfm-tate-complex (The complex numbers)
Let $G = \{1, \tau\}$ be the Galois group of $\mathbb{C}/\mathbb{R}$, and let $C = \mathbb{C}^\times$. We write $C$ with multiplication. We check the hypotheses of @thm:clfm-tate with what Chapter 1 computes for this module.

The subgroup $\{1\}$ has no cohomology in positive degrees, and a group of order $1$ is cyclic of order $1$. For $H = G$, Hilbert's Theorem 90 gives $H^1(G, \mathbb{C}^\times) = 0$ (@thm:grco-hilbert-90). Also @ex:tcoh-low-examples gives $\widehat{H}^{-1}(G, \mathbb{C}^\times) = 0$, and $H^1 \cong \widehat{H}^{-1}$ by @thm:tcoh-periodic, since $G$ is cyclic. The same example gives $\widehat{H}^0(G, \mathbb{C}^\times) = \mathbb{R}^\times/\mathbb{R}_{>0}$, of order $2$ with the generator $[-1]$. Let $\chi_\tau(\tau) = \frac12$. By @prop:clfm-periodic-cup the cup product with $\delta\chi_\tau$ is an isomorphism $\widehat{H}^0(G, \mathbb{C}^\times) \to H^2(G, \mathbb{C}^\times)$. So $H^2(G, \mathbb{C}^\times)$ is cyclic of order $2$, with the generator
$$ u = [-1] \cup \delta\chi_\tau . $$
The theorem gives $\widehat{H}^q(G, \mathbb{Z}) \cong \widehat{H}^{q+2}(G, \mathbb{C}^\times)$ for all $q$. For $q = -1$ both groups are $0$: $\widehat{H}^{-1}(G, \mathbb{Z}) = 0$ by @ex:tcoh-low-examples, and $H^1(G, \mathbb{C}^\times) = 0$. For $q = 0$ both groups have order $2$.

For $q = -2$ we compute the map of @cor:clfm-tate-ab. By part 2 of @prop:clfm-cup-rules in the degrees $(-2, 0)$, $\bar\tau \cup [-1] = [-1] \cup \bar\tau$. By associativity and @prop:clfm-character-cup,
$$ \bar\tau \cup u = [-1] \cup (\bar\tau \cup \delta\chi_\tau) = [-1] \cup \big(2 \cdot \tfrac12 + 2\mathbb{Z}\big) = [-1] \cup 1 = [-1] . $$
So the isomorphism $G \to \mathbb{R}^\times/\mathbb{R}_{>0}$ sends the complex conjugation to the class of $-1$. This is the isomorphism that Section 1.1 announces: the group of two elements $\mathbb{R}^\times/N(\mathbb{C}^\times)$ is the Galois group.
:::

For the layer of degree $n$ over a finite field, the module $\mathbb{Z}$ and the class $u = \delta\chi_0$ satisfy the hypotheses by Section 2.1. Here @cor:clfm-tate-ab is $G \cong \mathbb{Z}/n$, $F \mapsto 1$, by @prop:clfm-character-cup. The next section collects all layers into one object.

::: check chk:clfm-tate-theorem
1. Let $G$ be cyclic of order $n$ and $C = \mathbb{Z}$. Which classes $u \in H^2(G, \mathbb{Z})$ satisfy the hypotheses of @thm:clfm-tate?
2. In the proof, why is $H^2(H, I_G) = 0$ for every subgroup $H$?
3. Let $G = \{1, \tau\}$ and $C = \mathbb{Z}$ with $u = \delta\chi_\tau$. Write down $\varphi(\tau, \tau)$ for the normalized cocycle of the carry, and the action of $\tau$ on $x_\tau$ in $C(u)$.
:::
