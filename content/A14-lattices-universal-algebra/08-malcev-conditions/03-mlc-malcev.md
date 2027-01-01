---
title: "Mal'cev's theorem"
---

Recall from Chapter 7 that $x$, $y$ and $z$ are distinct variables in $X_\omega$. We read a term $p \in T(\{x, y, z\})$ as a term in three variables, in the order $x, y, z$, with the term operation $p^A$ on an algebra $A$. For terms $r_1, r_2, r_3$, let $p(r_1, r_2, r_3)$ be the image of $p$ under the homomorphism $T(\{x, y, z\}) \to T(X_\omega)$ that sends $x, y, z$ to $r_1, r_2, r_3$ (@lem:hsp-term-universal). Let $h \colon T(X_\omega) \to A$ be a homomorphism. Then the composite of the two homomorphisms sends $x, y, z$ to $h(r_1), h(r_2), h(r_3)$. So
$$ h(p(r_1, r_2, r_3)) = p^A(h(r_1), h(r_2), h(r_3)) . $$ {#eq:mlc-substitute}

::: definition def:mlc-malcev-term (Mal'cev term) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
A term $p \in T(\{x, y, z\})$ is a **Mal'cev term** for a class $\mathcal{K}$ of algebras when
$$ \mathcal{K} \models p(x, x, y) \approx y \qquad\text{and}\qquad \mathcal{K} \models p(x, y, y) \approx x . $$ {#eq:mlc-malcev-identities}
A ternary operation $f$ on a set $A$ is a *Mal'cev operation* when $f(a, a, b) = b$ and $f(a, b, b) = a$ for all $a, b \in A$.
:::

Burris and Sankappanavar define Mal'cev terms in this way [@burrissankappanavar1981, Chapter II, Definition 12.8, p. 81]. By @lem:hsp-renaming it does not matter over which set of variables we read the identities. By @eq:mlc-substitute, $p$ is a Mal'cev term for $\mathcal{K}$ exactly when $p^A$ is a Mal'cev operation for each $A \in \mathcal{K}$. The next lemma reads identities off a free algebra. Burris and Sankappanavar prove the case in which $\tau$ identifies some of the variables [@burrissankappanavar1981, Chapter II, Lemma 12.1, pp. 77-78].

::: lemma lem:mlc-substitution (Identities from the free algebra) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\mathcal{V}$ be a variety, let $W \subseteq X_\omega$ be nonempty, and let $F = F_{\mathcal{V}}(W)$. Let $P \subseteq W \times W$, and put $\bar{P} = \{ (\bar{w}, \bar{w}') : (w, w') \in P \}$. Let $\tau \colon T(W) \to T(X_\omega)$ be a homomorphism with $\tau(w) = \tau(w')$ for each $(w, w') \in P$. If $q, q' \in T(W)$ and $(\bar{q}, \bar{q}') \in \operatorname{Cg}^F(\bar{P})$, then $\mathcal{V} \models \tau(q) \approx \tau(q')$.
:::

::: proof
Let $A \in \mathcal{V}$, and let $h \colon T(X_\omega) \to A$ be a homomorphism. By @thm:hsp-free-universal (2) there is a homomorphism $g \colon F \to A$ with $g(\bar{w}) = h(\tau(w))$ for all $w \in W$. The natural map $r \mapsto \bar{r}$ is a homomorphism $T(W) \to F$. So $r \mapsto g(\bar{r})$ and $h \circ \tau$ are homomorphisms $T(W) \to A$ that agree on $W$. By @lem:hsp-term-universal they are equal.

For $(w, w') \in P$ we get $g(\bar{w}) = h(\tau(w)) = h(\tau(w')) = g(\bar{w}')$. So $\bar{P} \subseteq \ker g$. The kernel is a congruence (@def:alc-kernel), so $\operatorname{Cg}^F(\bar{P}) \subseteq \ker g$. Hence $h(\tau(q)) = g(\bar{q}) = g(\bar{q}') = h(\tau(q'))$. This holds for each $A$ and $h$, so $\mathcal{V} \models \tau(q) \approx \tau(q')$.
:::

The plan of the next proof is short. In the free algebra on $x, y, z$, a path from $\bar{x}$ to $\bar{z}$ has a step in $\operatorname{Cg}(\bar{x}, \bar{y})$ and then a step in $\operatorname{Cg}(\bar{y}, \bar{z})$. Permutability gives a path with the steps in the other order, through some $\bar{p}$. The lemma turns each step of the new path into one identity of @eq:mlc-malcev-identities. @fig:mlc-malcev-proof shows the two paths.

::: theorem thm:mlc-malcev (Mal'cev's theorem) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\mathcal{V}$ be a variety. These are equivalent:

(a) $\mathcal{V}$ is congruence permutable;

(b) the free algebra $F_{\mathcal{V}}(\{x, y, z\})$ is congruence permutable;

(c) $\mathcal{V}$ has a Mal'cev term.
:::

::: proof
(a) $\Rightarrow$ (b). By @thm:hsp-free-universal (1), $F_{\mathcal{V}}(\{x, y, z\}) \in \mathsf{SP}(\mathcal{V}) = \mathcal{V}$.

(b) $\Rightarrow$ (c). Let $F = F_{\mathcal{V}}(\{x, y, z\})$, $\theta = \operatorname{Cg}^F(\bar{x}, \bar{y})$ and $\varphi = \operatorname{Cg}^F(\bar{y}, \bar{z})$. Then $\bar{x} \mathrel{\theta} \bar{y} \mathrel{\varphi} \bar{z}$, so $(\bar{x}, \bar{z}) \in \theta \circ \varphi = \varphi \circ \theta$. Each element of $F$ is the class of a term. So there is $p \in T(\{x, y, z\})$ with $\bar{x} \mathrel{\varphi} \bar{p} \mathrel{\theta} \bar{z}$.

Let $\tau_1$ send $x, y, z$ to $x, y, y$. It identifies $y$ and $z$, the pair that generates $\varphi$. By @lem:mlc-substitution with $(\bar{x}, \bar{p}) \in \varphi$, $\mathcal{V} \models x \approx p(x, y, y)$. Let $\tau_2$ send $x, y, z$ to $x, x, y$. It identifies $x$ and $y$, so the lemma with $(\bar{p}, \bar{z}) \in \theta$ gives $\mathcal{V} \models p(x, x, y) \approx y$. So $p$ is a Mal'cev term for $\mathcal{V}$.

(c) $\Rightarrow$ (a). Let $p$ be a Mal'cev term, let $A \in \mathcal{V}$, and write $p$ for $p^A$. Let $\theta, \varphi \in \operatorname{Con} A$ and $a \mathrel{\theta} b \mathrel{\varphi} c$. By @prop:hsp-term-preserved (2),
$$ a = p(a, b, b) \mathrel{\varphi} p(a, b, c) \mathrel{\theta} p(b, b, c) = c . $$
The first step changes only the third argument, from $b$ to $c$. The second changes only the first argument, from $a$ to $b$. So $\theta \circ \varphi \subseteq \varphi \circ \theta$ for all $\theta, \varphi \in \operatorname{Con} A$. Exchange $\theta$ and $\varphi$ for the other inclusion.
:::

::: figure fig:mlc-malcev-proof {fig=a14-mlc-malcev-proof width=0.75}
The free algebra $F_{\mathcal{V}}(\{x, y, z\})$ in the proof of @thm:mlc-malcev. The upper path goes through $\bar{y}$, first in $\theta = \operatorname{Cg}(\bar{x}, \bar{y})$, then in $\varphi = \operatorname{Cg}(\bar{y}, \bar{z})$. The lower path goes through $\bar{p}$, first in $\varphi$, then in $\theta$. The two labels below the lower path give the identity that each of its steps yields: $x \approx p(x, y, y)$ and $p(x, x, y) \approx y$.
:::

This is **Mal'cev's theorem**, from his paper of 1954, "On the general theory of algebraic systems" [@malcev1954]. This book cites it through Burris and Sankappanavar [@burrissankappanavar1981, Chapter II, Theorem 12.2, pp. 78-79] and Freese and McKenzie [@freesemckenzie1987, Theorem 2.1, p. 15]. Burris and Sankappanavar state the equivalence of (a) and (b) as their Theorem 12.7 [@burrissankappanavar1981, Chapter II, p. 81]. Day states the theorem in the same form [@day1969, p. 167].

::: example ex:mlc-groups-rings (Groups, rings and modules)
By @exr:alc-malcev-term (2), $xy^{-1}z$ is a Mal'cev term for groups and $x - y + z$ is one for rings. The term $x - y + z$ is one for the modules over a ring as well, by the same computation in the group $(M, +)$. So these three varieties are congruence permutable.

In the ring $\mathbb{Z}$, let $\theta_4 = \theta_{4\mathbb{Z}}$ and $\theta_6 = \theta_{6\mathbb{Z}}$, as in @prop:alc-rings-ideals. Then $0 \mathrel{\theta_4} 4 \mathrel{\theta_6} 10$. The term gives $d = 0 - 4 + 10 = 6$, and indeed $0 \mathrel{\theta_6} 6 \mathrel{\theta_4} 10$. Since $4\mathbb{Z} + 6\mathbb{Z} = 2\mathbb{Z}$, @exr:mlc-ideals gives $\theta_4 \circ \theta_6 = \theta_2 = \theta_6 \circ \theta_4$.
:::

By @ex:mlc-chain-three and @thm:mlc-malcev, the variety of lattices has no Mal'cev term. @exr:alc-malcev-term (3) gives a stronger fact on $\mathbf{2}$.

::: example ex:mlc-boolean (Boolean algebras)
Let $p = (x \wedge y') \vee (x \wedge z) \vee (y' \wedge z)$. In each Boolean algebra, the distributive law, the laws $a \wedge 1 = a$ and $a \vee 0 = a$, and the laws $a \wedge a' = 0$ and $a \vee a' = 1$ of @def:bool-algebra give
$$ p(x, y, y) = (x \wedge (y' \vee y)) \vee (y' \wedge y) = x , \qquad p(x, x, z) = (x \wedge x') \vee ((x \vee x') \wedge z) = z . $$
So $p$ is a Mal'cev term for the Boolean algebras, and they form a congruence permutable variety. On $\{0, 1\}$ the values are:

| $x y z$ | $000$ | $001$ | $010$ | $011$ | $100$ | $101$ | $110$ | $111$ |
|---|---|---|---|---|---|---|---|---|
| $p$ | $0$ | $1$ | $0$ | $0$ | $1$ | $1$ | $0$ | $1$ |

In the six columns with $y = z$ or $x = y$, $p$ gives $x$ or $z$, as it must. At $010$ and $101$ the identities leave $p$ free, and $p$ gives $x$ there. So $p(x, y, x) \approx x$ holds too, since the Boolean algebras form $\mathsf{V}(\mathbf{2})$ (@exr:hsp-boolean). Chapter 9 uses this third identity.
:::

A quasigroup of Chapter 6 has a multiplication and two divisions. Here $x \backslash y$ is the unique $w$ with $xw = y$, and $x / y$ is the unique $w$ with $wy = x$. In this section $x / y$ is this right division, not a quotient algebra.

::: proposition prop:mlc-quasigroup (Quasigroups) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
The term $p(x, y, z) = (x / (y \backslash y)) \cdot (y \backslash z)$ is a Mal'cev term for the variety of quasigroups. So this variety is congruence permutable.
:::

::: proof
We use the four laws of the quasigroups of Chapter 6: $x \backslash (xy) = y$, $x(x \backslash y) = y$, $(xy)/y = x$ and $(x/y)y = x$. The law $x (x \backslash x) = x$ gives $x / (x \backslash x) = (x(x \backslash x)) / (x \backslash x) = x$. So
$$ p(x, x, z) = (x / (x \backslash x)) \cdot (x \backslash z) = x (x \backslash z) = z , \qquad p(x, z, z) = (x / (z \backslash z)) \cdot (z \backslash z) = x . $$
The quasigroups form a variety, since identities define them. Apply @thm:mlc-malcev.
:::

Burris and Sankappanavar give this term [@burrissankappanavar1981, Chapter II, Section 12, p. 79].

::: example ex:mlc-latin (A quasigroup of order 3)
Let $x \cdot y = 2x + 2y$ on $\mathbb{Z}/3$. Each row and each column of its table is a permutation, so the table is a Latin square:

| $\cdot$ | $0$ | $1$ | $2$ |
|---|---|---|---|
| $0$ | $0$ | $2$ | $1$ |
| $1$ | $2$ | $1$ | $0$ |
| $2$ | $1$ | $0$ | $2$ |

The equation $x \cdot w = y$ means $w = -x - y$, so $x \backslash y = -x - y$. In the same way $x / y = -x - y$. Then $y \backslash y = y$, and
$$ p(x, y, z) = (-x - y) \cdot (-y - z) = -(-x - y) - (-y - z) = x + 2y + z = x - y + z . $$
The operation $\cdot$ is not associative, since $(0 \cdot 0) \cdot 1 = 2$ and $0 \cdot (0 \cdot 1) = 1$. So $p$ is not the term $xy^{-1}z$ of a group with the multiplication $\cdot$. @fig:mlc-quasigroup shows the table and the values of $p$.
:::

::: figure fig:mlc-quasigroup {fig=a14-mlc-quasigroup width=0.8}
Left: the Latin square of $x \cdot y = 2x + 2y$ on $\mathbb{Z}/3$. Right: the table $p$ of the values $p(0, y, z)$, with rows $y$ and columns $z$. They agree with $x - y + z$ modulo $3$.
:::

::: check chk:mlc-malcev

1. For which varieties is the term $x$ a Mal'cev term?
2. In $\mathbb{Z}$, let $a = 1$, $b = 5$ and $c = 11$, so $a \equiv b \pmod 4$ and $b \equiv c \pmod 6$. Find $d$ with $a \equiv d \pmod 6$ and $d \equiv c \pmod 4$.
:::
