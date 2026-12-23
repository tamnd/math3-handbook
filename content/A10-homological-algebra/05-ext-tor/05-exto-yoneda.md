---
title: Longer extensions
---

## Extensions of length n

What does an element of $\operatorname{Ext}^2$ describe? Yoneda's answer is a longer exact sequence [@yoneda1954].

::: definition def:exto-yoneda (Yoneda extension) {lean="none: Mathlib has no Yoneda extensions of length n"}
Let $n \geq 1$. A **Yoneda extension** of length $n$ of $A$ by $B$ is an exact sequence
$$ X\colon \quad 0 \to B \to X_{n-1} \to \cdots \to X_1 \to X_0 \to A \to 0 . $$ {#eq:exto-yoneda}
A morphism $X \to X'$ is a morphism of complexes that is the identity on $A$ and $B$. Two extensions of length $n$ are *equivalent* when a chain of morphisms, in any directions, joins them.
:::

For $n \geq 2$ the inner terms can be different although a morphism exists. So we need chains.

Cut $X$ into short exact sequences $0 \to K_{j+1} \to X_j \to K_j \to 0$ for $0 \leq j < n$, with $K_0 = A$ and $K_n = B$. Each has a connecting morphism $\operatorname{Ext}^j(A, K_j) \to \operatorname{Ext}^{j+1}(A, K_{j+1})$. The *class* $c(X) \in \operatorname{Ext}^n(A, B)$ is the image of $1_A$ under all $n$ of them. For $n = 1$ this is @def:exto-class.

::: lemma lem:exto-yoneda-class (The class of a longer extension) {lean="none: the statement uses Yoneda extensions of length n, which Mathlib does not have"}
Let $P \to A$ be a projective resolution, and let $\varphi\colon P \to X$ consist of $\varphi_j\colon P_j \to X_j$ for $j < n$ and $\varphi_n\colon P_n \to B$, commuting with the differentials and with the maps to $A$. Then $c(X) = \varepsilon_n[\varphi_n]$ with $\varepsilon_n = (-1)^{n(n+1)/2}$.
:::

::: proof
Such a $\varphi$ exists by @thm:resl-comparison. Let $\bar\varphi_j\colon P_j \to K_j$ be the composite of $\varphi_j$ with $X_j \to K_j$. Then $\bar\varphi_0 = \varepsilon$ and $\bar\varphi_n = \varphi_n$. The cocycle $\bar\varphi_j \in \operatorname{Hom}^j(P, K_j)$ lifts to $\varphi_j \in \operatorname{Hom}^j(P, X_j)$, and $d(\varphi_j) = (-1)^{j+1}\varphi_jd = (-1)^{j+1}\bar\varphi_{j+1}$. So the connecting morphism sends $[\bar\varphi_j]$ to $(-1)^{j+1}[\bar\varphi_{j+1}]$. The product of the signs for $j = 0, \dots, n - 1$ is $\varepsilon_n$.
:::

::: theorem thm:exto-yoneda (Yoneda) {lean="none: the statement uses Yoneda extensions of length n, which Mathlib does not have"}
For $n \geq 1$ the map $X \mapsto c(X)$ is a bijection from the equivalence classes of extensions of length $n$ of $A$ by $B$ to $\operatorname{Ext}^n(A, B)$.
:::

::: proof
A morphism $X \to X'$ maps the sequences of the $K_j$ to those of the $K'_j$. So $c(X) = c(X')$ by naturality.

*Onto.* Let $h\colon P_n \to B$ satisfy $hd_{n+1} = 0$. Let $K = \operatorname{im} d_n \subseteq P_{n-1}$ and $h = \bar hd_n$ with $\bar h\colon K \to B$. As in @eq:exto-pushout put $S = (B \oplus P_{n-1})/\{(\bar hk, -k) : k \in K\}$, and let $X(h)$ be
$$ 0 \to B \to S \to P_{n-2} \to \cdots \to P_0 \to A \to 0 . $$ {#eq:exto-xh}
Here $S \to P_{n-2}$ is $[b, x] \mapsto d_{n-1}x$, or $\varepsilon x$ to $A$ if $n = 1$. This is exact for the same reasons. The identities of the $P_j$ with $j \leq n - 2$, the map $x \mapsto [0, x]$ and $h$ form a lift, so $c(X(h)) = \varepsilon_n[h]$.

*One to one.* First, let $X$ be any extension of length $n$, with a lift $\varphi$ and $h = \varphi_n$. The maps $\varphi_j$ for $j \leq n - 2$ and the map $S \to X_{n-1}$, $[b, x] \mapsto b + \varphi_{n-1}x$, form a morphism $X(h) \to X$. It is well defined, because $\varphi_{n-1}$ is $\bar h$ on $K$. So $X$ is equivalent to $X(h)$.

Now let $c(X) = c(X')$. Then $h' - h = gd_n$ for some $g\colon P_{n-1} \to B$. The map $[b, x] \mapsto [b - gx, x]$ sends $(\bar hk, -k)$ to $[\bar hk + gk, -k] = [\bar h'k, -k] = 0$. So it gives a morphism $X(h) \to X(h')$ that is the identity on $B$ and on all $P_j$. Hence $X$, $X(h)$, $X(h')$ and $X'$ are equivalent.
:::

So the classes of extensions of length $n$, when they form a set, can serve as a definition of $\operatorname{Ext}^n$ in an abelian category that has no projective and no injective objects.

## The splice and the product

An extension $X$ of length $p$ of $A$ by $B$ and an extension $Y$ of length $q$ of $B$ by $C$ meet in $B$. The *splice* $Y \circ X$ is
$$ 0 \to C \to Y_{q-1} \to \cdots \to Y_0 \to X_{p-1} \to \cdots \to X_0 \to A \to 0 , $$ {#eq:exto-splice}
where $Y_0 \to X_{p-1}$ is the composite $Y_0 \to B \to X_{p-1}$ in @fig:exto-splice. It is exact, and it has the length $p + q$.

::: figure fig:exto-splice {fig=a10-exto-splice width=0.95}
The splice of two short exact sequences. The colored composite through $B$ joins them to an exact sequence with two inner terms. Each extension of length $n$ is a splice of $n$ short exact sequences.
:::

Resolutions give a second product. Let $P \to A$ and $Q \to B$ be projective resolutions. By @thm:exto-ext-balance and @cor:resl-complex-projective
$$ \operatorname{Ext}^p(A, B) = \operatorname{Hom}_{\mathsf{K}}(P, B[p]) \cong \operatorname{Hom}_{\mathsf{K}}(P, Q[p]), \qquad \operatorname{Ext}^q(B, C) = \operatorname{Hom}_{\mathsf{K}}(Q, C[q]) . $$ {#eq:exto-product-groups}

::: definition def:exto-yoneda-product (Yoneda product) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $\alpha \in \operatorname{Ext}^p(A, B)$ and $\beta \in \operatorname{Ext}^q(B, C)$, with $\tilde\alpha\colon P \to Q[p]$ over $\alpha$. The **Yoneda product** $\beta\alpha \in \operatorname{Ext}^{p+q}(A, C)$ is the class of $\beta[p]\,\tilde\alpha\colon P \to Q[p] \to C[p + q]$.
:::

::: proposition prop:exto-yoneda-product (Properties of the Yoneda product) {lean="none: the proof is long and is left to a later pass"}
1. The product is additive in both factors and associative, and $1_A$ and $1_B$ are neutral.
2. For extensions $X$ of $A$ by $B$ and $Y$ of $B$ by $C$ we have $c(Y \circ X) = c(Y)\,c(X)$, without a sign.
:::

@exr:exto-yoneda-product asks for the proof. So $\operatorname{Ext}_R^\ast(A, A) = \bigoplus_n \operatorname{Ext}_R^n(A, A)$ is a graded ring, the *Ext algebra* of $A$. For $p = 0$ or $q = 0$ the product is the map $b_\ast$ or $a^\ast$ of @sec:exto-extensions.

## Two Ext algebras

::: example ex:exto-algebras (The field over two rings)
Let $k$ be a field on which $x$ acts as $0$.

1. *Over $R = k[x]$.* The resolution $R \xrightarrow{x} R$ gives $\operatorname{Ext}_R^0(k, k) = \operatorname{Ext}_R^1(k, k) = k$, and $0$ in higher degrees. A generator $\xi$ of $\operatorname{Ext}_R^1$ is the class of $0 \to k \to k[x]/(x^2) \to k \to 0$. Here $\xi^2 = 0$, since $\operatorname{Ext}_R^2(k, k) = 0$. So the Ext algebra is $k[\xi]/(\xi^2)$.
2. *Over $R = k[x]/(x^2)$.* The resolution of $k$ has $P_n = R$ with all maps $x$ (@prop:proj-periodic). So $\operatorname{Hom}(P_n, k) = k$ with all maps $0$, and $\operatorname{Ext}_R^n(k, k) = k$ for every $n \geq 0$. Let $\xi$ be the class of $0 \to k \to R \to k \to 0$. The splice of $n$ copies is
$$ 0 \to k \to R \xrightarrow{\ x\ } R \to \cdots \xrightarrow{\ x\ } R \to k \to 0 , $$ {#eq:exto-periodic-splice}
with $n$ terms $R$. The identities of $P_0, \dots, P_{n-1}$ and the augmentation $P_n \to k$ form a lift. So $\xi^n = \varepsilon_n[P_n \to k] \neq 0$. The Ext algebra is the polynomial ring $k[\xi]$.
:::

So each of the two rings gives an Ext algebra that looks like the other one. This is the first case of Koszul duality. The ring $k[x]/(x^3)$ is different (@exr:exto-truncated).

::: check chk:exto-yoneda
1. Let $X$ be an extension of length $2$ whose map $X_1 \to X_0$ is $0$. What are $X_1$ and $X_0$, and what is $c(X)$?
2. Over $\mathbb{Z}$ every extension of length $2$ is equivalent to $0 \to B \xrightarrow{1} B \xrightarrow{0} A \xrightarrow{1} A \to 0$. Why?
3. Over $\mathbb{Z}/4$ write an extension of length $2$ of $\mathbb{Z}/2$ by $\mathbb{Z}/2$ whose class is not $0$.
:::
