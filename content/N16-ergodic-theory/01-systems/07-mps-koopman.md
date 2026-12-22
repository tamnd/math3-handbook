---
title: The operator of a system
---

A map $T$ can be complicated, but $f \mapsto f \circ T$ is linear. So the tools of N7 apply to it. In this section $L^2 = L^2(X, \mu)$ has complex functions and the inner product $\langle f, g \rangle = \int f \overline{g} \, d\mu$.

::: definition def:mps-koopman (Koopman operator)
The **Koopman operator** of the system $(X, \mathcal{B}, \mu, T)$ is $U_T : L^2 \to L^2$, $U_T f = f \circ T$.
:::

By @prop:mps-integral it is well defined on classes of functions and $\langle U_T f, U_T g \rangle = \langle f, g \rangle$. So $U_T$ is an isometry. For rotations and toral maps we know it completely, since it sends waves to waves:

- for the rotation by $\alpha$, $U_T e_n = e^{2 \pi i n \alpha} e_n$, so each wave is an eigenfunction;
- for the doubling map, $U_T e_n = e_{2n}$;
- for the cat map with the matrix $A$, $U_T e_k = e_{A^{\mathsf T} k}$.

The first and the third operator permute the basis of the waves up to factors of modulus $1$, so they are unitary. The second is not onto, because $e_1$ is orthogonal to its range. If an interval map keeps $m$, then @prop:mps-transfer says $\langle U_T f, g \rangle = \langle f, \mathcal{L} g \rangle$, so $\mathcal{L}$ is the adjoint of $U_T$. For the doubling map $\mathcal{L} g(y) = \frac12 \left( g(\frac y2) + g(\frac{y+1}{2}) \right)$.

::: proposition prop:mps-koopman (Unitary and invertible)
1. If $T$ is invertible modulo null sets, then $U_T$ is unitary.
2. If $(X, \mathcal{B}, \mu)$ is standard and $U_T$ is unitary, then $T$ is invertible modulo null sets.
:::

Part 2 has to build the inverse map from an operator. It needs a lemma on inverses.

::: lemma lem:mps-inverse (Measurable inverse)
Let $X_0$ be a Borel subset of a compact metric space $K$, let $\mu$ be a finite measure on its Borel sets, and let $\theta : X_0 \to L$ be a Borel measurable one-to-one map to a compact metric space $L$. Then there is a Borel set $X_1 \subseteq X_0$ with $\mu(X_0 \setminus X_1) = 0$ such that $\theta(X_1)$ is a Borel set and $\theta^{-1} : \theta(X_1) \to X_1$ is Borel measurable.
:::

::: proof
Let $y_1, y_2, \dots$ be dense in $L$, and let $d$ be the metric of $L$. The map $\theta$ is continuous on a set $C$ if all functions $h_j(x) = d(\theta(x), y_j)$ are continuous on $C$. Indeed, let $x_n \to x$ in $C$ and choose $j$ with $h_j(x) < \varepsilon$. Then $h_j(x_n) < \varepsilon$ for large $n$, and $d(\theta(x_n), \theta(x)) < 2 \varepsilon$.

Fix $n$. By @prop:rmk-lusin each $h_j$ equals a continuous function on $K$ outside a set of measure less than $2^{-n-j}$. So all $h_j$ are continuous on a Borel set whose complement in $X_0$ has a measure less than $2^{-n}$. By @thm:rmk-regular it contains a compact set $C_n$ with $\mu(X_0 \setminus C_n) < 2^{-n}$. Put $K_n = C_1 \cup \dots \cup C_n$. The map $\theta$ is continuous on $K_n$, since it is continuous on finitely many closed sets with this union. The set $X_1 = \bigcup_n K_n$ has full measure in $X_0$.

Let $F \subseteq K$ be closed. Then $\theta(F \cap X_1) = \bigcup_n \theta(F \cap K_n)$ is a countable union of compact sets, so it is a Borel set. For $F = K$ this is the first claim. The set $\theta(F \cap X_1)$ is the preimage of $F \cap X_1$ under $\theta^{-1}$, and the sets $F \cap X_1$ generate the Borel sets of $X_1$. So $\theta^{-1}$ is measurable.
:::

By a theorem of Lusin and Souslin, the image of each Borel set under a one-to-one Borel map is a Borel set [@kechris1995]. We do not need this stronger result.

::: proof of prop:mps-koopman
1. The inverse $S$ of $T$ on $X'$ keeps $\mu$, so $U_S$ is defined, and $U_T U_S = U_S U_T = 1$. An isometry with an inverse is unitary.
2. Let $B_1, B_2, \dots$ be a sequence of sets in $\mathcal{B}$ that separates the points of $X$. The operator $U_T$ is onto, so for each $n$ there is a function $f_n$ with $f_n \circ T = 1_{B_n}$ almost everywhere. Let $X_0$ be the set of measure $1$ where all these equations hold. If $x, x' \in X_0$ and $Tx = Tx'$, then $x$ and $x'$ lie in the same sets $B_n$, so $x = x'$. Thus $T$ is one-to-one on $X_0$. By @lem:mps-inverse there is a set $X_1 \subseteq X_0$ of measure $1$ such that $TX_1$ is measurable and $T : X_1 \to TX_1$ has a measurable inverse $S$.

   For measurable $E \subseteq X_1$ the set $TE = S^{-1}E$ is measurable, and $\mu(TE) = \mu(T^{-1}(TE)) = \mu(E)$, since $T^{-1}(TE) \cap X_1 = E$. So $TX_1$ has the measure $1$, and $S$ keeps $\mu$. Put $Z_0 = X_1 \cap TX_1$ and $Z_{k+1} = Z_k \cap T^{-1}Z_k \cap S^{-1}Z_k$. All these sets have the measure $1$, and so has $X' = \bigcap_k Z_k$. If $x \in X'$, then $Tx$ and $Sx$ lie in each $Z_k$, so in $X'$. On $X'$ we have $S(Tx) = x$ and $T(Sx) = x$. So $T$ is a bijection of $X'$ with the measurable inverse $S$.
:::

Part 2 is false without the word standard. Let $X = \{0, 1\}$ with $\mathcal{B} = \{ \emptyset, X \}$ and $\mu(X) = 1$, and let $T$ be the constant map to $0$. It is measurable and keeps $\mu$. The space $L^2$ has the constants only, so $U_T = 1$ is unitary. But the only set of measure $1$ is $X$, and $T$ is not one-to-one on it.

::: check chk:mps-koopman
1. Let $T$ be the doubling map. Compute $\mathcal{L} e_n$ for even and for odd $n$.
2. Show that $U_T(fg) = U_T f \cdot U_T g$ for bounded $f$ and $g$. Is the operator $-U_T$ a Koopman operator?
3. Is $U_T$ unitary for the one-sided and for the two-sided Bernoulli shift?
:::
