---
title: A tower of fields
---

## The Brauer groups of a tower {#sec:grss-link-fields link=A5}

Let $k \subseteq L \subseteq M$ be fields, and let $M/k$ and $L/k$ be finite Galois extensions. Put $G = \operatorname{Gal}(M/k)$ and $N = \operatorname{Gal}(M/L)$. Then $N$ is normal in $G$, and $Q = G/N$ is $\operatorname{Gal}(L/k)$. The group $G$ acts on $A = M^\times$, and $A^N = L^\times$. By @thm:grco-hilbert-90 the group $H^1(N, M^\times)$ is $0$. This is the row $q = 1$ of the page, so we are in the situation of @cor:grss-inflation-restriction with $n = 2$. Recall that $\operatorname{Br}(L/k)$ is the subgroup of the Brauer group $\operatorname{Br}(k)$ of the classes that become trivial over $L$, and that it is $H^2(Q, L^\times)$ by @thm:grco-brauer.

::: proposition prop:grss-brauer (Brauer groups in a tower) {lean="none: the statement uses the Lyndon Hochschild Serre spectral sequence, which Mathlib does not have"}
There is an exact sequence
$$ 0 \to \operatorname{Br}(L/k) \to \operatorname{Br}(M/k) \to \operatorname{Br}(M/L)^Q \xrightarrow{\ d_3\ } H^3(Q, L^\times) \to H^3(G, M^\times) . $$ {#eq:grss-brauer}
The first map is the inclusion, and the second one sends the class of $B$ to the class of $B \otimes_k L$. An element $x \in Q$ acts on $\operatorname{Br}(M/L)$ in this way: it sends the class of $B$ to the class of the same ring $B$, in which $a \in L$ now acts as $x^{-1}(a)$ did.
:::

::: proof
The exact sequence is @eq:grss-inflation-restriction for $n = 2$, with @thm:grco-brauer in its first three terms. The first map is inflation. At the end of Chapter 6 we saw that the crossed product of an inflated cocycle has the class of the crossed product of the cocycle, so the map is the inclusion. The second map is restriction, and @exr:grss-brauer-maps shows that it is $[B] \mapsto [B \otimes_k L]$.
:::

The exactness at the first two places is no surprise: a class over $k$ that becomes trivial over $L$ is by definition a class in $\operatorname{Br}(L/k)$. New is the third place. Which classes over $L$ come from $k$? They must be invariant under $\operatorname{Gal}(L/k)$, and the transgression $d_3$ is the only obstruction to the converse.

::: example ex:grss-cyclic-tower (A cyclic step at the bottom)
Let $Q = \operatorname{Gal}(L/k)$ be cyclic. By the period $2$ and Hilbert's Theorem 90, $H^3(Q, L^\times) \cong H^1(Q, L^\times) = 0$. So every class in $\operatorname{Br}(M/L)^Q$ is the class of $B \otimes_k L$ for some central simple algebra $B$ over $k$. For $L = \mathbb{Q}(i)$ and $k = \mathbb{Q}$ this says: a class over $\mathbb{Q}(i)$ that is split by a Galois extension $M$ of $\mathbb{Q}$ comes from $\mathbb{Q}$ exactly when complex conjugation fixes it.
:::

::: check chk:grss-fields
1. Let $k$ be a finite field. What does @eq:grss-brauer say, if you know that $H^2(C_n, M^\times) = k^\times/N(M^\times) = 0$?
2. Let the degrees $[M : L]$ and $[L : k]$ be coprime. Show with @prop:grss-coprime that $d_3 = 0$ in @eq:grss-brauer.
:::
