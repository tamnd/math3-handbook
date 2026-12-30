---
title: Serre's relations and local nilpotence
---

From now on $A$ is a generalized Cartan matrix. Then $\mathfrak{r}$ contains the Serre elements, and as a result $\operatorname{ad} e_i$ and $\operatorname{ad} f_i$ are locally nilpotent.

For $i \neq j$ let $x_k = (\operatorname{ad} e_i)^k e_j$. The elements $f_i, -\alpha_i^\vee, e_i$ satisfy $[-\alpha_i^\vee, f_i] = 2f_i$, $[-\alpha_i^\vee, e_i] = -2e_i$ and $[f_i, e_i] = -\alpha_i^\vee$, so they form an $\mathfrak{sl}_2$-triple with $f_i$ in the role of $e$ and $e_i$ in the role of $f$. Apply @lem:sltw-commutation to the operators $\operatorname{ad}$ on $\mathfrak{g}(A)$ and to $e_j$, using $[f_i, e_j] = 0$ and $[-\alpha_i^\vee, e_j] = -a_{ij} e_j$:
$$ [f_i, x_k] = -k\,(a_{ij} + k - 1)\, x_{k-1} \qquad (k \ge 1). $$ {#eq:kmal-string-general}
This is @eq:kmal-string of @sec:kmal-opening for every matrix.

::: example ex:kmal-serre-sl3 (Why $[e_1, [e_1, e_2]]$ lies in $\mathfrak{r}$ for $\mathfrak{sl}_3$)
Let $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ and $x = [e_1, [e_1, e_2]] = x_2$. By @eq:kmal-string-general, $[f_1, x] = -2(-1 + 1)x_1 = 0$. Next, $\operatorname{ad} f_2$ commutes with $\operatorname{ad} e_1$, so $[f_2, x] = [e_1, [e_1, -\alpha_2^\vee]] = [e_1, a_{21} e_1] = 0$. In $\mathfrak{g}(A)$, @lem:kmal-vacuum then gives $x = 0$. So in $\tilde{\mathfrak{g}}(A)$ the element $x$ is not zero, since $\tilde{\mathfrak{n}}_+$ is free, but it lies in $\mathfrak{r}$.
:::

::: theorem thm:kmal-serre (Serre's relations hold) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Let $A$ be a generalized Cartan matrix. In $\mathfrak{g}(A)$, for all $i \neq j$,
$$ (\operatorname{ad} e_i)^{1 - a_{ij}}\, e_j = 0, \qquad (\operatorname{ad} f_i)^{1 - a_{ij}}\, f_j = 0. $$ {#eq:kmal-serre}
:::

::: proof
Let $m = 1 - a_{ij}$, a positive integer, and $x = x_m$. By @lem:kmal-vacuum it is enough to show $[f_k, x] = 0$ for every $k$.

*Case $k \notin \{i, j\}$.* Then $[f_k, e_i] = 0$, so $\operatorname{ad} f_k$ commutes with $\operatorname{ad} e_i$, and $[f_k, x] = (\operatorname{ad} e_i)^m [f_k, e_j] = 0$.

*Case $k = j$.* Again $\operatorname{ad} f_j$ commutes with $\operatorname{ad} e_i$, so $[f_j, x] = -(\operatorname{ad} e_i)^m \alpha_j^\vee$. Now $[e_i, \alpha_j^\vee] = -a_{ji} e_i$ and $[e_i, e_i] = 0$. If $m \ge 2$, this gives $(\operatorname{ad} e_i)^m \alpha_j^\vee = 0$. If $m = 1$, then $a_{ij} = 0$, so $a_{ji} = 0$ by @def:gcmx-generalized-cartan, and $[e_i, \alpha_j^\vee] = 0$.

*Case $k = i$.* By @eq:kmal-string-general, $[f_i, x_m] = -m(a_{ij} + m - 1)x_{m-1} = 0$, since $a_{ij} + m - 1 = 0$.

So $x = 0$. The Chevalley involution maps $x$ to $\pm(\operatorname{ad} f_i)^m f_j$, which gives the second relation.
:::

For $a_{ij} = 0$ the relation says $[e_i, e_j] = 0$. The theorem is sharp: if $1 \le k \le -a_{ij}$, then $a_{ij} + k - 1 < 0$, so @eq:kmal-string-general and induction from $x_0 = e_j$ give $x_k \neq 0$. The degree $\alpha_j + k\alpha_i$ of the free algebra $\tilde{\mathfrak{n}}_+$ is spanned by $x_k$. Indeed, take a bracket of $e_{i_1}, \dots, e_{i_{k+1}}$ nested to the right, with one letter $e_j$. Its two innermost letters must be $e_i$ and $e_j$, or the bracket is $0$. So
$$ \operatorname{mult}(\alpha_j + k\alpha_i) = 1 \text{ for } 0 \le k \le -a_{ij}, \qquad \alpha_j + k\alpha_i \notin \Delta \text{ for } k > -a_{ij}. $$

A linear map $T$ on a vector space $V$ is a **locally nilpotent operator** if for each $v \in V$ there is an $N$ with $T^N v = 0$. A [[nilpotent-operator|nilpotent]] map on a finite-dimensional space is locally nilpotent. On $\mathbb{C}[t]$ the derivative $d/dt$ is locally nilpotent, but no power of it is $0$.

::: proposition prop:kmal-locally-nilpotent (Local nilpotence) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Let $A$ be a generalized Cartan matrix. The maps $\operatorname{ad} e_i$ and $\operatorname{ad} f_i$ are locally nilpotent on $\mathfrak{g}(A)$.
:::

::: proof
Since $\operatorname{ad} e_i$ is a derivation (@def:lalg-derivation), induction on $N$ gives the Leibniz formula
$$ (\operatorname{ad} e_i)^N [y, z] = \sum_{p=0}^{N} \binom{N}{p} \big[(\operatorname{ad} e_i)^p y,\ (\operatorname{ad} e_i)^{N-p} z\big]. $$
If $(\operatorname{ad} e_i)^P y = 0$ and $(\operatorname{ad} e_i)^R z = 0$, then each term with $N = P + R$ vanishes. So the set of $y$ killed by some power of $\operatorname{ad} e_i$ is a subalgebra. It contains the generators: $(\operatorname{ad} e_i)\, e_i = 0$; $e_j$ for $j \neq i$ by @thm:kmal-serre; $(\operatorname{ad} e_i)^2 h = 0$ for $h \in \mathfrak{h}$; $[e_i, f_j] = 0$ for $j \neq i$; and $(\operatorname{ad} e_i)^3 f_i = [e_i, [e_i, \alpha_i^\vee]] = -2[e_i, e_i] = 0$. So it is $\mathfrak{g}(A)$. Apply $\omega$ for $\operatorname{ad} f_i$.
:::

::: pitfall pit:kmal-serre-not-definition
Do not define $\mathfrak{g}(A)$ as $\tilde{\mathfrak{g}}(A)$ divided by the ideal of the Serre elements. That ideal lies in $\mathfrak{r}$ by @thm:kmal-serre, but the theorem does not say that it is all of $\mathfrak{r}$. For symmetrizable $A$, Chapter 7 proves that the two ideals are equal.
:::

::: check chk:kmal-serre
For $A = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$, write the relation of @thm:kmal-serre for $i = 1$, $j = 2$, and list the $k \ge 0$ for which $k\alpha_1 + \alpha_2$ is a root.
:::
