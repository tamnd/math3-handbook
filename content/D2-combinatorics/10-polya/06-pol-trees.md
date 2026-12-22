---
title: Trees and molecules
---

Pólya wrote his theorem to count chemical compounds, and his main examples are trees. This section shows that the multiset construction of Chapter 7 is the cycle index of the symmetric group in disguise. Then it counts the alkanes and the alcohols, which need multisets of a fixed size.

## The cycle index of the symmetric group

Let $Z(S_0) = 1$.

::: theorem thm:pol-symmetric-cycle-index (The symmetric groups together) {lean="none: needs `exp` of power series over polynomials and the cycle type count"}
In the power series in $t$ with coefficients in the polynomials in $p_1, p_2, \dots$,
$$ \sum_{n \ge 0} Z(S_n) \, t^n = \exp \Bigl( \sum_{k \ge 1} \frac{p_k \, t^k}{k} \Bigr) . $$ {#eq:pol-symmetric-gf}
:::

::: proof
The exponential of a sum is the product of the exponentials, so the right side is
$$ \prod_{k \ge 1} \exp \Bigl( \frac{p_k t^k}{k} \Bigr) = \prod_{k \ge 1} \sum_{m_k \ge 0} \frac{p_k^{m_k} t^{k m_k}}{k^{m_k} \, m_k!} . $$
A term of the expanded product picks one $m_k$ for each $k$, with finitely many $m_k \ne 0$. Its power of $t$ is $\sum_k k \, m_k$, and its coefficient is $p_1^{m_1} p_2^{m_2} \cdots / z_m$. The terms with $\sum_k k \, m_k = n$ add up to $Z(S_n)$ by @eq:pol-symmetric.
:::

The exponential formula of Chapter 8 gives the same identity from another side. A permutation of $[n]$ is a set of cycles. Give a cycle of length $k$ the weight $p_k$. There are $(k - 1)!$ cycles on $k$ labels, so the cycles have the exponential generating function $\sum_k (k - 1)! \, p_k t^k / k! = \sum_k p_k t^k / k$. By @thm:lbl-exponential-formula, its exponential is $\sum_n \bigl( \sum_{\sigma \in S_n} p^{m(\sigma)} \bigr) t^n / n!$, and the inner sum divided by $n!$ is $Z(S_n)$.

## Multisets from the cycle index

Let $\mathcal{B}$ be a class of Chapter 7, with $b_n$ objects of size $n$ and the series $B(x)$. A multiset of $j$ objects of $\mathcal{B}$ is a colouring of the places $1, \dots, j$ with the objects of $\mathcal{B}$ as colours, up to every permutation of the places. Give the colour $\beta$ the weight $x^{\lvert \beta \rvert}$. There are infinitely many colours, but only finitely many of each size. So the terms up to $x^N$ of the inventory involve only the finitely many colours of size at most $N$, and @thm:pol-polya applies to them. The power sum @eq:pol-power-sum becomes
$$ p_k = \sum_{\beta \in \mathcal{B}} x^{k \lvert \beta \rvert} = B(x^k) . $$
So the multisets of exactly $j$ objects of $\mathcal{B}$, counted by size, have the series
$$ \operatorname{MSET}_j(\mathcal{B})(x) = Z(S_j) \bigl( B(x), B(x^2), \dots, B(x^j) \bigr) . $$ {#eq:pol-mset-j}
Sum over $j$ with @eq:pol-symmetric-gf at $t = 1$. The result is $\exp \bigl( \sum_k B(x^k)/k \bigr)$, the series of @thm:smb-multiset. In the same way, $Z(C_j)$ at $p_k = B(x^k)$ counts the cycles of $j$ objects, and the sum over $j$ is @eq:smb-cycle. The constructions of Chapter 7 are the cases $G = S_j$ and $G = C_j$ of Pólya's theorem.

For $j = 2$, @eq:pol-mset-j gives $\frac{1}{2} \bigl( B(x)^2 + B(x^2) \bigr)$. The term $B(x)^2$ counts the ordered pairs, and $B(x^2)$ adds back the pairs of two equal objects, which $B(x)^2$ counts once and not twice. For the rooted trees, a root carries a multiset of subtrees of any number, and
$$ H(x) = x \sum_{j \ge 0} Z(S_j) \bigl( H(x), H(x^2), \dots \bigr) $$
is @eq:smb-rooted-trees again.

## Alkanes and alcohols

An alkane $\mathrm{C}_n \mathrm{H}_{2n+2}$ is a tree of $n$ carbon atoms, each with at most 4 neighbours, as in Chapter 7. Remove one hydrogen atom from an alkane. The result is an [alkyl radical]{.idx} $\mathrm{C}_n \mathrm{H}_{2n+1}$, with one free bond at a carbon atom. Put a group $\mathrm{OH}$ at the free bond, and the result is an [alcohol]{.idx} $\mathrm{C}_n \mathrm{H}_{2n+1} \mathrm{OH}$. So the alcohols with $n$ carbon atoms are the radicals with $n$ carbon atoms.

A radical is a rooted tree: the root is the carbon atom with the free bond. The root has three other bonds, and each holds a hydrogen atom or a smaller radical. Let $\mathcal{R}$ be the class of the radicals together with one object of size 0, the hydrogen atom. Then a radical of size $n \ge 1$ is a root and a multiset of exactly 3 objects of $\mathcal{R}$ with total size $n - 1$. By @eq:pol-mset-j with $j = 3$ and @eq:pol-s3-s4,
$$ R(x) = 1 + \frac{x}{6} \bigl( R(x)^3 + 3 R(x) R(x^2) + 2 R(x^3) \bigr) . $$ {#eq:pol-radicals}
The coefficient of $x^n$ on the right depends only on $r_0, \dots, r_{n-1}$, so the equation finds the $r_n$ one by one:
$$ r_n = 1, 1, 1, 2, 4, 8, 17, 39, 89, 211, 507 \qquad (n = 0, \dots, 10) . $$
There are 2 propanols and 4 butanols, and the 8 pentanols.

An alkane with one marked carbon atom is a root and a multiset of exactly 4 objects of $\mathcal{R}$, with the series $x \, Z(S_4) \bigl( R(x), \dots, R(x^4) \bigr)$. To remove the mark we use the idea of Otter's formula @eq:smb-otter. Each bond between two carbon atoms cuts the tree into two radicals, and an unordered pair of radicals has the series $\frac{1}{2} \bigl( (R(x) - 1)^2 + (R(x^2) - 1) \bigr)$. The bonds whose two sides are the same radical have the series $R(x^2) - 1$. As for Otter's formula, in each tree the kinds of carbon atoms outnumber the kinds of bonds with two different sides by exactly 1. So the alkanes have the series
$$ A(x) = x \, Z(S_4) \bigl( R(x), \dots, R(x^4) \bigr) - \frac{1}{2} \Bigl( \bigl( R(x) - 1 \bigr)^2 - \bigl( R(x^2) - 1 \bigr) \Bigr) . $$ {#eq:pol-alkanes}
Its coefficients are
$$ a_n = 1, 1, 1, 2, 3, 5, 9, 18, 35, 75, 159, 355, 802 \qquad (n = 1, \dots, 13) . $$
@fig:pol-alkanes draws the alkanes with up to 6 carbon atoms.

::: figure fig:pol-alkanes {fig=d2-pol-alkanes width=1.0}
The carbon trees of the alkanes with 1 to 6 carbon atoms, with the hydrogen atoms left out. The rows hold 1, 1, 1, 2, 3 and 5 trees. Each carbon atom with 4 carbon neighbours is coloured: the first is in neopentane, $\mathrm{C}_5 \mathrm{H}_{12}$, and the second in 2,2-dimethylbutane, $\mathrm{C}_6 \mathrm{H}_{14}$.
:::

`Alkyl` and `Alkanes` in `examples/D2/polya` compute these series with @eq:pol-radicals and @eq:pol-alkanes, and the tests compare them with the sequences A000598 and A000602 of the OEIS. A. Cayley counted the alkanes up to $n = 13$ in 1875 by another method, with the centres of the trees [@cayley1875]. His totals for $n = 12$ and $n = 13$ were 357 and 799, and the correct values 355 and 802 were found later [@rains1999]. G. Pólya derived equations like @eq:pol-radicals and @eq:pol-alkanes in 1937, as the main application of his theorem [@polya1937].

::: check chk:pol-trees
1. Expand @eq:pol-symmetric-gf up to $t^3$, and compare with $Z(S_3)$.
2. Use @eq:pol-radicals to find $r_4 = 4$, and draw the 4 butyl radicals.
3. Find $a_4$ from @eq:pol-alkanes.
:::
