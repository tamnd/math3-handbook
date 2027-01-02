---
title: The Herbrand quotient of the units
---

For a ramified extension the units have cohomology (@pit:lgco-ramified-units), so the method of Section 3 does not compute $H^2(G, L^\times)$. We find its order instead. The Herbrand quotient of Chapter 1 ignores finite modules, and the units contain an open subgroup that has no cohomology. So $h(U_L) = 1$ for every cyclic extension, and $h(L^\times) = h(\mathbb{Z}) = [L : K]$. With Hilbert 90 this gives the order of $H^2$ for cyclic extensions, and then an upper bound for all Galois extensions.

In this section $L/K$ is a finite Galois extension of local fields with group $G$ and degree $n$. Let $e$ be its ramification index, so $v_L(\pi) = e$ for the uniformizer $\pi$ of $K$.

## An open subgroup with no cohomology

::: lemma lem:lgco-open-trivial (An open subgroup of the units with no cohomology) {lean="none: Mathlib has no Tate cohomology over subgroups and no unit groups of local fields with this statement"}
Let $L/K$ be a finite Galois extension of local fields with group $G$. There is an open subgroup $V$ of $U_L$ of finite index, stable under $G$, that is a cohomologically trivial $G$-module.
:::

::: proof
Plan: a normal basis gives a lattice $M \cong \mathcal{O}_K[G]$ in $\mathcal{O}_L$. For large $N$ the sets $1 + \pi^i M$ with $i \geq N$ are groups, and their layers are the induced module $k[G]$. Then @lem:lgco-complete-limit applies, as in Section 3.

*The lattice.* By @thm:tcoh-normal-basis there is $\alpha \in L$ such that the $\sigma(\alpha)$ with $\sigma \in G$ are a basis of $L$ over $K$. Multiplying $\alpha$ by a power of $\pi$, we may take $\alpha \in \mathcal{O}_L$. Let
$$ M = \sum_{\sigma \in G} \mathcal{O}_K\sigma(\alpha) \subseteq \mathcal{O}_L . $$
It is a free $\mathcal{O}_K$-module on the $\sigma(\alpha)$, it is stable under $G$, and $M \cong \mathcal{O}_K[G]$ as $\mathcal{O}_K[G]$-modules. It is compact, as the image of $\mathcal{O}_K^n$ under a continuous map, so it is closed in $L$. By @thm:lext-ef the ring $\mathcal{O}_L$ has a finite basis over $\mathcal{O}_K$. Each basis element is a $K$-linear combination of the $\sigma(\alpha)$, so a common denominator gives an integer $a \geq 0$ with $\pi^a\mathcal{O}_L \subseteq M$.

*The groups.* Let $N = a + 1$, and for $i \geq N$ let $V_i = 1 + \pi^i M$. For $x, y \in M$,
$$ (1 + \pi^i x)(1 + \pi^i y) = 1 + \pi^i(x + y + \pi^i xy) , $$
and $\pi^i xy \in \pi^i\mathcal{O}_L \subseteq \pi^{i-a}M \subseteq \pi M$, since $xy \in \mathcal{O}_L$. So $V_i$ is closed under products. For the inverse, $(1 + \pi^i x)^{-1} = 1 + \pi^i y$ with $y = -x + \pi^i x^2(1 + \pi^i x)^{-1}$, and the second term lies in $\pi^i\mathcal{O}_L \subseteq M$. So each $V_i$ is a subgroup of $U_L$, stable under $G$ since $\sigma(\pi) = \pi$.

*The layers.* The computation above shows that $1 + \pi^i x \mapsto x + \pi M$ is a homomorphism $V_i \to M/\pi M$. It is onto, it respects $G$, and its kernel is $V_{i+1}$. So
$$ V_i/V_{i+1} \cong M/\pi M \cong k[G] \cong \mathbb{Z}[G] \otimes k , $$
an induced module (@def:tcoh-induced). It is induced for each subgroup of $G$ (@eq:tcoh-induced-restrict), so it is cohomologically trivial by @prop:tcoh-induced-trivial.

*Completeness and index.* The sets $V_i$ are compact, since $M$ is. So the argument for $U_L$ in Section 3 shows that $V = V_N$ is complete for the filtration by the $V_i$. Also $V_i \subseteq 1 + \pi^i\mathcal{O}_L = U_L^{(ei)}$, so $\bigcap_i V_i = 1$. By @lem:lgco-complete-limit, $V$ is cohomologically trivial. Finally $\pi^{N+a}\mathcal{O}_L \subseteq \pi^N M$, so $V \supseteq U_L^{(e(N+a))}$. This group is open and of finite index in $U_L$ by @prop:lcmp-units. So $V$ is open and of finite index.
:::

The lemma holds in every characteristic. Milne proves a similar lemma with the logarithm, and there he assumes characteristic $0$ [@milne2020, Chapter III, Lemma 2.4]. @fig:lgco-filtration shows the groups of the proof.

::: figure fig:lgco-filtration {fig=t6-lgco-filtration width=0.9}
The groups in the proof of @lem:lgco-open-trivial. The subgroup $V = V_N = 1 + \pi^N M$ has finite index in $U_L$ and contains $U_L^{(e(N+a))}$. Each step $V_i \supseteq V_{i+1}$ has the layer $k[G]$, which has no cohomology. So $V$ has no cohomology, and the finite quotient $U_L/V$ does not change the Herbrand quotient.
:::

## The Herbrand quotients of the units and of the field

::: corollary cor:lgco-herbrand (The Herbrand quotients) {lean="none: Mathlib has no Herbrand quotient"}
Let $L/K$ be a cyclic extension of local fields of degree $n$ with group $G$. Then
$$ h(U_L) = 1 , \qquad h(L^\times) = n . $$
:::

::: proof
Let $V$ be as in @lem:lgco-open-trivial. Its Tate groups vanish, so $h(V) = 1$. The quotient $U_L/V$ is finite, so $h(U_L/V) = 1$ by @prop:tcoh-herbrand-finite. By @prop:tcoh-herbrand-exact for $1 \to V \to U_L \to U_L/V \to 1$, we get $h(U_L) = 1$. The sequence $1 \to U_L \to L^\times \xrightarrow{v_L} \mathbb{Z} \to 0$ is exact and respects $G$, as in Section 3. So $h(L^\times) = h(U_L)h(\mathbb{Z}) = h(\mathbb{Z})$. For the trivial module, $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n$ and $\widehat{H}^1(G, \mathbb{Z}) = \operatorname{Hom}(G, \mathbb{Z}) = 0$, so $h(\mathbb{Z}) = n$ (@ex:tcoh-herbrand-first).
:::

::: example ex:lgco-herbrand-three (The units of the field of the square root of three)
Let $K = \mathbb{Q}_3$ and $L = \mathbb{Q}_3(\sqrt 3)$, with $G = \{1, \sigma\}$. We compute both Tate groups of $U_L$ and see $h(U_L) = 1$. The field is totally ramified, with the uniformizer $\sqrt 3$, so $e = 2$.

$\widehat{H}^0$. A unit of $L$ is $a + b\sqrt 3$ with $a \in \mathbb{Z}_3^\times$ and $b \in \mathbb{Z}_3$, and its norm is $a^2 - 3b^2 \equiv a^2 \equiv 1 \pmod 3$. So $N(U_L) \subseteq U_K^{(1)}$. Conversely, each $u \in U_K^{(1)}$ is a square $w^2$ with $w \in U_K$ (@prop:lhen-powers with $m = 2$), and $w^2 = N(w)$. So $N(U_L) = U_K^{(1)}$, and $\widehat{H}^0(G, U_L) = U_K/U_K^{(1)} \cong \mathbb{F}_3^\times$ has order $2$.

$\widehat{H}^1$. The long exact sequence of $1 \to U_L \to L^\times \to \mathbb{Z} \to 0$ begins with
$$ K^\times \xrightarrow{v_L} \mathbb{Z} \to H^1(G, U_L) \to H^1(G, L^\times) = 0 . $$
The image of $K^\times$ under $v_L$ is $2\mathbb{Z}$. So $H^1(G, U_L) \cong \mathbb{Z}/2$. Its generator is the class of $\sigma(\sqrt 3)/\sqrt 3 = -1$.

So $h(U_L) = 2/2 = 1$, although neither group is $0$. The same sequence gives $H^1(G, U_L) \cong \mathbb{Z}/e$ for every totally ramified cyclic extension.
:::

## The order of the second cohomology group

::: proposition prop:lgco-cyclic-order (The norm index of a cyclic extension) {lean="none: Mathlib has no Tate cohomology of the multiplicative group of a local field"}
Let $L/K$ be a cyclic extension of local fields of degree $n$ with group $G$. Then
$$ \lvert H^2(G, L^\times) \rvert = [K^\times : N_{L/K}(L^\times)] = n . $$
So $\operatorname{Br}(L/K)$ has $n$ elements.
:::

::: proof
By @thm:tcoh-periodic, $H^2(G, L^\times) \cong \widehat{H}^0(G, L^\times) = K^\times/N_{L/K}(L^\times)$. By Hilbert 90 (@thm:grco-hilbert-90), $\widehat{H}^1(G, L^\times) = H^1(G, L^\times) = 0$. So $\lvert \widehat{H}^0(G, L^\times) \rvert = h(L^\times) = n$ by @cor:lgco-herbrand. The last claim is @thm:grco-brauer.
:::

For a prime degree this is the first part of @thm:lrmg-norm-index, which T5 proved with ramification groups. T5 found the norm groups of $\mathbb{Q}_2(\sqrt 3)$ and $\mathbb{Q}_2(\sqrt 2)$ by hand (@ex:lrmg-norms-three, @ex:lrmg-norms-two): the unions of the square classes $1, 5, 6, 14$ and $1, 2, 7, 14$, of index $2$ in $\mathbb{Q}_2^\times$. The proposition gives the index $2$ for all seven quadratic extensions of $\mathbb{Q}_2$ at once.

::: example ex:lgco-norm-index-four (A cyclic extension of degree four)
Let $\zeta$ be a primitive $5$-th root of unity, and let $L = \mathbb{Q}_5(\zeta)$. The element $\zeta - 1$ is a root of $\Phi_5(x + 1) = x^4 + 5x^3 + 10x^2 + 10x + 5$, which is Eisenstein at $5$. So $L/\mathbb{Q}_5$ is totally ramified of degree $4$, and its group $(\mathbb{Z}/5)^\times$ is cyclic. The proposition says $[\mathbb{Q}_5^\times : N(L^\times)] = 4$.

We check it. The norm of the uniformizer $\zeta - 1$ is $\Phi_5(1) = 5$. The norm of a unit $u$ is congruent to $\bar u^4 = 1$ modulo the maximal ideal, since the residue field of $L$ is $\mathbb{F}_5$ and $\sigma(u) \equiv u$ for each $\sigma$. So $N(U_L) \subseteq U_K^{(1)}$. Conversely, each $w \in U_K^{(1)}$ is a fourth power $y^4$ with $y \in U_K$ (@prop:lhen-powers with $m = 4$), and $y^4 = N(y)$. So $N(L^\times) = 5^{\mathbb{Z}} \times U_K^{(1)}$, with index $\lvert \mathbb{F}_5^\times \rvert = 4$.
:::

The package `examples/T6/localnorm` finds the norm group of an extension $L = \mathbb{Q}_p(\alpha)$, given by the monic minimal polynomial $f$ of $\alpha$ with integer coefficients. It accepts $f$ only when $f$ is an Eisenstein polynomial at $p$, or when $f$ has the degree $2$ or $3$ and is irreducible modulo $p$. In both cases $\mathcal{O}_L = \mathbb{Z}_p[\alpha]$. It also refuses $f$ when the search below is too large. It works in the finite group $\mathbb{Z}/n \times (\mathbb{Z}/p^N)^\times$ with $N = 2v_p(n) + 1$. Each unit that is $1$ modulo $p^N$ is an $n$-th power by @prop:lhen-powers, so it is a norm, and the norm group is the inverse image of its image there. The image is generated by the norm of a uniformizer and the norms of the units, which the program finds by a search over $\mathcal{O}_L/p^N\mathcal{O}_L$. Its tests confirm the index $n$ for the seven quadratic extensions of $\mathbb{Q}_2$ and the three quadratic extensions of $\mathbb{Q}_p$ for $p = 3, 5, 7, 11$. They confirm it for an unramified cubic extension of $\mathbb{Q}_2$ and of $\mathbb{Q}_3$. They also confirm it for two generators of one totally ramified cyclic cubic extension of $\mathbb{Q}_7$, for the four cyclic cubic extensions of $\mathbb{Q}_7$ (`TestFourCubicQ7`), and for the field of @ex:lgco-norm-index-four. For three cubic extensions that are not Galois they find the index $1$. They also check that the unit index of four unramified extensions is $1$.

```go file=examples/T6/localnorm/localnorm.go region=normgroup
// NormGroup returns the image of N(L^x) in Q.
func (e *Ext) NormGroup() map[Class]bool {
    if e.group != nil {
        return e.group
    }
    gens := []Class{e.uniformizerNorm()}
    for u := range e.UnitNorms() {
        gens = append(gens, Class{0, u})
    }
    h := map[Class]bool{{0, 1}: true}
    queue := []Class{{0, 1}}
    for len(queue) > 0 {
        x := queue[0]
        queue = queue[1:]
        for _, g := range gens {
            y := e.mul(x, g)
            if !h[y] {
                h[y] = true
                queue = append(queue, y)
            }
        }
    }
    e.group = h
    return h
}

```

::: pitfall pit:lgco-not-galois-index (The index needs a Galois extension)
For an extension that is not Galois the index can be smaller than the degree. The field $\mathbb{Q}_2(\sqrt[3]2)$ has degree $3$, but the package finds $[\mathbb{Q}_2^\times : N(L^\times)] = 1$. Its Galois closure contains $\mathbb{Q}_2(\zeta_3)$, and the Galois group is the symmetric group $S_3$. Only the Galois case enters the proofs below.
:::

::: proposition prop:lgco-order-divides (An upper bound for every Galois extension) {lean="none: Mathlib has no Tate cohomology of the multiplicative group of a local field"}
Let $L/K$ be a Galois extension of local fields of degree $n$ with group $G$. Then $\lvert H^2(G, L^\times) \rvert$ divides $n$.
:::

::: proof
We use induction on $n$. For $n = 1$ the group is $0$. Let $n > 1$. By @cor:lrmg-solvable the group $G$ is solvable. So it has a normal subgroup $H \neq G$ with $G/H$ cyclic: take $H$ to contain the commutator subgroup, with $G/H$ of prime order. Let $F = L^H$. Then $F/K$ is a cyclic extension of degree $[G : H] > 1$, and $L/F$ is Galois with group $H$ and degree $\lvert H \rvert < n$.

By Hilbert 90, $H^1(H, L^\times) = 0$. So @prop:tcoh-inf-res with $q = 2$ gives the exact sequence
$$ 0 \to H^2(G/H, F^\times) \xrightarrow{\inf} H^2(G, L^\times) \xrightarrow{\operatorname{res}} H^2(H, L^\times) . $$
The first group has $[F : K]$ elements by @prop:lgco-cyclic-order. The order of the last group divides $[L : F]$ by induction, and the order of the image of $\operatorname{res}$ divides it too. So $\lvert H^2(G, L^\times) \rvert$ divides $[F : K][L : F] = n$.
:::

Section 5 shows that the group has exactly $n$ elements, since the unramified extension of degree $n$ already gives $n$ classes that $L$ splits.

::: check chk:lgco-herbrand-units
1. Why does a finite quotient $U_L/V$ not change the Herbrand quotient?
2. For $L = \mathbb{Q}_3(\sqrt 3)$, what is $[\mathbb{Q}_3^\times : N(L^\times)]$? Give coset representatives.
3. In the proof of @prop:lgco-order-divides, where do we need that $G$ is solvable, and what would fail for a group with no normal subgroup of prime index?
:::
