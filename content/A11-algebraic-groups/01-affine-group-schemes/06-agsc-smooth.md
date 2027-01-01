---
title: Smooth group schemes
---

In characteristic $p$, $\dim \operatorname{Lie}(\mu_p) = 1$ while $\mathcal{O}(\mu_p)$ has Krull dimension $0$. This excess measures the failure of $\mathcal{O}(G)$ to be reduced, and in characteristic $0$ there is none.

## Smoothness

::: definition def:agsc-smooth (Smooth group scheme) {lean="none: Mathlib has no smooth group schemes"}
An algebraic group scheme $G$ over $k$ is a **smooth group scheme**, or smooth, if the algebra $\mathcal{O}(G) \otimes \overline{k}$ is reduced.
:::

The groups $\mathbb{G}_a$, $\mathbb{G}_m$ and $\mathrm{GL}_n$ are smooth, since their algebras over $\overline{k}$ are domains. Below $\dim A$ is the Krull dimension, and $\dim \operatorname{Lie}(G) = \dim I/I^2$ by part 1 of @thm:agsc-lie-algebra. For $g \in G(k)$ let $\mathfrak{m}_g = \ker g$, a maximal ideal of $A$. So $\mathfrak{m}_e = I$.

::: proposition prop:agsc-smooth (Smoothness and the Lie algebra) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Let $G$ be an algebraic group scheme with $A = \mathcal{O}(G)$. Then $\dim \operatorname{Lie}(G) \geq \dim A$, with equality exactly when $G$ is smooth. If $k$ is algebraically closed, then all local rings $A_{\mathfrak{m}}$ at maximal ideals are isomorphic to $A_{\mathfrak{m}_e}$, and $\dim A = \dim A_{\mathfrak{m}_e}$.
:::

*Plan of the proof.* We pass to $\overline{k}$, where right translations make all local rings alike. The inequality is $\dim \leq \operatorname{edim}$ at $e$. If $A$ is reduced, some local ring is regular by G7, so all are; if equality holds, all are regular domains, so $A$ is reduced.

::: proof
*Step 1: the field.* Let $\overline{A} = A \otimes \overline{k}$ with the ideal $\overline{I} = I \otimes \overline{k}$ of the functions that vanish at $e$. Then $\overline{I}^2 = I^2 \otimes \overline{k}$, so $\overline{I}/\overline{I}^2 = (I/I^2) \otimes \overline{k}$ has the same dimension. By @prop:nlst-finite-field-normalization there are algebraically independent $y_1, \dots, y_d \in A$ such that $A$ is finite over $P = k[y_1, \dots, y_d]$. Then $\overline{A}$ is finite over $P \otimes \overline{k} = \overline{k}[y_1, \dots, y_d]$, and this map is injective. By @cor:intx-dimension and @cor:nlst-polynomial-dimension both $A$ and $\overline{A}$ have dimension $d$. Smoothness is defined by $\overline{A}$. So we may assume that $k$ is algebraically closed.

*Step 2: translations.* Let $k$ be algebraically closed. By part 1 of @prop:nlst-residue-fields each maximal ideal $\mathfrak{n}$ has $A/\mathfrak{n} = k$. So $\mathfrak{n}$ is the kernel of a homomorphism $A \to k$, that is $\mathfrak{n} = \mathfrak{m}_g$ for some $g \in G(k)$. The right translation $\rho_g = (\mathrm{id} \otimes g) \circ \Delta$ is a homomorphism of algebras, and $\rho_g\rho_h = \rho_{gh}$, $\rho_e = \mathrm{id}$. So $\rho_g$ is an automorphism of $A$. The counit law gives $e \circ \rho_g = (e \otimes g) \circ \Delta = g$, so $\rho_g^{-1}(\mathfrak{m}_e) = \mathfrak{m}_g$. So $\rho_g$ induces an isomorphism $A_{\mathfrak{m}_g} \cong A_{\mathfrak{m}_e}$. Every prime lies in a maximal ideal, so $\dim A$ is the largest of the numbers $\dim A_{\mathfrak{m}}$. They are all equal, so $\dim A = \dim A_{\mathfrak{m}_e}$.

*Step 3: the inequality.* The ring $A/I^2$ has the one maximal ideal $I/I^2$, so it equals its localization at $I$. So $I/I^2 \cong IA_I/(IA_I)^2$, and $\dim I/I^2 = \operatorname{edim} A_{\mathfrak{m}_e}$. By part 2 of @prop:rlr-dim-edim this is at least $\dim A_{\mathfrak{m}_e} = \dim A$.

*Step 4: smooth implies equality.* Let $A$ be reduced, and write $A = k[x_1, \dots, x_N]/J$. Then $J$ is a radical ideal, so by @prop:nlst-varieties it is the ideal of the affine variety $X = V(J)$, and $A = k[X]$. By @thm:tspc-smooth-dense the variety $X$ has a smooth point $x$. G7 shows after @def:tspc-smooth that then $\mathcal{O}_{X,x}$ is a regular local ring. By @prop:mrat-local-ring we have $\mathcal{O}_{X,x} = A_{\mathfrak{m}_x}$, where $\mathfrak{m}_x$ is a maximal ideal. By Step 2 the ring $A_{\mathfrak{m}_e}$ is regular, so $\operatorname{edim} A_{\mathfrak{m}_e} = \dim A_{\mathfrak{m}_e}$, which is the equality.

*Step 5: equality implies smooth.* If $\dim I/I^2 = \dim A$, then $A_{\mathfrak{m}_e}$ is regular by Steps 2 and 3. By @thm:rlr-domain it is a domain, and by Step 2 so is every $A_{\mathfrak{m}}$. Let $f \in A$ be nilpotent. Its image in each $A_{\mathfrak{m}}$ is nilpotent, so it is $0$. Then the annihilator of $f$ lies in no maximal ideal, so it is $A$, and $f = 0$. So $A$ is reduced.
:::

::: example ex:agsc-not-smooth (Groups that are not smooth)
In characteristic $p$ the groups $\mu_p$ and $\alpha_p$ have $\dim \operatorname{Lie} = 1$ by @ex:agsc-lie-examples and Krull dimension $0$, so they are not smooth: the element $x - 1$ of $\mathcal{O}(\mu_p)$ and the element $x$ of $\mathcal{O}(\alpha_p)$ are nonzero nilpotents. If $n \neq 0$ in $k$, then $\operatorname{Lie}(\mu_n) = 0 = \dim \mathcal{O}(\mu_n)$, and $\mu_n$ is smooth.
:::

@fig:agsc-smooth shows the two cases.

::: figure fig:agsc-smooth {fig=a11-agsc-smooth width=0.85}
Left: the reduced group $\mathbb{G}_m$ near $e = 1$, a curve with the tangent line $\operatorname{Lie}(\mathbb{G}_m)$; here $\dim \operatorname{Lie} = \dim = 1$. Right: the fat point $\mu_p$, with one point and a tangent line; here $\dim \operatorname{Lie} = 1 > 0 = \dim$.
:::

## The theorem of Cartier

::: theorem thm:agsc-cartier (Cartier's theorem) {lean="none: Mathlib has no theorem of Cartier"}
If $\operatorname{char} k = 0$, then every algebraic group scheme over $k$ is smooth.
:::

This is **Cartier's theorem**. Our proof works with the graded ring at $e$ and the invariant derivations of Section 1.5. Milne sketches a proof with the same graded ring [@milne2015a, Aside 3.44] and gives another proof [@milne2015a, Theorem 3.38].

*Plan of the proof.* For a basis $x_1, \dots, x_n$ of $I/I^2$, the invariant derivations and Euler's formula show that no homogeneous polynomial of degree $d$ in the $x_i$ lies in $I^{d+1}$. So the local ring at $e$ has dimension $n$.

::: proof
By Step 1 of the proof of @prop:agsc-smooth we may replace $k$ by $\overline{k}$, which also has characteristic $0$. Let $n = \dim I/I^2$, which is finite since $A$ is Noetherian. Choose $x_1, \dots, x_n \in I$ whose classes form a basis of $I/I^2$. By part 1 of @thm:agsc-lie-algebra there are derivations $D_i$ into $k_e$ with $D_i(x_j) = \delta_{ij}$, and left invariant derivations $X_i = X_{D_i}$ with $e \circ X_i = D_i$. So
$$ X_i(x_j) = \delta_{ij} + r_{ij} \quad \text{with } r_{ij} \in I . $$
By the Leibniz rule $X_i(I^m) \subseteq I^{m-1}$.

*Claim.* Let $P \in k[T_1, \dots, T_n]$ be homogeneous of degree $d$ with $P(x_1, \dots, x_n) \in I^{d+1}$. Then $P = 0$.

We use induction on $d$. For $d = 0$, $P$ is a constant $c$, and $c \in I$ gives $c = c(e) = 0$. Let $d \geq 1$, and write $P(x)$ for $P(x_1, \dots, x_n)$. The chain rule for the derivation $X_i$ gives
$$ X_i(P(x)) = \sum_j \frac{\partial P}{\partial T_j}(x)\,(\delta_{ij} + r_{ij}) = \frac{\partial P}{\partial T_i}(x) + \sum_j \frac{\partial P}{\partial T_j}(x)\,r_{ij} . $$
The left side lies in $X_i(I^{d+1}) \subseteq I^d$, and each $\frac{\partial P}{\partial T_j}(x)$ lies in $I^{d-1}$. So $\frac{\partial P}{\partial T_i}(x) \in I^d$, and since $\frac{\partial P}{\partial T_i}$ is homogeneous of degree $d - 1$, induction gives $\frac{\partial P}{\partial T_i} = 0$ for all $i$. Euler's formula now gives
$$ d \cdot P = \sum_i T_i \frac{\partial P}{\partial T_i} = 0 . $$
*Here we use $\operatorname{char} k = 0$:* the integer $d \geq 1$ is invertible in $k$, so $P = 0$.

*The dimension.* Since $I = \sum_i kx_i + I^2$, induction on $d$ gives $I^d = V_d + I^{d+1}$, where $V_d$ is the span of the monomials of degree $d$ in the $x_i$. By the claim these monomials are linearly independent modulo $I^{d+1}$. So $\dim_k I^d/I^{d+1} = \binom{d + n - 1}{n - 1}$, and
$$ \dim_k A/I^m = \sum_{d < m} \binom{d + n - 1}{n - 1} = \binom{m + n - 1}{n} . $$
As in Step 3 of @prop:agsc-smooth, $A/I^m$ is local and equals $A_{\mathfrak{m}_e}/\mathfrak{m}^m$ with $\mathfrak{m} = IA_I$. Its residue field is $k$, so its length is $\dim_k A/I^m$. So the Hilbert-Samuel polynomial of $A_{\mathfrak{m}_e}$ is $\binom{m + n - 1}{n}$, of degree $n$. By @thm:hsam-dimension we get $\dim A_{\mathfrak{m}_e} = n$. By Step 2 of @prop:agsc-smooth, $\dim A = n = \dim \operatorname{Lie}(G)$, and $G$ is smooth by @prop:agsc-smooth.
:::

The proof fails for $\mu_p$ at the marked place. Let $A = k[x]/(x^p - 1)$ with $\operatorname{char} k = p$, and $y = x - 1$. Then $A = k[y]/(y^p)$, $I = (y)$ and $n = 1$. The polynomial $P = T^p$ has $P(y) = 0 \in I^{p+1}$, and its derivative $pT^{p-1}$ is $0$. Euler's formula gives $p \cdot P = 0$, but $p = 0$ in $k$, so we cannot conclude $P = 0$. The graded ring of $A$ at $I$ is $k[T]/(T^p)$, not $k[T]$.

::: check chk:agsc-smooth
1. Use @prop:agsc-smooth to show that $\mathrm{SL}_2$ is smooth, given that its algebra has Krull dimension $3$.
2. Is $\mu_6$ smooth over $\mathbb{F}_5$? Over $\mathbb{F}_3$?
3. Where does the proof of @thm:agsc-cartier fail for $\alpha_p$?
:::
