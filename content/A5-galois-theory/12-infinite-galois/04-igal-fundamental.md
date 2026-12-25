---
title: The fundamental theorem for infinite extensions
---

For a finite Galois extension, @thm:ftgt-fundamental matches all subgroups with all intermediate fields. For an infinite one there are too many subgroups. The subgroup $\langle\operatorname{Fr}\rangle$ of $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p)$ fixes only $\mathbb{F}_p$, like the whole group. Krull's theorem says that the closed subgroups are the right ones to count.

## The theorem

::: theorem thm:igal-fundamental (Fundamental theorem of infinite Galois theory)
Let $L/K$ be Galois with $L$ countable, and let $G = \operatorname{Gal}(L/K)$ with the Krull topology.

1. For every subgroup $H$ of $G$, $\operatorname{Gal}(L/L^H) = \overline{H}$.
2. The maps $F \mapsto \operatorname{Gal}(L/F)$ and $H \mapsto L^H$ are inverse bijections between the intermediate fields of $L/K$ and the closed subgroups of $G$. They reverse inclusion.
3. $F/K$ is finite exactly when $\operatorname{Gal}(L/F)$ is open, and then $[G : \operatorname{Gal}(L/F)] = [F : K]$.
4. $F/K$ is Galois exactly when $\operatorname{Gal}(L/F)$ is normal in $G$, and then restriction gives $G/\operatorname{Gal}(L/F) \cong \operatorname{Gal}(F/K)$.
:::

::: proof
Step A: $L^{\operatorname{Gal}(L/F)} = F$ for every intermediate field $F$. Each element of $F$ is fixed. Let $\alpha \in L$ with $\alpha \notin F$. The extension $L/F$ is Galois, since the minimal polynomial of an element over $F$ divides its minimal polynomial over $K$. By @prop:igal-finite-pieces over $F$, $\alpha$ lies in a finite Galois extension $M$ of $F$ inside $L$. By @thm:ftgt-fundamental the fixed field of $\operatorname{Gal}(M/F)$ is $F$, so some $\tau \in \operatorname{Gal}(M/F)$ moves $\alpha$. By @prop:igal-extend, $\tau$ extends to some $\sigma \in G$. Then $\sigma$ fixes $F$ and moves $\alpha$.

Part 1. The group $\operatorname{Gal}(L/L^H)$ contains $H$ and is closed by @prop:igal-closed-open, so it contains $\overline{H}$. Conversely let $\sigma$ fix $L^H$, and let $E \in \mathcal{E}$. The fixed field of $H|_E$ in $E$ is $E \cap L^H$, which $\sigma$ fixes. By @thm:ftgt-fundamental for $E/K$, $\sigma|_E \in H|_E$. This holds for every $E$, so $\sigma \in \overline{H}$.

Part 2. By @prop:igal-closed-open, $\operatorname{Gal}(L/F)$ is closed, and Step A gives $L^{\operatorname{Gal}(L/F)} = F$. For a closed $H$, part 1 gives $\operatorname{Gal}(L/L^H) = H$. Both maps reverse inclusion.

Part 3. Let $F/K$ be finite, say $F = K(\alpha_1, \dots, \alpha_r)$. By @prop:igal-finite-pieces some $E \in \mathcal{E}$ contains $F$. Then $N_E \subseteq \operatorname{Gal}(L/F)$, which is therefore open. Restriction to $E$ is onto $\operatorname{Gal}(E/K)$ by @prop:igal-extend, and it maps $\operatorname{Gal}(L/F)$ onto $\operatorname{Gal}(E/F)$ by the same result over $F$. The kernel $N_E$ lies in $\operatorname{Gal}(L/F)$. So the index is $[\operatorname{Gal}(E/K) : \operatorname{Gal}(E/F)] = [F : K]$ by @thm:ftgt-fundamental. Conversely, if $\operatorname{Gal}(L/F) \supseteq N_E$, then Step A gives $F \subseteq L^{N_E} = E$, so $F/K$ is finite.

Part 4. If $F/K$ is normal, each $\sigma \in G$ maps each $\alpha \in F$ to a root of $m_\alpha$, which lies in $F$. So $\sigma(F) \subseteq F$, and likewise $\sigma^{-1}(F) \subseteq F$, so $\sigma(F) = F$. Then $\sigma\operatorname{Gal}(L/F)\sigma^{-1} = \operatorname{Gal}(L/\sigma(F)) = \operatorname{Gal}(L/F)$. Conversely, if the subgroup is normal, then $\operatorname{Gal}(L/\sigma(F)) = \operatorname{Gal}(L/F)$, and $\sigma(F) = F$ by Step A. Let $\alpha \in F$ and let $\beta \in L$ be a root of $m_\alpha$. By @thm:splf-extension there is a homomorphism $K(\alpha) \to L$ with $\alpha \mapsto \beta$. It extends to some $\sigma \in G$, so $\beta = \sigma(\alpha) \in F$. So $F/K$ is normal, and separable since $L/K$ is. Restriction $G \to \operatorname{Gal}(F/K)$ has kernel $\operatorname{Gal}(L/F)$, and it is onto by @prop:igal-extend.
:::

::: lean thm:igal-fundamental
:::

For a finite extension every subgroup is closed, since every subset of a finite $G$ is open: take $E = L$. So, for countable $L$, the theorem contains @thm:ftgt-fundamental. Mathlib proves the theorem for every Galois extension, countable or not, as `InfiniteGalois.IntermediateFieldEquivClosedSubgroup`.

## The subfields of the algebraic closure of a finite field

Take $L = \overline{\mathbb{F}}_p$ and $G = \widehat{\mathbb{Z}}$. The open subgroups are the $n\widehat{\mathbb{Z}}$, and part 3 matches $n\widehat{\mathbb{Z}}$ with $\mathbb{F}_{p^n}$ (@fig:igal-lattices). Each subgroup is normal, so each subfield is Galois over $\mathbb{F}_p$, with group $\widehat{\mathbb{Z}}/n\widehat{\mathbb{Z}} \cong \mathbb{Z}/n$.

::: figure fig:igal-lattices {fig=a5-igal-lattices width=0.95}
Part of the correspondence for $\overline{\mathbb{F}}_p/\mathbb{F}_p$. Left: open subgroups $n\widehat{\mathbb{Z}}$ of $\widehat{\mathbb{Z}}$ for $n \mid 12$, with $\{0\}$ at the top, and the dense subgroup $\mathbb{Z} = \langle\operatorname{Fr}\rangle$ beside $\widehat{\mathbb{Z}}$. Right: the fields $\mathbb{F}_{p^n}$ in the same places, with $\overline{\mathbb{F}}_p$ at the top. The subgroups $\mathbb{Z}$ and $\widehat{\mathbb{Z}}$ have the same fixed field $\mathbb{F}_p$, and only $\widehat{\mathbb{Z}}$ is closed.
:::

The infinite subfields come from closed subgroups of infinite index. Let $\sigma_e$ be the automorphism of @ex:igal-not-power. It fixes $x \in \mathbb{F}_{p^n}$ exactly when $x^{p^{e_n}} = x$, that is when $x \in \mathbb{F}_{p^d}$ with $d = \gcd(e_n, n)$. For $n = 2^j m$ with $m$ odd, $e_n$ is divisible by $2^j$ and prime to $m$, so $d = 2^j$. So the fixed field of $\langle\sigma_e\rangle$ is
$$ \mathbb{F}_{p^{2^\infty}} = \bigcup_{j \geq 0} \mathbb{F}_{p^{2^j}} . $$
By part 1 its group is the closure of $\langle\sigma_e\rangle$. In the product of @prop:igal-zhat-product this closure is $\{0\} \times \prod_{\ell \text{ odd}} \mathbb{Z}_\ell$. Its quotient $\operatorname{Gal}(\mathbb{F}_{p^{2^\infty}}/\mathbb{F}_p)$ is $\mathbb{Z}_2$.

Every subfield $F$ is the union of the $\mathbb{F}_{p^n}$ it contains. The set of these $n$ is closed under divisors and under lcm. It is fixed by giving, for each prime $\ell$, the largest power $\ell^k$ in it, with $k = \infty$ allowed. Steinitz described the subfields of $\overline{\mathbb{F}}_p$ this way in 1910 (@exr:igal-steinitz). There are uncountably many, one for each choice of exponents.

::: check chk:igal-fundamental
1. Which closed subgroup of $\widehat{\mathbb{Z}}$ fixes $\mathbb{F}_{p^6}$? What is its index?
2. Is $\mathbb{F}_{p^{2^\infty}}$ Galois over $\mathbb{F}_p$? Is it Galois over $\mathbb{F}_{p^2}$?
3. The subgroups $\langle\operatorname{Fr}\rangle$ and $\widehat{\mathbb{Z}}$ have the same fixed field. Which part of the theorem explains this?
:::
