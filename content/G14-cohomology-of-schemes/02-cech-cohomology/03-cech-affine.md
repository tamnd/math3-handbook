---
title: Affine schemes have no higher cohomology
---

## The standard complex

On $\operatorname{Spec} A$ the basic open sets $D(f)$ are the natural pieces of a cover. The sets $D(f_1), \dots, D(f_n)$ cover $\operatorname{Spec} A$ exactly when $f_1, \dots, f_n$ generate the ideal $A$. For $M$ an $A$-module, the sheaf $\widetilde{M}$ has the sections $M_{f_{i_0} \cdots f_{i_p}}$ over $D(f_{i_0}) \cap \dots \cap D(f_{i_p})$. So its Čech complex is a complex of localizations.

Take $A = M = \mathbb{Z}$, $f_1 = 2$ and $f_2 = 3$. The sequence is
$$ 0 \to \mathbb{Z} \to \mathbb{Z}[\tfrac{1}{2}] \times \mathbb{Z}[\tfrac{1}{3}] \to \mathbb{Z}[\tfrac{1}{6}] \to 0 , \qquad (c_1, c_2) \mapsto c_2 - c_1 . $$ {#eq:cech-two-three}
It is exact. A number with only powers of $2$ and also only powers of $3$ in the denominator is an integer. Each fraction $a/6^n$ splits, since $2^n$ and $3^n$ generate the ideal $\mathbb{Z}$: for example $\frac{1}{6} = \frac{1}{2} - \frac{1}{3}$. For $A = k[x, y]$, $f_1 = x$ and $f_2 = y$ the elements do not generate $A$, and $\frac{1}{xy}$ does not split.

::: lemma lem:cech-standard (The standard complex is exact) {lean="none: the statement is left to a later pass, with the results that use it"}
Let $A$ be a ring, let $f_1, \dots, f_n \in A$ generate the ideal $A$, and let $M$ be an $A$-module. Then the sequence
$$ 0 \to M \to \prod_i M_{f_i} \to \prod_{i<j} M_{f_i f_j} \to \cdots \to M_{f_1 \cdots f_n} \to 0 $$ {#eq:cech-standard}
with the Čech differentials is exact. So $\check{H}^0 = M$ and $\check{H}^p = 0$ for $p > 0$, for the cover of $\operatorname{Spec} A$ by the sets $D(f_i)$ and the sheaf $\widetilde{M}$.
:::

::: proof
Let $N$ be a cohomology module of the sequence, at any place. If $N_{f_j} = 0$ for all $j$, then $N = 0$. In fact for $x \in N$ some power $f_j^m$ kills $x$ for all $j$, and the powers $f_1^m, \dots, f_n^m$ generate $A$ too. Localization is exact. So $N_{f_j}$ is the cohomology of the sequence that we get by inverting $f_j$. This is the sequence for the cover $D(f_j) \cap D(f_i)$ of $D(f_j)$, with $M$ in front. One set of this cover is $D(f_j)$. By @lem:cech-resolution with $V = D(f_j)$ the sequence is homotopic to $0$. Hence $N_{f_j} = 0$.
:::

@fig:cech-homotopy shows the homotopy for $n = 3$ and $j = 1$. After $f_1$ is inverted, a cochain on $D(f_2) \cap D(f_3)$ and a cochain on $D(f_1) \cap D(f_2) \cap D(f_3)$ have the same values. The homotopy moves the values from the terms with the index $1$ to the terms without it.

::: figure fig:cech-homotopy {fig=g14-cech-homotopy width=0.95}
The standard complex for $f_1, f_2, f_3$ after $f_1$ is inverted. The terms split into equal pairs, one with the index $1$ and one without it. The homotopy $h$ goes from the term with the index $1$ back to its partner, so nothing is left.
:::

## The vanishing theorem

::: theorem thm:cech-affine (Affine schemes have no higher cohomology) {lean="none: Mathlib does not have the vanishing of the cohomology of quasi-coherent sheaves on affine schemes"}
Let $X = \operatorname{Spec} A$ be an affine scheme and $\mathcal{F}$ a quasi-coherent sheaf on $X$. Then $H^i(X, \mathcal{F}) = 0$ for all $i > 0$.
:::

The ring $A$ is any commutative ring. For a Noetherian ring there is a second proof: then $\widetilde{I}$ is flasque for each injective $A$-module $I$. The proof here does not need this.

::: proof
The plan has four steps, and we use induction on $i$ for all $A$ and $\mathcal{F}$ at once.

1. A class $\alpha \in H^i(X, \mathcal{F})$ becomes $0$ on the sets of a finite cover by basic open sets.
2. The lower cohomology of all intersections is $0$ by induction.
3. So $\alpha$ comes from a Čech class of this cover by @lem:cech-low.
4. There are no such Čech classes by @lem:cech-standard.

*Step 1.* Let $i \geq 1$, and suppose that the theorem holds in the degrees $q$ with $0 < q < i$. By @prop:drvf-locally-zero each point of $X$ has an open neighborhood on which $\alpha$ is $0$. We can take it of the form $D(f)$. Since $X$ is quasi-compact, finitely many of these sets, $D(f_1), \dots, D(f_n)$, cover $X$.

*Step 2.* The intersection $U_{i_0 \dots i_p}$ is $D(g)$ with $g = f_{i_0} \cdots f_{i_p}$. It is the affine scheme $\operatorname{Spec} A_g$, and $\mathcal{F}|_{D(g)}$ is quasi-coherent. So $H^q(D(g), \mathcal{F}) = 0$ for $0 < q < i$. For $i = 1$ there is nothing to show here.

*Step 3.* By @lem:cech-low the kernel of $H^i(X, \mathcal{F}) \to \prod_j H^i(D(f_j), \mathcal{F})$ is $\check{H}^i(\mathfrak{U}, \mathcal{F})$ for $\mathfrak{U} = (D(f_j))_j$. The class $\alpha$ lies in this kernel.

*Step 4.* By @thm:qcoh-affine $\mathcal{F} = \widetilde{M}$ with $M = \Gamma(X, \mathcal{F})$. So $\check{H}^i(\mathfrak{U}, \mathcal{F}) = 0$ by @lem:cech-standard, and $\alpha = 0$.
:::

Both hypotheses are needed. The punctured plane is not affine and has the class of $\frac{1}{xy}$. On the affine line over a field there is a sheaf of abelian groups with $H^1 \cong \mathbb{Z}$ (@ex:shfc-sharp). It is not quasi-coherent.

::: pitfall pit:cech-affine-all
The theorem does not say that an affine scheme has no cohomology. Its topological space can have nonzero groups $H^i$ for other sheaves of abelian groups, and the units $\mathcal{O}_X^\times$ form such a sheaf: $H^1(X, \mathcal{O}_X^\times) = \operatorname{Pic}(X)$ by @cor:shfc-picard. For $A = \mathbb{Z}[\sqrt{-5}]$ this group is not $0$.
:::

::: check chk:cech-affine

1. Write $\frac{1}{30}$ as $a + b + c$ with $a \in \mathbb{Z}[\frac{1}{6}]$, $b \in \mathbb{Z}[\frac{1}{10}]$ and $c \in \mathbb{Z}[\frac{1}{15}]$. Which part of @eq:cech-standard for $\mathbb{Z}$ and $2, 3, 5$ does this show?
2. Where does the proof of @thm:cech-affine use that $X$ is quasi-compact?
3. Let $f \in A$, and let $n = 1$ in @lem:cech-standard. What does the lemma say?
:::
