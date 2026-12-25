---
title: A filtered complex
---

## Filtrations

We work with modules over a ring.

::: definition def:dbcx-filtered (Filtered complex)
A **filtered complex** is a complex $C$ with subcomplexes $F^pC$ for $p \in \mathbb{Z}$ such that $F^pC \supseteq F^{p+1}C$ for all $p$. The quotient $F^pC/F^{p+1}C$ is its *layer* $p$. The filtration is

1. a **bounded filtration** when for each $n$ there are $s \leq t$ with $F^sC^n = C^n$ and $F^tC^n = 0$;
2. *bounded below* when for each $n$ there is a $t$ with $F^tC^n = 0$;
3. *exhaustive* when $\bigcup_p F^pC = C$.

A morphism of filtered complexes is a morphism of complexes $f\colon C \to C'$ with $f(F^pC) \subseteq F^pC'$ for all $p$.
:::

::: lean def:dbcx-filtered
:::

The numbers $s$ and $t$ may depend on $n$. A bounded filtration is bounded below and exhaustive. @fig:dbcx-filtration shows the layers. The filtration of $C$ gives one of the cohomology:
$$ F^pH^n(C) = \operatorname{im}\big(H^n(F^pC) \to H^n(C)\big) . $$ {#eq:dbcx-limit-filtration}
These are the classes that have a cocycle in $F^pC$.

::: figure fig:dbcx-filtration {fig=a10-dbcx-filtration width=0.95}
A filtered complex with three layers. Each column is one term $C^n$, cut into the parts of the layers $0$, $1$ and $2$. The differential goes to the same layer or to a later one, never back.
:::

## The pages

Chapter 8 got a spectral sequence from the exact couple of the groups $H(F^pC)$. For a filtered complex the pages have a description that uses only elements of $C$. For $r \geq -1$ let
$$ Z_r^{p,q} = \{x \in F^pC^{p+q} : dx \in F^{p+r}C\} . $$ {#eq:dbcx-cycles}
The elements of $Z_r^{p,q}$ are not cocycles, but their differential falls by $r$ layers at least, as in @fig:dbcx-cycles. For $r = 0$ and $r = -1$ the condition is empty, and $Z_r^{p,q} = F^pC^{p+q}$.

::: figure fig:dbcx-cycles {fig=a10-dbcx-cycles width=0.9}
Elements whose differential falls by $r$ layers. The element $x$ lies in $Z_2^{p,q}$, since $dx$ is two layers further. The element $z$ starts $r - 1 = 1$ layer earlier, and $dz$ lies in $F^pC$. On page $2$ the class of $dz$ is $0$.
:::

::: theorem thm:dbcx-filtered (The spectral sequence of a filtered complex) {lean="none: Mathlib has the spectral sequence of a spectral object, but not the spectral sequence of a filtered complex with its pages"}
Let $C$ be a filtered complex. For $r \geq 0$ put
$$ E_r^{p,q} = Z_r^{p,q} \,\big/\, \big( Z_{r-1}^{p+1,q-1} + d Z_{r-1}^{p-r+1,\,q+r-2} \big) . $$ {#eq:dbcx-page}
Then $d$ induces homomorphisms $d_r\colon E_r^{p,q} \to E_r^{p+r,\,q-r+1}$, and these are the pages of a spectral sequence that starts at $0$. Its first two pages are
$$ E_0^{p,q} = F^pC^{p+q}/F^{p+1}C^{p+q}, \qquad E_1^{p,q} = H^{p+q}(F^pC/F^{p+1}C) . $$ {#eq:dbcx-first-pages}
A morphism of filtered complexes induces a morphism of the spectral sequences.
:::

::: proof
We write only the first index, since the total degree gives the second one. Let $N_r^p = Z_{r-1}^{p+1} + dZ_{r-1}^{p-r+1}$ be the denominator. Both parts of it lie in $Z_r^p$.

*The map $d_r$.* If $x \in Z_r^p$, then $dx \in F^{p+r}C$ and $ddx = 0$, so $dx \in Z_r^{p+r}$. The map $d$ sends $Z_{r-1}^{p+1}$ to $dZ_{r-1}^{(p+r)-r+1}$, which is a part of $N_r^{p+r}$, and it sends $dZ_{r-1}^{p-r+1}$ to $0$. So $d_r[x] = [dx]$ is well defined, and $d_rd_r = 0$.

*The kernel.* Let $d_r[x] = 0$. Then $dx = y + dz$ with $y \in Z_{r-1}^{p+r+1}$ and $z \in Z_{r-1}^{p+1}$. So $x - z \in F^pC$ and $d(x - z) = y \in F^{p+r+1}C$. Thus $x - z \in Z_{r+1}^p$, and it has the same class as $x$. Conversely, if $x \in Z_{r+1}^p$, then $dx \in Z_{r-1}^{p+r+1}$ and $d_r[x] = 0$. So the kernel is the image of $Z_{r+1}^p$ in $E_r^p$.

*The cohomology.* The image of the $d_r$ that arrives is the image of $dZ_r^{p-r}$. We have $dZ_{r-1}^{p-r+1} \subseteq dZ_r^{p-r}$. So the cohomology at the place is $Z_{r+1}^p$ modulo its intersection with $Z_{r-1}^{p+1} + dZ_r^{p-r}$. Since $dZ_r^{p-r} \subseteq Z_{r+1}^p$, this intersection is
$$ \big(Z_{r-1}^{p+1} \cap Z_{r+1}^p\big) + dZ_r^{p-r} = Z_r^{p+1} + dZ_r^{p-r} = N_{r+1}^p . $$
So the cohomology is $E_{r+1}^p$.

*The first pages.* For $r = 0$ the denominator is $F^{p+1}C + dF^{p+1}C = F^{p+1}C$. For $r = 1$ we have $E_1^p = Z_1^p/(F^{p+1}C + dF^pC)$. The numerator consists of the elements of $F^pC$ that are cocycles modulo $F^{p+1}C$, and the denominator of those that are coboundaries modulo $F^{p+1}C$.

A morphism $f$ of filtered complexes maps the $Z_r^p$ and the $N_r^p$ of $C$ to those of $C'$.
:::

So a class on page $r$ has a representative $x$ with $dx \in F^{p+r}C$, and $d_r$ sends it to the class of $dx$. An $x$ whose differential falls by one layer only may have a better representative, which differs from it by an element of a later layer.

::: proposition prop:dbcx-first-differential (The first differential) {lean="none: the statement uses the spectral sequence of a filtered complex in an abelian category, which Mathlib does not have"}
The map $d_1\colon H^{p+q}(F^pC/F^{p+1}C) \to H^{p+q+1}(F^{p+1}C/F^{p+2}C)$ is the connecting morphism of
$$ 0 \to F^{p+1}C/F^{p+2}C \to F^pC/F^{p+2}C \to F^pC/F^{p+1}C \to 0 . $$ {#eq:dbcx-two-layers}
:::

::: proposition prop:dbcx-couple-agrees (Agreement with the couple) {lean="none: the statement uses exact couples, which Mathlib does not have"}
The spectral sequence of the exact couple @eq:spsq-filtered-couple has the pages @eq:dbcx-page for $r \geq 1$, with the same differentials.
:::

@exr:dbcx-first-differential and @exr:dbcx-couple-agrees ask for the proofs.

::: example ex:dbcx-two-adic (Powers of two)
Let $C$ be $\mathbb{Z}/8 \xrightarrow{m} \mathbb{Z}/8$ in the degrees $0$ and $1$, with $F^pC = 2^pC$ for $0 \leq p \leq 3$. There are three layers, and each is $\mathbb{Z}/2$ in both degrees. The generator of layer $p$ is the class of $2^p$.

For $m = 2$ the differential is $0$ in each layer, so $E_1 = E_0$. We have $d(2^p) = 2^{p+1}$, so $d_1$ is an isomorphism from the layer $p$ in degree $0$ to the layer $p + 1$ in degree $1$, for $p = 0, 1$. What is left on page $2$ is the class of $4$ in degree $0$ and layer $2$, and the class of $1$ in degree $1$ and layer $0$. This is $E_\infty$. In fact $H^0(C) = \{0, 4\}$ and $H^1(C) = (\mathbb{Z}/8)/2$.

For $m = 4$ we have $d(2^p) = 2^{p+2}$. So $d_1 = 0$, and $d_2$ is an isomorphism from layer $0$ to layer $2$. The page $E_3 = E_\infty$ has the layers $1$ and $2$ in degree $0$ and the layers $0$ and $1$ in degree $1$. So $H^0(C)$ and $H^1(C)$ have order $4$. Both are cyclic, but the pages do not say this.
:::

## Convergence

::: theorem thm:dbcx-convergence (Bounded filtrations) {lean="none: the statement uses the spectral sequence of a filtered complex in an abelian category, which Mathlib does not have"}
Let $C$ be a complex with a bounded filtration. Then for each place $(p, q)$ the pages $E_r^{p,q}$ are the same for all large $r$, and
$$ E_\infty^{p,q} \cong F^pH^{p+q}(C)/F^{p+1}H^{p+q}(C) . $$ {#eq:dbcx-limit}
The filtration of each $H^n(C)$ is finite. So $E_1^{p,q} = H^{p+q}(F^pC/F^{p+1}C) \Rightarrow H^{p+q}(C)$, and this is natural in the filtered complex $C$.
:::

::: proof
Let $n = p + q$. Let $F^tC^{n+1} = 0$, and let $F^sC^{n-1} = C^{n-1}$. For $r > t - p$ the elements of $Z_{r-1}^{p+1}$ and $Z_r^p$ are cocycles. For $r > p - s$ we have $dZ_{r-1}^{p-r+1} = dC^{n-1} \cap F^pC$. Let $Z$ be the module of cocycles of degree $n$ and $B = dC^{n-1}$. For all large $r$ we get
$$ E_r^{p,q} = (Z \cap F^pC) \,/\, \big( (Z \cap F^{p+1}C) + (B \cap F^pC) \big) , $$ {#eq:dbcx-stable}
and $d_r = 0$ at this place. On the other side $F^pH^n(C) = \big((Z \cap F^pC) + B\big)/B$. So
$$ F^pH^n(C)/F^{p+1}H^n(C) = (Z \cap F^pC) \,/\, \big( (Z \cap F^pC) \cap ((Z \cap F^{p+1}C) + B) \big) . $$
Since $Z \cap F^{p+1}C \subseteq Z \cap F^pC$, the intersection is $(Z \cap F^{p+1}C) + (B \cap F^pC)$. This is the denominator of @eq:dbcx-stable. The filtration of $H^n(C)$ is finite because that of $C^n$ is.
:::

If $C^n$ is the direct sum of infinitely many layers, the filtration is not bounded. The next theorem needs a bound on one side only.

::: theorem thm:dbcx-bounded-below (Exhaustive filtrations that are bounded below) {lean="none: the statement uses the spectral sequence of a filtered complex in an abelian category, which Mathlib does not have"}
Let the filtration of $C$ be exhaustive and bounded below. For each place $(p, q)$ the differentials $d_r$ that leave are $0$ for all large $r$, and $E_\infty^{p,q}$ is the colimit of the epimorphisms $E_r^{p,q} \to E_{r+1}^{p,q}$. The isomorphism @eq:dbcx-limit holds. For each $n$ we have $F^tH^n(C) = 0$ for some $t$, and $\bigcup_p F^pH^n(C) = H^n(C)$.
:::

::: proof
As before, the elements of $Z_r^p$ and $Z_{r-1}^{p+1}$ are cocycles for $r > t - p$. So $d_r = 0$ on $E_r^p$, and $E_r^p$ is $Z \cap F^pC$ modulo $(Z \cap F^{p+1}C) + dZ_{r-1}^{p-r+1}$. Here $dZ_{r-1}^{p-r+1} = d(F^{p-r+1}C^{n-1}) \cap F^pC$. These submodules increase with $r$, and their union is $B \cap F^pC$, because the filtration is exhaustive. So the colimit is the quotient in @eq:dbcx-stable, and the second half of the last proof applies. If $F^tC^n = 0$, then $F^tH^n(C) = 0$. Each cocycle lies in some $F^pC$, so the $F^pH^n(C)$ fill $H^n(C)$.
:::

We write $E_1^{p,q} \Rightarrow H^{p+q}(C)$ in this case as well, although the limit page can have infinitely many places in one total degree.

::: proposition prop:dbcx-comparison (Comparison of filtered complexes) {lean="none: the statement uses the spectral sequence of a filtered complex in an abelian category, which Mathlib does not have"}
Let $f\colon C \to C'$ be a morphism of filtered complexes whose filtrations are exhaustive and bounded below. If $f$ induces an isomorphism on $E_r$ for one $r \geq 0$, then $f$ is a quasi-isomorphism.
:::

::: proof
The isomorphism on $E_r$ commutes with $d_r$, so $f$ is an isomorphism on all later pages and on the colimits $E_\infty$. By @eq:dbcx-limit it is an isomorphism on $F^pH^n/F^{p+1}H^n$ for all $p$ and $n$. Choose $t$ with $F^tH^n(C) = F^tH^n(C') = 0$. By the five lemma (@thm:chcx-five) and descending induction on $p$, the map $F^pH^n(C) \to F^pH^n(C')$ is an isomorphism for all $p \leq t$. The union over $p$ is $H^n(C) \to H^n(C')$.
:::

::: check chk:dbcx-filtered
1. In @ex:dbcx-two-adic let $m = 1$. Which pages are $0$?
2. Where does the proof of @thm:dbcx-filtered use that $F^{p+1}C$ is a subcomplex?
3. A filtration has $F^pC = C$ for $p \leq 0$ and $F^pC = 0$ for $p \geq 3$. Which differentials $d_r$ can be nonzero?
:::
