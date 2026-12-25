---
title: "Link: a Cantor set"
---

This section looks ahead to G1 Topology. The later chapters do not depend on it.

## The dyadic integers as a Cantor set {#sec:padl-link-cantor link=G1}

The Cantor set $C \subset [0, 1]$ consists of the numbers with an expansion in base $3$ that has only the digits $0$ and $2$. Each number in $C$ has exactly one such expansion (N3, @prop:cpt-cantor-digits). An element of $\mathbb{Z}_2$ is also a sequence of two digits.

::: proposition prop:padl-cantor (The ring $\mathbb{Z}_2$ and the Cantor set) {lean="none: the homeomorphism of the 2-adic integers with the Cantor set needs the digit expansion, which Mathlib does not have"}
The map
$$ h \colon \mathbb{Z}_2 \to C , \qquad \sum_{i \geq 0} a_i2^i \mapsto \sum_{i \geq 0} \frac{2a_i}{3^{i + 1}} \qquad (a_i \in \{0, 1\}) $$ {#eq:padl-cantor}
is a homeomorphism.
:::

::: proof
By @thm:padl-expansion and @prop:cpt-cantor-digits the map is bijective. Let $x, y \in \mathbb{Z}_2$ with $\lvert x - y \rvert_2 \leq 2^{-k}$. Then the first $k$ digits agree, and $\lvert h(x) - h(y) \rvert \leq \sum_{i \geq k} 2 \cdot 3^{-i - 1} = 3^{-k}$. So $h$ is continuous. Since $\mathbb{Z}_2$ is compact (@prop:padl-compact), the inverse map is continuous too (@thm:mcont-compact-bijection).
:::

The first digit decides whether $x$ is even or odd, and in $C$ it decides between the left and the right third (@fig:padl-cantor).

::: figure fig:padl-cantor {fig=t2-padl-cantor width=0.95}
Three steps in the construction of $C$. Each interval carries the class modulo $2$, $4$ or $8$ of the elements of $\mathbb{Z}_2$ that $h$ sends to it.
:::

G1 studies such spaces of sequences as products of finite spaces.
