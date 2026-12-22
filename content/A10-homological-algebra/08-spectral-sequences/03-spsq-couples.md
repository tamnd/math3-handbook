---
title: Exact couples
---

## One triangle instead of many sequences

Let $C$ be a complex of modules with a chain of subcomplexes $F^pC \supseteq F^{p+1}C$ for $p \in \mathbb{Z}$. For each $p$ there is the long exact sequence of $0 \to F^{p+1}C \to F^pC \to F^pC/F^{p+1}C \to 0$. The groups of the subcomplexes occur in two of these sequences each. Put
$$ D^{p,q} = H^{p+q}(F^pC) , \qquad E^{p,q} = H^{p+q}(F^pC/F^{p+1}C) . $$ {#eq:spsq-filtered-couple}
Then all the sequences fit into one triangle of bigraded modules.

::: definition def:spsq-exact-couple (Exact couple)
An **exact couple** consists of two modules $D$ and $E$ and three homomorphisms
$$ D \xrightarrow{\ i\ } D \xrightarrow{\ j\ } E \xrightarrow{\ k\ } D \xrightarrow{\ i\ } D $$ {#eq:spsq-couple}
such that $\operatorname{im} i = \ker j$, $\operatorname{im} j = \ker k$ and $\operatorname{im} k = \ker i$. Its *differential* is $d = jk\colon E \to E$.
:::

Since $kj = 0$, we have $dd = j(kj)k = 0$. For @eq:spsq-filtered-couple, $i$ is induced by the inclusions, $j$ by the projections, and $k$ is the connecting morphism. The *bidegree* of a homomorphism is the pair by which it changes $(p, q)$. Here it is $(-1, 1)$ for $i$, $(0, 0)$ for $j$ and $(1, 0)$ for $k$. So $d$ has the bidegree $(1, 0)$, as $d_1$ should have.

::: theorem thm:spsq-derived-couple (Derived couple)
Let $(D, E, i, j, k)$ be an exact couple. Put $D' = iD$, and let $E' = \ker d/\operatorname{im} d$. Then
$$ i'(y) = i(y), \qquad j'(ix) = [jx], \qquad k'[e] = ke $$ {#eq:spsq-derived}
are well defined homomorphisms, and $(D', E', i', j', k')$ is again an exact couple.
:::

::: proof
*The map $j'$.* Since $d(jx) = jkjx = 0$, the element $jx$ has a class. If $ix = ix'$, then $x - x' \in \ker i = \operatorname{im} k$. So $jx - jx' \in jkE = \operatorname{im} d$, and the classes are equal.

*The map $k'$.* If $de = 0$, then $ke \in \ker j = iD = D'$. If $e = de'$, then $ke = kjke' = 0$.

*Exactness at the first $D'$.* An element of $\ker i'$ is an element of $iD \cap \ker i = \ker j \cap \operatorname{im} k$. So it is $ke$ with $jke = 0$, and these are the elements $k'[e]$.

*Exactness at the second $D'$.* We have $j'(ix) = 0$ exactly when $jx = jke$ for some $e \in E$. This means $x \in \operatorname{im} k + \ker j = \ker i + iD$. That is the same as $ix \in i(iD) = i'D'$.

*Exactness at $E'$.* We have $k'j'(ix) = kjx = 0$. If $k'[e] = ke = 0$, then $e = jx$ for some $x$, and $[e] = j'(ix)$.
:::

The *derived couple* has a differential $d' = j'k'$ on $E'$, and we can derive it again. So an exact couple $(D, E)$ gives a sequence of couples $(D_r, E_r)$ for $r \geq 1$ with $D_1 = D$ and $E_1 = E$, and the cohomology of $(E_r, d_r)$ is $E_{r+1}$. This is a spectral sequence that starts at $a = 1$. @fig:spsq-couple shows the step.

::: figure fig:spsq-couple {fig=a10-spsq-couple width=0.95}
An exact couple and its derived couple. The new $D$ is the image of $i$, and the new $E$ is the cohomology of $d = jk$. The map $j'$ first goes back along $i$, and then follows $j$.
:::

With bidegrees, $j'$ goes from the place of $ix$ back to the place of $x$. So $j'$ has the bidegree of $j$ plus $(1, -1)$, while $i'$ and $k'$ have the bidegrees of $i$ and $k$. After $r - 1$ steps the bidegree of $j_r$ is $(r - 1, 1 - r)$, and $d_r = j_rk_r$ has the bidegree $(r, 1 - r)$. This is the rule @eq:spsq-bidegree. Everything in this section holds in an abelian category, with the covers of Chapter 1 in place of elements.

## The pages in one step

::: proposition prop:spsq-explicit (Explicit pages)
Let $i^{r-1}$ be the $(r-1)$-fold composite of $i$. The $r$-th couple is $D_r = i^{r-1}D$ and
$$ E_r = k^{-1}(i^{r-1}D) \,/\, j(\ker i^{r-1}) . $$ {#eq:spsq-explicit}
The differential $d_r[e]$ is found as follows: write $ke = i^{r-1}x$, and take $[jx]$.
:::

@exr:spsq-one-step asks for the proof. The rule explains the correction in @eq:spsq-corrected. For a filtered complex let $e$ be the class of an element $c \in F^pC$ with $dc \in F^{p+1}C$. Then $ke$ is the class of $dc$ in $H(F^{p+1}C)$. It is in the image of $i^{r-1}$ exactly when there is $b \in F^{p+1}C$ with $d(c - b) \in F^{p+r}C$. In this case $d_r[e]$ is the class of $d(c - b)$. So an element lives to page $r$ when a correction from later layers makes its differential fall by $r$ layers.

::: example ex:spsq-bockstein (The Bockstein couple of a group of order four)
Let $C$ be a complex of torsion-free abelian groups and $\ell$ a prime. The sequence @eq:lexh-n for $n = \ell$ gives an exact couple with $D = \bigoplus_n H^n(C)$ and $E = \bigoplus_n H^n(C/\ell C)$. Here $i$ is multiplication by $\ell$, $j$ is reduction and $k$ is the connecting morphism. There is only one grading, and every $d_r$ raises it by $1$. The differential $d_1$ is the Bockstein homomorphism of @prop:lexh-bockstein.

Take $\ell = 2$ and let $C$ be $\mathbb{Z} \xrightarrow{4} \mathbb{Z}$ in the degrees $0$ and $1$, as in @ex:lexh-four. Then $D = \mathbb{Z}/4$ in degree $1$, and $E$ has a generator $e$ in degree $0$ and a generator $f$ in degree $1$. We have $j(1) = f$ and $kf = 0$. Since $4 = 2 \cdot 2$, also $ke = 2$.

*Page 1.* $d_1e = j(2) = 2f = 0$. So $E_2 = E$, and $D_2 = 2D = \{0, 2\}$.

*Page 2.* $ke = 2 = i(1)$, so $d_2e = [j(1)] = f$. The differential $d_2$ is an isomorphism, and $E_3 = 0$.

So the Bockstein homomorphism does not see the group $\mathbb{Z}/4$, but the second page does. In general the pages find all torsion of order a power of $\ell$ (@exr:spsq-bockstein-torsion).
:::

::: algorithm alg:spsq-couple (Derived couple of finite groups)
Input: an exact couple of finite abelian groups, each given by the table of its addition, with $i$, $j$ and $k$ as lists of values. Output: the derived couple in the same form.

1. List the image of $i$, and keep for each element $y$ of it one $x$ with $ix = y$. The restricted table is $D'$.
2. Compute $d = jk$. List its kernel, and divide the kernel into the cosets of its image. The table of the cosets is $E'$.
3. Put $i'y = iy$, let $j'y$ be the coset of $jx$ for the stored $x$, and let $k'$ of a coset be $k$ of one of its elements.
:::

By @thm:spsq-derived-couple the choices in steps 1 and 3 do not matter. The program works for bigraded couples too, with one group for each $p$. This is its last step. The list `im[p]` contains the elements of $D'$ as elements of $D$, and `rep[p]` has one element of each coset. The tables `newD` and `newE` give the new numbers, and `at` reduces an index to the range of the $p$.

```go file=examples/A10/spsq/couple.go region=derive
for _, y := range im[p] {
    x := back[p][y] // x lies in D[p+1], and i(x) = y
    next.I[p] = append(next.I[p], newD[at(p-1)][c.I[p][y]])
    next.J[p] = append(next.J[p], newE[at(p+1+c.Step)][c.J[at(p+1)][x]])
}
for _, e := range rep[p] {
    next.K[p] = append(next.K[p], newD[at(p+1)][c.K[p][e]])
}
```

## Complexes over a field

Over a field one can say more. Let $C$ be a complex of vector spaces of finite total dimension, with subcomplexes $C = F^sC \supseteq F^{s+1}C \supseteq \cdots \supseteq F^tC = 0$. The *layer* of an element $c \neq 0$ is the largest $p$ with $c \in F^pC$. A basis of $C$ is *adapted* if each $F^pC$ is spanned by the basis elements in it, and if each element of the basis lies in some $C^n$.

::: proposition prop:spsq-adapted (A filtered complex over a field)
The complex $C$ has an adapted basis such that $d$ sends each element of it to $0$ or to another element of it, and different elements that do not go to $0$ to different elements. For $r \geq 1$ the dimension of $E_r^{p,q}$ is the number of basis elements of layer $p$ in degree $p + q$ that do not belong to a pair $x \mapsto y$ whose layers differ by less than $r$.
:::

::: proof
Choose an adapted basis $v_1, \dots, v_m$ in which the layers do not increase. The *last term* of an element is the $v_t$ with the largest $t$ that occurs in it. Go through the basis in this order. For $v_i$ start with $x_i = v_i$. As long as $dx_i \neq 0$ has the same last term as $dx_h$ for some $h < i$, subtract a multiple of $x_h$ from $x_i$ such that this term cancels. The last term of $dx_i$ moves to a smaller index each time, so this ends. Now $x_i$ is $v_i$ plus a combination of earlier elements, which lie in the same layer or in a later one. So $x_1, \dots, x_m$ is adapted.

Let $S$ be the set of the $i$ with $dx_i \neq 0$, and let $v_{\lambda(i)}$ be the last term of $dx_i$. The numbers $\lambda(i)$ for $i \in S$ are different. So we can replace $x_{\lambda(i)}$ by $dx_i$ for all $i \in S$, and the basis stays adapted. The image of $d$ has the basis of all $dx_i$ with $i \in S$. It is also spanned by the $dx_h$ for those $h \in S$ that were not replaced, since $d(dx_i) = 0$. So nothing in $S$ was replaced, and the new basis has the first property.

By this, $C$ is a direct sum of filtered complexes with one or two basis elements, and couples and their derived couples respect direct sums. One element $x$ with $dx = 0$ has $k = 0$, so it stays on all pages. For a pair $dx = y$ with the layers $p$ and $p + r$, the group $H(F^sC)$ is spanned by the class of $y$ for $p < s \leq p + r$, and it is $0$ for all other $s$. If $r = 0$, then $E_1 = 0$. If $r \geq 1$, then $k[x] = [y] = i^{r-1}[y]$, where the last $[y]$ is in $H(F^{p+r}C)$. By @prop:spsq-explicit, $d_1, \dots, d_{r-1}$ are $0$, and $d_r$ sends the class of $x$ to the class of $y$.
:::

::: algorithm alg:spsq-pages (Pages of a filtered complex over a finite field)
Input: a complex over $\mathbb{F}_p$ with an adapted basis $v_1, \dots, v_m$ in which the layers do not increase, and the coefficients of each $dv_i$. Output: the pairs $(i, t)$ of the proof, and so the dimensions of all pages.

1. For $i = 1, \dots, m$ let $w = dv_i$.
2. As long as $w \neq 0$ and there is a stored vector with the same last term, subtract a multiple of it from $w$ such that this term cancels.
3. If $w \neq 0$, store $w$ under the index $t$ of its last term, and write down the pair $(i, t)$. The pair is removed by $d_r$, where $r$ is the layer of $v_t$ minus the layer of $v_i$.
:::

```go file=examples/A10/spsq/pages.go region=reduce
for i, w := range c.D {
    w = slices.Clone(w)
    t := last(w)
    for t >= 0 && stored[t] != nil {
        subtract(w, stored[t], w[t], c.P)
        t = last(w)
    }
    if t >= 0 {
        stored[t] = normalize(w, c.P)
        pairs = append(pairs, Pair{i, t})
    }
}
```

The tests run this program and @alg:spsq-couple on $500$ random filtered complexes, and the dimensions of all pages agree. The elimination is the ordinary one, with a fixed order of the rows and columns. So one elimination contains all pages. This is special to fields.

::: check chk:spsq-couples
1. Find the derived couple of a couple with $E = 0$. What is $i$ in this case?
2. In @ex:spsq-bockstein replace $4$ by $8$. Which differential is not $0$?
3. Run @alg:spsq-pages by hand on the complex @eq:spsq-opening. Which order of the basis do you use, and which pairs do you find?
:::
