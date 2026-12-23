---
title: One of the two always happens
---

We can climb from an SZ σ-algebra by a weakly mixing extension or by a compact one. It remains to show that one of the two ways is always open.

::: theorem thm:fmr-dichotomy (Weakly mixing, or a compact extension between)
Let $(X, \mathcal{B}, \mu, T)$ be standard, invertible and ergodic, and let $\mathcal{Y}$ be an invariant σ-algebra. If $X$ is not a weakly mixing extension of $\mathcal{Y}$, then there is an invariant σ-algebra $\mathcal{Z} \subseteq \mathcal{B}$ with $\mathcal{Y} \subseteq \mathcal{Z}$ and $\mathcal{Y} \ne \mathcal{Z}$ that is a compact extension of $\mathcal{Y}$.
:::

::: proof
*A new function.* Let $\lambda = \mu \times_{\mathcal{Y}} \mu$. Since $T \times T$ is not ergodic for $\lambda$, there is a set $W$ with $0 < \lambda(W) < 1$ that is invariant under $T \times T$. The function $H = 1_W$ is invariant and not constant. By @lem:edc-kernel-detects there are a bounded $g$ and a bounded $H'$ that is invariant under $T \times T$, such that
$$ F = H' * g = H * g - \mathbb{E}[H * g \mid \mathcal{Y}] \ne 0 . $$
So $F$ is bounded and $\mathbb{E}[F \mid \mathcal{Y}] = 0$. Hence $F$ is not $\mathcal{Y}$-measurable: otherwise $F = \mathbb{E}[F \mid \mathcal{Y}] = 0$. By part 2 of @lem:edc-kernel-compact, for $H'$ and $g$, the function $F$ is conditionally almost periodic over $\mathcal{Y}$. This part uses that $T$ is ergodic.

*A σ-algebra.* Let $\mathcal{A}$ be the set of all conditionally almost periodic functions over $\mathcal{Y}$, and let $V$ be its closure in $L^2(\mu)$. Let
$$ \mathcal{Z} = \{ A \in \mathcal{B} : 1_A \in V \} . $$ {#eq:fmr-new-algebra}
Let $u, v \in V$ be bounded. Choose $u_i \to u$ and $v_j \to v$ in $L^2(\mu)$ with $u_i, v_j \in \mathcal{A}$. By @lem:fmr-ap-algebra $u_i v_j \in \mathcal{A}$. For fixed $j$ the function $v_j$ is bounded, so $u_i v_j \to u v_j$ and $u v_j \in V$. The function $u$ is bounded, so $u v_j \to uv$ and $uv \in V$. So $\mathcal{Z}$ contains the intersection of two of its sets. It contains $X$, and complements, since $1 \in \mathcal{A}$. An increasing union of sets of $\mathcal{Z}$ is a limit in $L^2(\mu)$, so it is in $\mathcal{Z}$. Hence $\mathcal{Z}$ is a σ-algebra. It contains $\mathcal{Y}$, because bounded $\mathcal{Y}$-measurable functions are in $\mathcal{A}$.

*Its functions.* We show that each $f \in \mathcal{A}$ is $\mathcal{Z}$-measurable up to a null set. Since $\overline{f} \in \mathcal{A}$, we may suppose that $f$ is real, with $\lvert f \rvert \le c$. Polynomials in $f$ are in $\mathcal{A}$. By the theorem of Weierstrass (@thm:sw-weierstrass) $\varphi(f) \in V$ for each continuous $\varphi$ on $[-c, c]$. For each real $s$ the function $1_{\{f > s\}}$ is a limit of such functions $\varphi_i(f)$ with $0 \le \varphi_i \le 1$. So it is in $V$, and $\{ f > s \} \in \mathcal{Z}$.

*Conclusion.* The operator $U$ and its inverse are isometries that map $\mathcal{A}$ to $\mathcal{A}$, so they map $V$ to $V$. Hence $T^{-1}A$ and $TA$ are in $\mathcal{Z}$ for $A \in \mathcal{Z}$, and $\mathcal{Z}$ is invariant. Simple functions of $\mathcal{Z}$ are in $V$, so $L^2(X, \mathcal{Z}, \mu) \subseteq V$. The set $\mathcal{A}$ lies in $L^2(X, \mathcal{Z}, \mu)$ and is dense in $V$. So $\mathcal{Z}$ is a compact extension of $\mathcal{Y}$. The function $F$ is measurable for $\mathcal{Z}$ and not for $\mathcal{Y}$, so $\mathcal{Z} \ne \mathcal{Y}$.
:::

For the trivial $\mathcal{Y}$ this says that a system without weak mixing has a Kronecker factor that is not trivial (@thm:kpm-kronecker).

## Furstenberg's theorem

::: theorem thm:fmr-multiple-recurrence (Furstenberg's multiple recurrence theorem)
Let $(X, \mathcal{B}, \mu, T)$ be a system, that is, a probability space with a measurable map that keeps the measure. Let $A \in \mathcal{B}$ with $\mu(A) > 0$ and $k \ge 1$. Then
$$ \liminf_{N \to \infty} \frac1N \sum_{n=0}^{N-1} \mu\big( A \cap T^{-n}A \cap T^{-2n}A \cap \dots \cap T^{-(k-1)n}A \big) > 0 . $$ {#eq:fmr-furstenberg}
In particular there is an $n \ge 1$ for which this measure is positive.
:::

::: proof
By @prop:fmr-ergodic-reduction we may suppose that the system is standard, invertible and ergodic. Let $\mathfrak{S}$ be the set of all SZ σ-algebras (@def:fmr-sz), ordered by inclusion. The σ-algebra of the sets of measure $0$ or $1$ is in $\mathfrak{S}$. By @lem:fmr-chain each nonempty chain in $\mathfrak{S}$ has an upper bound in $\mathfrak{S}$. By Zorn's lemma (@thm:fld-zorn) $\mathfrak{S}$ has a maximal element $\mathcal{Y}$.

Suppose that $X$ is not a weakly mixing extension of $\mathcal{Y}$. By @thm:fmr-dichotomy there is a compact extension $\mathcal{Z}$ of $\mathcal{Y}$ that is larger than $\mathcal{Y}$. By @thm:fmr-compact-extension it is SZ. But $\mathcal{Y}$ is maximal, and this is a contradiction. So $X$ is a weakly mixing extension of $\mathcal{Y}$. By @thm:fmr-weak-mixing-extension $\mathcal{B}$ is SZ, and this is the claim.
:::

Every step in @fig:fmr-proof has a proof in this volume or in a volume before it.

::: figure fig:fmr-proof {fig=n16-fmr-proof width=0.95}
The proof of @thm:fmr-multiple-recurrence and @thm:fmr-szemeredi. The numbered boxes are the steps of the plan in @sec:fmr-extremes. The gray lines name the chapters of this volume that are used.
:::

## Szemerédi's theorem

::: theorem thm:fmr-szemeredi (Szemerédi's theorem)
Let $E \subseteq \mathbb{Z}$ with $d^*(E) > 0$, and let $k \ge 1$. There is an $n \ge 1$ such that the set of all $a$ with $a, a + n, \dots, a + (k-1)n \in E$ has a positive upper Banach density. In particular $E$ contains progressions of each length.
:::

::: proof
Take the system and the set $A$ of @thm:fmr-correspondence. Then $\mu(A) = d^*(E) > 0$. By @thm:fmr-multiple-recurrence there is an $n \ge 1$ with $\mu(A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A) > 0$. The set of the claim is $E \cap (E - n) \cap \dots \cap (E - (k-1)n)$. By @eq:fmr-correspondence its upper Banach density is at least this measure.
:::

This is **Szemerédi's theorem**. The hypothesis holds in particular if $\overline{d}(E) > 0$. So the conjecture of Erdős and Turán is true.

::: corollary cor:fmr-finite (The finite form)
Let $k \ge 1$ and $\delta > 0$. There is an $N_0$ such that for all $N \ge N_0$ each subset of $\{1, \dots, N\}$ with at least $\delta N$ elements contains a progression of $k$ terms. In other words,
$$ \frac{r_k(N)}{N} \to 0 \qquad (N \to \infty) . $$ {#eq:fmr-finite}
:::

::: proof
For $k \le 2$ it is enough that $\delta N \ge 2$. Let $k \ge 3$, and suppose that the claim is false for some $\delta$. Then there are numbers $N_1 < N_2 < \cdots$ and sets $A_i \subseteq \{1, \dots, N_i\}$ without a progression of $k$ terms and with $\lvert A_i \rvert \ge \delta N_i$. We put these sets one after the other with long gaps. Let $M_1 = 0$ and $M_{i+1} = 2(M_i + N_i) + N_{i+1}$. Let $E$ be the union of the blocks $E_i = M_i + A_i \subseteq (M_i, M_i + N_i]$. Then $d^*(E) \ge \delta$. By @thm:fmr-szemeredi $E$ contains a progression of $k$ terms.

Let $a < b < c$ be three neighboring terms of it, and let $c$ be in the block $E_{i+1}$. Suppose that $b$ is in an earlier block. Then $c = 2b - a < 2b \le 2(M_i + N_i) < M_{i+1}$, a contradiction. So $b \in E_{i+1}$ and $c - b < N_{i+1}$. Suppose that $a$ is in an earlier block. Then $b - a > M_{i+1} - (M_i + N_i) \ge N_{i+1}$. This contradicts $b - a = c - b$. So $a$, $b$ and $c$ are in one block. If $c \in E_1$, then $a$ and $b$ are in $E_1$ too, since the first block is the lowest.

Hence all terms are in one block $E_i$, and $A_i$ contains a progression of $k$ terms. This is a contradiction.
:::

So the shares $r_3(N)/N$ of @fig:fmr-opening tend to $0$, and the same holds for each $k$. How fast? The proof gives no answer. It takes a limit in @thm:fmr-correspondence, and it uses Zorn's lemma.

::: check chk:fmr-dichotomy
1. Where does the proof of @thm:fmr-dichotomy use that $T$ is ergodic?
2. Which steps of the proof of @thm:fmr-multiple-recurrence use that the space is standard?
3. In the proof of @cor:fmr-finite take $k = 3$ and gaps of length $1$ between the blocks. Show by an example with blocks of one element that $E$ can contain a progression though no block does.
:::
