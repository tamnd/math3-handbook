---
title: One complex for all fibres
---

## The Čech complex of a family

Let $f : X \to Y$ be a proper morphism to a locally Noetherian scheme, and let $\mathcal{F}$ be a coherent sheaf on $X$ that is flat over $Y$ (@def:flm-flat). For a point $y \in Y$ let $\kappa(y)$ be its residue field. The fibre is $X_y = X \times_Y \operatorname{Spec}\kappa(y)$, and $\mathcal{F}_y$ is the pullback of $\mathcal{F}$ to $X_y$. We write
$$ h^i(y) = h^i(y, \mathcal{F}) = \dim_{\kappa(y)} H^i(X_y, \mathcal{F}_y) . $$ {#eq:cohb-numbers}
These numbers are finite, because $X_y$ is proper over $\kappa(y)$ (@thm:sfin-proper). All questions of this chapter about them are local on $Y$. So let $Y = \operatorname{Spec} A$ with a Noetherian ring $A$. For a homomorphism $A \to B$ let $X_B = X \times_Y \operatorname{Spec} B$, and let $\mathcal{F}_B$ be the pullback of $\mathcal{F}$ to $X_B$.

Choose a cover $\mathfrak{U}$ of $X$ by $n + 1$ affine open sets $U_0, \dots, U_n$. Since $X$ is separated over $\operatorname{Spec} A$, all intersections $U_{i_0 \dots i_p}$ are affine (@prop:vlc-affine-intersection). Let $C^\bullet = \check{C}^\bullet(\mathfrak{U}, \mathcal{F})$ be the ordered Čech complex. It has the terms $C^p = \prod\mathcal{F}(U_{i_0 \dots i_p})$ with $i_0 < \dots < i_p$. So $C^p = 0$ unless $0 \leq p \leq n$. Each $C^p$ is a flat $A$-module by @prop:flm-affine.

The inverse images of the sets $U_i$ in $X_B$ form an affine cover $\mathfrak{U}_B$ of $X_B$. On an affine set $U = U_{i_0 \dots i_p}$ the sections of $\mathcal{F}_B$ are $\mathcal{F}(U) \otimes_A B$ (@prop:qcoh-tilde-rules). So the Čech complex of $\mathcal{F}_B$ is $C^\bullet \otimes_A B$. The scheme $X_B$ is separated over $\operatorname{Spec} B$, and @thm:cech-compare gives
$$ H^i(X_B, \mathcal{F}_B) \cong H^i(C^\bullet \otimes_A B) \quad\text{for all } i \text{ and all } A \to B . $$ {#eq:cohb-cech}
The ring $B$ need not be Noetherian here. For $B = \kappa(y)$ this is the cohomology of the fibre. So one complex over $A$ knows the cohomology of all fibres. But its terms are huge: for $X = \mathbb{P}^1_A$ and $\mathcal{F} = \mathcal{O}_X$ already $C^0 = A[t] \oplus A[t^{-1}]$. The cohomology of $C^\bullet$ itself is small, since $H^i(X, \mathcal{F})$ is a finitely generated $A$-module by @thm:sfin-proper. We want a complex with small terms, as in @fig:cohb-complex.

::: figure fig:cohb-complex {fig=g14-cohb-complex width=0.95}
The Čech complex of a family and a small complex with the same cohomology. The map $g$ gives isomorphisms in cohomology, and it does so after each base change $A \to B$.
:::

## Replacing the complex

::: lemma lem:cohb-perfect (A small complex) {lean="none: the statement is about complexes of flat modules with finitely generated cohomology, which this library has not stated yet"}
Let $A$ be a Noetherian ring and $C^\bullet$ a complex of flat $A$-modules with $C^i = 0$ unless $0 \leq i \leq n$. Suppose that all $H^i(C^\bullet)$ are finitely generated. Then there are a complex $K^\bullet$ of finitely generated projective $A$-modules and a morphism of complexes $g : K^\bullet \to C^\bullet$ with the following properties.

1. $K^i = 0$ unless $0 \leq i \leq n$, and $K^i$ is free for $i \geq 1$.
2. For each $A$-module $M$ and all $i$ the map $H^i(K^\bullet \otimes_A M) \to H^i(C^\bullet \otimes_A M)$ is an isomorphism.
:::

The proof builds $K^\bullet$ from the right to the left. In each degree we add generators for the classes that are still missing, and generators whose differentials kill the classes that are too many. Flatness enters only in the last step.

::: proof
*Free modules in the degrees $\geq p$.* For $p = n + 1, n, \dots, 0$ we construct finitely generated free modules $K^i$ with $i \geq p$, differentials $d : K^i \to K^{i+1}$ with $d^2 = 0$, and maps $g : K^i \to C^i$ with $gd = dg$. Let $Z^i(K)$ be the kernel of $d$ on $K^i$. The construction has these two properties.

- $g$ gives isomorphisms $H^i(K^\bullet) \to H^i(C^\bullet)$ for all $i > p$.
- $Z^p(K) \to H^p(C^\bullet)$, $z \mapsto [g(z)]$, is onto.

For $p = n + 1$ we take $K^i = 0$ for all $i \geq n + 1$. Suppose that the modules for $p + 1$ are known, with $0 \leq p \leq n$. Let $B$ be the kernel of the map $Z^{p+1}(K) \to H^{p+1}(C^\bullet)$. It is finitely generated, because $A$ is Noetherian. Choose a finitely generated free module $F$ with a map $d$ onto $B$. For each basis vector $e$ of $F$ the class of $g(de)$ is $0$, so $g(de) = dc$ for some $c \in C^p$. We put $g(e) = c$. Choose also cocycles $c_1, \dots, c_s \in C^p$ whose classes generate $H^p(C^\bullet)$. Let $F'$ be free with the basis $e_1, \dots, e_s$, and put $de_j = 0$ and $g(e_j) = c_j$. Let $K^p = F \oplus F'$. Then $d^2 = 0$ and $gd = dg$. The image of $d$ in $K^{p+1}$ is $B$. So $H^{p+1}(K^\bullet) = Z^{p+1}(K)/B$, and its map to $H^{p+1}(C^\bullet)$ is now injective. It was onto before. The second property holds, because $F' \subseteq Z^p(K)$.

*The degree $0$.* After the step $p = 0$ the map $Z^0(K) \to H^0(C^\bullet) \subseteq C^0$ is onto, but perhaps not injective. Its kernel is $N = \ker d \cap \ker g$ in $K^0$. We replace $K^0$ by $K^0/N$. The maps $d$ and $g$ are still defined, and the image of $d$ in $K^1$ is the same. So now $g$ gives isomorphisms $H^i(K^\bullet) \to H^i(C^\bullet)$ for all $i$. The module $K^0$ is finitely generated.

*Flatness.* Let $L^\bullet$ be the cone of $g$, with $L^i = K^{i+1} \oplus C^i$ (@def:lexh-cone). It is exact by @cor:lexh-cone-qis, and $L^i = 0$ unless $-1 \leq i \leq n$. All $L^i$ with $i \geq 0$ are flat. Let $Z^i$ be the kernel of $d : L^i \to L^{i+1}$. We have the exact sequences
$$ 0 \to Z^i \to L^i \to Z^{i+1} \to 0 . $$ {#eq:cohb-cone-cocycles}
Now $Z^{n+1} = 0$. If $Z^{i+1}$ and $L^i$ are flat, then the long exact sequence of $\operatorname{Tor}$ and @thm:exto-flat show that $Z^i$ is flat. So $Z^n, \dots, Z^0$ are flat. Since $L^{-1} = K^0$ and $Z^{-1} = 0$, we get $K^0 \cong Z^0$. So $K^0$ is flat and finitely generated over a Noetherian ring. It is projective by @prop:flt-projective.

*The tensor product.* Let $M$ be an $A$-module. Since $\operatorname{Tor}_1^A(Z^{i+1}, M) = 0$, the sequences @eq:cohb-cone-cocycles stay exact after the tensor product with $M$. So $L^\bullet \otimes_A M$ is exact. This is the cone of $g \otimes 1 : K^\bullet \otimes_A M \to C^\bullet \otimes_A M$, and the second property follows from @cor:lexh-cone-qis.
:::

::: theorem thm:cohb-complex (One complex for all fibres) {lean="none: the statement uses coherent cohomology of proper morphisms, which this library has not stated yet"}
Let $A$ be a Noetherian ring, $X$ a proper scheme over $A$ and $\mathcal{F}$ a coherent sheaf on $X$ that is flat over $A$. Let $X$ have a cover by $n + 1$ affine open sets. Then there is a complex
$$ K^\bullet : \quad 0 \to K^0 \xrightarrow{\ d^0\ } K^1 \xrightarrow{\ d^1\ } \cdots \to K^n \to 0 $$ {#eq:cohb-complex}
of finitely generated projective $A$-modules with $K^i$ free for $i \geq 1$, and there are isomorphisms
$$ H^i(X_B, \mathcal{F}_B) \cong H^i(K^\bullet \otimes_A B) $$ {#eq:cohb-universal}
for all $i$ and all homomorphisms $A \to B$. They are natural in $B$. In particular $H^i(X, \mathcal{F}) \cong H^i(K^\bullet)$, and $H^i(X_y, \mathcal{F}_y) \cong H^i(K^\bullet \otimes_A \kappa(y))$ for each $y \in \operatorname{Spec} A$.
:::

::: proof
The Čech complex $C^\bullet$ satisfies the hypotheses of @lem:cohb-perfect: its terms are flat, and its cohomology $H^i(X, \mathcal{F})$ is finitely generated by @thm:sfin-proper. We take $K^\bullet$ and $g$ from the lemma. With $M = B$ and @eq:cohb-cech we get @eq:cohb-universal. Let $B \to B'$ be a homomorphism of $A$-algebras. The map $C^\bullet \otimes_A B \to C^\bullet \otimes_A B'$ is the pullback of Čech cochains, and the comparison of Čech classes with cohomology classes commutes with pullbacks. So the isomorphisms are natural in $B$.
:::

The complex $K^\bullet$ is not unique, but the groups in @eq:cohb-universal do not depend on the choice. For a given $y$ there is an $a \in A$ with $a(y) \neq 0$ such that $K^0_a$ is free over $A_a$ (@prop:flt-projective). So after a change to a smaller affine neighbourhood of $y$ all $K^i$ are free, and the maps $d^i$ are matrices with entries in $A$. The complex of the fibre at $y$ has the same matrices, with the values of the entries at $y$. This is the picture to keep in mind: *a family gives finitely many matrices of functions on the base, and the cohomology of a fibre is computed by linear algebra from their values.*

The flatness of $\mathcal{F}$ cannot be omitted. @exr:cohb-complex-flat gives a sheaf for which no such complex exists.

## Two complexes with one entry

The following situation often occurs. Let $0 \to \mathcal{G} \to \mathcal{F} \to \mathcal{H} \to 0$ be an exact sequence of coherent sheaves on $X$ that are flat over $A$. Suppose that for each $A \to B$ the only cohomology of $\mathcal{G}_B$ is $H^1(X_B, \mathcal{G}_B) = Bz$, free with the basis $z$. Suppose that the only cohomology of $\mathcal{H}_B$ is $H^0(X_B, \mathcal{H}_B) = Bs$, free with the basis $s$. The connecting map $H^0(X, \mathcal{H}) \to H^1(X, \mathcal{G})$ sends $s$ to $uz$ with some $u \in A$.

We claim that $K^\bullet$ can be the complex $A \xrightarrow{u} A$ in the degrees $0$ and $1$. Lift $s$ to a Čech cochain $\tilde{s}$ of $\mathcal{F}$ in degree $0$, and let $\tilde{z}$ be a cocycle of $\mathcal{G}$ for $z$. Then $d\tilde{s} = u\tilde{z} + dw$ with a cochain $w$ of $\mathcal{G}$, and we replace $\tilde{s}$ by $\tilde{s} - w$. The map $g$ with $g(1) = \tilde{s}$ in degree $0$ and $g(1) = \tilde{z}$ in degree $1$ is now a map of complexes. After each base change it gives isomorphisms in cohomology. This follows from the five lemma (@thm:chcx-five) for the sequence $0 \to A[-1] \to K^\bullet \to A \to 0$ and the sequence of the Čech complexes of $\mathcal{G}$, $\mathcal{F}$ and $\mathcal{H}$.

::: example ex:cohb-line-complex (A bundle on the line that degenerates)
Let $A = k[t]$ and $X = \mathbb{P}^1_A$. The class $t \cdot [x_0^{-1}x_1^{-1}] \in H^1(X, \mathcal{O}(-2))$ belongs to an extension $0 \to \mathcal{O}(-2) \to \mathcal{E} \to \mathcal{O} \to 0$ by @prop:shfc-ext-one. Here $z = [x_0^{-1}x_1^{-1}]$ and $s = 1$ satisfy the hypotheses by @thm:cpsp-cohomology, and $u = t$. So $K^\bullet$ is
$$ k[t] \xrightarrow{\ t\ } k[t] . $$ {#eq:cohb-line-complex}
Hence $H^0(X, \mathcal{E}) = 0$ and $H^1(X, \mathcal{E}) = k[t]/(t)$. The fibre over a point $c \in k$ has the complex $k \xrightarrow{c} k$. So $h^0(c) = h^1(c) = 0$ for $c \neq 0$ and $h^0(0) = h^1(0) = 1$. The section over the point $t = 0$ does not come from a section over $\mathbb{A}^1$, and not from any neighbourhood of $0$.
:::

::: example ex:cohb-elliptic-complex (Line bundles of degree zero on a cubic)
Let $k$ be algebraically closed, let $E \subset \mathbb{P}^2_k$ be a smooth cubic curve and $O \in E$ a point. We take $X = E \times E$, with the second projection $p$ to $Y = E$. Let $\Delta$ be the diagonal, $D = \{O\} \times E$ and $\mathcal{L} = \mathcal{O}_X(\Delta - D)$. The fibre of $\mathcal{L}$ over $P \in Y$ is $\mathcal{O}_E(P - O)$. The sequence
$$ 0 \to \mathcal{O}_X(-D) \to \mathcal{L} \to \mathcal{L}|_\Delta \to 0 $$ {#eq:cohb-diagonal}
has the form above, over each affine open set of $Y$ on which the following line bundles are trivial. The sheaf $\mathcal{O}_X(-D)$ is the pullback of $\mathcal{O}_E(-O)$ from the first factor. From $0 \to \mathcal{O}_E(-O) \to \mathcal{O}_E \to \kappa(O) \to 0$ and $h^0(\mathcal{O}_E) = h^1(\mathcal{O}_E) = 1$ (@prop:cpsp-hypersurface) we get $h^0(\mathcal{O}_E(-O)) = 0$ and $h^1(\mathcal{O}_E(-O)) = 1$. So $R^1p_\ast\mathcal{O}_X(-D) \cong \mathcal{O}_Y$ by @thm:cech-flat-base-change.

The diagonal is isomorphic to $Y$ by $p$. There $\mathcal{O}_X(\Delta)|_\Delta$ is dual to the conormal sheaf $\Omega_E$, which is trivial by @cor:smo-hypersurface. So $p_\ast(\mathcal{L}|_\Delta) \cong \mathcal{O}_Y(-O)$. The connecting map $\delta : \mathcal{O}_Y(-O) \to \mathcal{O}_Y$ is a section of $\mathcal{O}_Y(O)$.

At the point $P$ the kernel of $\delta \otimes \kappa(P)$ is $H^0(E, \mathcal{O}_E(P - O))$. For $P = O$ it has dimension $1$. For $P \neq O$ it is $0$. In fact a nonzero element is a nonconstant function on $E$ with only one pole, which is simple. By @cor:cdiv-one-pole then $E \cong \mathbb{P}^1$, but $h^1(\mathcal{O}_E) = 1$. So $\delta \neq 0$. The space $H^0(E, \mathcal{O}_E(O))$ has only the constants, for the same reason. Hence $\delta$ is a nonzero multiple of the inclusion $\mathcal{O}_Y(-O) \subset \mathcal{O}_Y$. Near $O$ the complex $K^\bullet$ is $A \xrightarrow{u} A$, where $u$ generates the maximal ideal of $\mathcal{O}_{E,O}$, and
$$ p_\ast\mathcal{L} = 0 , \qquad R^1p_\ast\mathcal{L} \cong \kappa(O) . $$ {#eq:cohb-elliptic-images}
:::

Both families have the same small complex, up to the name of the coordinate. In both the number $h^0$ jumps at one point of a line or curve, although no section over a neighbourhood explains it.

::: check chk:cohb-complex

1. Which complex $K^\bullet$ belongs to $\mathcal{O}(m)$ on $\mathbb{P}^1_A$, for $m \geq 0$ and for $m \leq -2$? Which one for $m = -1$?
2. Where does the proof of @lem:cohb-perfect use that $A$ is Noetherian?
3. In @ex:cohb-line-complex find $H^0$ and $H^1$ of $\mathcal{E}_B$ for $B = k[t]/(t^2)$.
:::
