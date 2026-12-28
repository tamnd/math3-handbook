---
title: Chern classes, products and duality
---

## The first Chern class

Let $\mathcal{L}$ be an invertible sheaf on $X$, and let $e_i$ be a basis of $\mathcal{L}$ on $U_i$ for a finite affine cover. As in @cor:shfc-picard we write $e_j = g_{ij}e_i$ with units $g_{ij}$ on $U_i \cap U_j$, and $g_{ij}g_{jk} = g_{ik}$. Every unit $g$ has the closed form $\frac{dg}{g}$, and $\frac{d(gh)}{gh} = \frac{dg}{g} + \frac{dh}{h}$. So the family
$$ \Bigl(\frac{dg_{ij}}{g_{ij}}\Bigr) \in \check{C}^1(\mathfrak{U}, \Omega^1_X) $$ {#eq:adrc-chern-cochain}
is a cocycle for $\check{d}$ and is killed by $d$. It is a form of degree $1$ in the Čech degree $1$. So it is a cocycle for $\partial$ of the total degree $2$.

::: definition def:adrc-chern (First Chern class in de Rham cohomology) {lean="none: the definition uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $X$ be smooth over $k$. The **first Chern class in de Rham cohomology** of an invertible sheaf $\mathcal{L}$ is the class $c_1(\mathcal{L}) \in H^2_{\mathrm{dR}}(X/k)$ of the cocycle @eq:adrc-chern-cochain.
:::

Other bases $u_ie_i$ replace $g_{ij}$ by $g_{ij}u_j/u_i$. This adds $\check{d}\bigl(\frac{du_i}{u_i}\bigr) = -\partial\bigl(\frac{du_i}{u_i}\bigr)$, so the class does not change. A refinement of the cover restricts the cocycle. So the [first Chern class]{.idx sub="in de Rham cohomology"} $c_1(\mathcal{L})$ depends only on $\mathcal{L}$. We get $c_1(\mathcal{L} \otimes \mathcal{M}) = c_1(\mathcal{L}) + c_1(\mathcal{M})$ and $c_1(f^\ast\mathcal{L}) = f^\ast c_1(\mathcal{L})$. By construction the class lies in $F^1H^2_{\mathrm{dR}}(X/k)$.

::: proposition prop:adrc-chern-powers (Powers of the hyperplane class) {lean="none: the statement uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $k$ be a field and $c = c_1(\mathcal{O}(1)) \in H^2_{\mathrm{dR}}(\mathbb{P}^n_k/k)$. Then $1, c, \dots, c^n$ is a basis of $\bigoplus_m H^m_{\mathrm{dR}}(\mathbb{P}^n_k/k)$, and $c^{n+1} = 0$.
:::

::: proof
By @thm:adrc-projective-space it is enough to show $c^n \neq 0$. On $U_i = \{x_i \neq 0\}$ we take the basis $e_i = x_i$. Then $g_{ij} = x_j/x_i$. Put $t_i = x_i/x_0$, so that $\frac{dg_{ij}}{g_{ij}} = \frac{dt_j}{t_j} - \frac{dt_i}{t_i}$ for $i, j \geq 1$ and $\frac{dg_{0j}}{g_{0j}} = \frac{dt_j}{t_j}$. By @eq:adrc-product the class $c^n$ has the component
$$ \pm\,\frac{dt_1}{t_1} \wedge \Bigl(\frac{dt_2}{t_2} - \frac{dt_1}{t_1}\Bigr) \wedge \dots \wedge \Bigl(\frac{dt_n}{t_n} - \frac{dt_{n-1}}{t_{n-1}}\Bigr) = \pm\,\frac{dt_1 \wedge \dots \wedge dt_n}{t_1 \cdots t_n} $$
on $U_0 \cap \dots \cap U_n$. By @lem:cpsp-sigma this is $\pm\tau$ with the form $\tau$ of @prop:cpsp-trace, whose class has the trace $1$. So the class is not $0$ in $H^n(\mathbb{P}^n, \Omega^n)$. The proof of @thm:adrc-projective-space shows that $H^n(\mathbb{P}^n, \Omega^n) \to H^{2n}_{\mathrm{dR}}(\mathbb{P}^n_k/k)$ is an isomorphism. Hence $c^n \neq 0$.
:::

## Products of schemes

::: proposition prop:adrc-kunneth (Künneth formula) {lean="none: the statement uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $X$ and $Y$ be smooth over any field $k$, with the projections $\operatorname{pr}_1$, $\operatorname{pr}_2$ of $X \times Y$. The map $\alpha \otimes \beta \mapsto \operatorname{pr}_1^\ast\alpha \cdot \operatorname{pr}_2^\ast\beta$ gives isomorphisms
$$ \bigoplus_{a+b=n} H^a_{\mathrm{dR}}(X/k) \otimes_k H^b_{\mathrm{dR}}(Y/k) \cong H^n_{\mathrm{dR}}(X \times Y/k) . $$ {#eq:adrc-kunneth}
In the same way $H^q(X \times Y, \Omega^p)$ is the sum of all $H^{q_1}(X, \Omega^{p_1}) \otimes_k H^{q_2}(Y, \Omega^{p_2})$ with $p_1 + p_2 = p$ and $q_1 + q_2 = q$.
:::

::: proof
Take finite affine covers $\mathfrak{U}$ of $X$ and $\mathfrak{V}$ of $Y$, and let $\mathfrak{W}$ be the cover by the sets $U_i \times V_j$. Let $S$ and $T$ be the full total complexes for $\mathfrak{U}$ and $\mathfrak{V}$. By @eq:adrc-leibniz the rule $\Phi(c \otimes c') = \operatorname{pr}_1^\ast c \cdot \operatorname{pr}_2^\ast c'$ defines a morphism of complexes
$$ \Phi : S \otimes_k T \to \check{C}^\bullet_{\mathrm{full}}(\mathfrak{W}, \Omega^\bullet_{X \times Y}) . $$
We have $\Omega_{X \times Y} = \operatorname{pr}_1^\ast\Omega_X \oplus \operatorname{pr}_2^\ast\Omega_Y$. So $\Omega^p_{X \times Y}$ is the direct sum of the sheaves $\operatorname{pr}_1^\ast\Omega^{p_1}_X \otimes \operatorname{pr}_2^\ast\Omega^{p_2}_Y$ with $p_1 + p_2 = p$. Filter both sides by the degree of forms. On the $p$th quotient $d$ is $0$. There $\Phi$ is, up to signs that depend only on the degrees, the sum of the maps in the proof of @thm:cech-kunneth for the pairs $(\Omega^{p_1}_X, \Omega^{p_2}_Y)$. These are quasi-isomorphisms, and this is the last statement. So $\Phi$ is an isomorphism on the first pages of the spectral sequences of the two filtrations, which are finite. By @prop:dbcx-comparison $\Phi$ is a quasi-isomorphism. Over a field the cohomology of $S \otimes_k T$ is the tensor product of the cohomologies (@thm:exto-kunneth).
:::

::: example ex:adrc-ruled (The product of $\mathbb{P}^1$ with a curve)
Let $C$ be a smooth projective curve that is geometrically connected, of genus $g$. The Hodge numbers of $\mathbb{P}^1$ are $h^{0,0} = h^{1,1} = 1$, and those of $C$ are $1$, $g$, $g$, $1$. The proposition gives the third diamond of @fig:adrc-diamond:
$$ h^{1,0} = h^{0,1} = g , \qquad h^{2,0} = h^{0,2} = 0 , \qquad h^{1,1} = 2 , \qquad h^{2,1} = h^{1,2} = g . $$
By @eq:adrc-kunneth the groups $H^n_{\mathrm{dR}}$ have the dimensions $1, 2g, 2, 2g, 1$. These are the sums of the rows. So the spectral sequence of $\mathbb{P}^1 \times C$ degenerates at $E_1$ in every characteristic.
:::

## Forms of top degree

For duality we need a trace $H^{2n}_{\mathrm{dR}}(X/k) \to k$. Serre duality has a trace on $H^n(X, \Omega^n_X)$. The group $H^{2n}_{\mathrm{dR}}$ is a quotient of $H^n(X, \Omega^n_X)$. If the quotient were smaller, there would be no trace on it. So we must show that $d$ gives nothing in $H^n(X, \Omega^n_X)$. For curves this was the theorem on residues. We write $\omega_X = \Omega^n_X$, and first we put Serre duality in terms of products.

::: lemma lem:adrc-cup-duality (Serre duality by the cup product) {lean="none: Mathlib has no Serre duality"}
Let $X$ be smooth and projective over $k$ of pure dimension $n$, and let $\mathcal{E}$ be locally free of finite rank. For all $i$ the cup product and the trace of @cor:sdua-smooth give a perfect pairing
$$ H^i(X, \mathcal{E}^\vee \otimes \omega_X) \times H^{n-i}(X, \mathcal{E}) \to H^n(X, \omega_X) \to k . $$ {#eq:adrc-cup-duality}
:::

::: proof
For $i = 0$ this is the map $\theta^0$ of @thm:sdua-duality. Let $i \geq 1$, and let the claim hold for $i - 1$ and all locally free sheaves. Choose an exact sequence $0 \to \mathcal{K} \to \mathcal{P} \to \mathcal{E} \to 0$ with $\mathcal{P} = \mathcal{O}_X(-q)^s$ and $q$ so large that $H^i(X, \mathcal{P}^\vee \otimes \omega_X) = 0$ and $H^{n-i}(X, \mathcal{P}) = 0$ (@thm:sfin-serre, @thm:sdua-duality). Then $\mathcal{K}$ is locally free, and we have exact sequences
$$ \begin{gathered} H^{i-1}(\mathcal{P}^\vee \otimes \omega_X) \to H^{i-1}(\mathcal{K}^\vee \otimes \omega_X) \xrightarrow{\delta} H^i(\mathcal{E}^\vee \otimes \omega_X) \to 0 , \\ 0 \to H^{n-i}(\mathcal{E}) \xrightarrow{\delta} H^{n-i+1}(\mathcal{K}) \to H^{n-i+1}(\mathcal{P}) . \end{gathered} $$
The pairings map the first sequence to the dual of the second one. We check that the square with $\delta$ commutes up to a sign. Let $a$ and $b$ be cocycles for $\mathcal{K}^\vee \otimes \omega_X$ and $\mathcal{E}$ of the degrees $i - 1$ and $n - i$, with liftings $\tilde{a}$, $\tilde{b}$ to cochains for $\mathcal{P}^\vee \otimes \omega_X$ and $\mathcal{P}$. By @eq:cech-leibniz
$$ \check{d}(\tilde{a} \cup \tilde{b}) = \check{d}\tilde{a} \cup b + (-1)^{i-1}a \cup \check{d}\tilde{b} , $$
since $\check{d}\tilde{a}$ kills $\mathcal{K}$ and $\check{d}\tilde{b}$ has values in $\mathcal{K}$. So $\delta a \cdot b = \pm a \cdot \delta b$ in $H^n(X, \omega_X)$. Two of the three vertical maps are isomorphisms by induction, so the third one is too.
:::

::: lemma lem:adrc-trace-exact (Exact classes in top degree) {lean="none: the statement uses the cohomology of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $X$ be smooth and projective over $k$ of pure dimension $n \geq 1$. Then the map $H^n(X, \Omega^{n-1}_X) \to H^n(X, \omega_X)$ that $d$ induces is $0$.
:::

The plan of the proof is an induction on $n$ along a hyperplane section $D$.

- For $n = 1$ the lemma is part of @prop:adrc-curves.
- We choose a smooth $D$ of dimension $n - 1$ and allow the simple pole $dt/t$ along $D$.
- The residue along $D$ gives a map $\delta : H^{n-1}(D, \Omega^{n-2}_D) \to H^n(X, \Omega^{n-1}_X)$ that commutes with $d$ up to sign.
- Serre duality shows that $\delta$ is onto. So the case of $D$ gives the case of $X$.

::: proof
A field extension keeps the statement, so let $k$ be algebraically closed. Treat the components one by one, so let $X$ be connected and hence integral. For $n = 1$ see the proof of @prop:adrc-curves. Let $n \geq 2$.

*The section $D$.* By @lem:adrc-cup-duality the space $H^0(X, \Omega^1_X(-a))$ is dual to $H^n(X, (\Omega^1_X)^\vee \otimes \omega_X(a))$. So we can choose $a \geq 1$ with
$$ H^0(X, \Omega^1_X(-a)) = 0 $$ {#eq:adrc-no-forms}
(@thm:sfin-serre). Embed $X$ by $\mathcal{O}_X(a)$, that is, by the Veronese map after the given embedding. By @thm:tspc-bertini and its proof there is a hyperplane that does not contain $X$ and that contains no tangent space of $X$ at a point of $X$. Let $D$ be its intersection with $X$. A local equation $t$ of $D$ then has $dt \neq 0$ in $\Omega^1_X \otimes \kappa(P)$ for each point $P \in D$. So $D$ is a smooth scheme of pure dimension $n - 1$ (@prop:smo-sheaf-rules, @thm:smo-regular). We have $\mathcal{O}_X(D) \cong \mathcal{O}_X(a)$, so $D$ is connected by @cor:sdua-connected, and $D$ is integral.

*Forms with a simple pole.* Let $\Omega^p_X(\log D)$ be the sheaf of all forms $\alpha + \frac{dt}{t} \wedge \beta$ on $X \smallsetminus D$ with regular forms $\alpha$, $\beta$, where $t$ is a local equation of $D$. For $t' = ut$ with a unit $u$ we have $\frac{dt'}{t'} = \frac{dt}{t} + \frac{du}{u}$, so the sheaf does not depend on $t$. Near a point of $D$ there is a basis $dt, \eta_2, \dots, \eta_n$ of $\Omega^1_X$. So $\Omega^1_X(\log D)$ has the basis $\frac{dt}{t}, \eta_2, \dots, \eta_n$, and $\Omega^p_X(\log D)$ is its exterior power. Consider
$$ 0 \to \Omega^p_X \to \Omega^p_X(\log D) \xrightarrow{\ R\ } \Omega^{p-1}_D \to 0 , \qquad R\Bigl(\alpha + \frac{dt}{t} \wedge \beta\Bigr) = \beta|_D . $$ {#eq:adrc-residue-sequence}
The map $R$ is well defined: if $\alpha + \frac{dt}{t} \wedge \beta = 0$, then $dt \wedge \beta = -t\alpha$. By the basis above $\beta$ is a sum $t\beta' + dt \wedge \gamma$, and $\beta|_D = 0$. A new equation $t'$ changes only $\alpha$. The kernel of $R$ is $\Omega^p_X$, because for $\beta = t\beta' + dt \wedge \gamma$ the form $\frac{dt}{t} \wedge \beta = dt \wedge \beta'$ is regular. So @eq:adrc-residue-sequence is exact.

*The map $\delta$.* We have $d\bigl(\alpha + \frac{dt}{t} \wedge \beta\bigr) = d\alpha - \frac{dt}{t} \wedge d\beta$. So $d$ maps the sequence for $p = n - 1$ to the one for $p = n$, with $-d$ on the forms on $D$. For the connecting maps this means that the square
$$ \begin{array}{ccc} H^{n-1}(D, \Omega^{n-2}_D) & \xrightarrow{\ \delta\ } & H^n(X, \Omega^{n-1}_X) \\ {\scriptstyle -d}\downarrow & & \downarrow{\scriptstyle d} \\ H^{n-1}(D, \omega_D) & \xrightarrow{\ \delta\ } & H^n(X, \omega_X) \end{array} $$ {#eq:adrc-residue-square}
commutes. The left map is $0$ by induction. So the right map is $0$ on the image of $\delta$. It remains to show that the upper $\delta$ is onto.

*The upper map is onto.* It is enough that $H^n(X, \Omega^{n-1}_X(\log D)) = 0$. Put $\mathcal{W} = \Omega^1_X(\log D)$. This sheaf has rank $n$, and $\Lambda^n\mathcal{W} = \omega_X(D)$. The wedge product $\mathcal{W} \times \Lambda^{n-1}\mathcal{W} \to \Lambda^n\mathcal{W}$ is perfect. So
$$ (\Lambda^{n-1}\mathcal{W})^\vee \otimes \omega_X \cong \mathcal{W} \otimes \omega_X(D)^\vee \otimes \omega_X \cong \mathcal{W}(-D) , $$
and by @lem:adrc-cup-duality we need $H^0(X, \mathcal{W}(-D)) = 0$. The sequence @eq:adrc-residue-sequence for $p = 1$, twisted by $\mathcal{O}_X(-D) \cong \mathcal{O}_X(-a)$, is
$$ 0 \to \Omega^1_X(-a) \to \mathcal{W}(-D) \to \mathcal{O}_D(-a) \to 0 . $$
The first sheaf has no global sections by @eq:adrc-no-forms. Let $s \neq 0$ be a section of $\mathcal{O}_D(-a)$. Since $D$ is integral, $s^m \neq 0$ in $H^0(D, \mathcal{O}_D(-am))$ for all $m \geq 1$. But this space is dual to $H^{n-1}(D, \omega_D(am))$, which is $0$ for large $m$ because $n - 1 \geq 1$. So there is no such $s$, and $H^0(X, \mathcal{W}(-D)) = 0$.
:::

## Poincaré duality

::: theorem thm:adrc-poincare (Poincaré duality) {lean="none: Mathlib has neither Serre duality nor the complex of the sheaves of forms on a scheme"}
Let $X$ be smooth, projective and geometrically connected over a field $k$, of dimension $n$.

1. The map $H^n(X, \omega_X) \to H^{2n}_{\mathrm{dR}}(X/k)$ is an isomorphism. So the trace of Serre duality gives an isomorphism $\operatorname{tr} : H^{2n}_{\mathrm{dR}}(X/k) \cong k$.
2. For all $i$ the pairing $H^i_{\mathrm{dR}}(X/k) \times H^{2n-i}_{\mathrm{dR}}(X/k) \to k$, $(\alpha, \beta) \mapsto \operatorname{tr}(\alpha\beta)$, is perfect.
:::

- We cut the complex at the degree $p$ of forms, into $\Omega^{\geq p}_X$ and its quotient.
- The lemma gives part 1.
- The product pairs $\Omega^{\geq p}_X$ with the quotient for $n + 1 - p$, because forms of degree $n + 1$ are $0$.
- We go down from $p = n + 1$ to $p = 0$. Each step adds one case of Serre duality, by the five lemma.

::: proof
Let $\mathcal{Q}_p = \Omega^\bullet_X/\Omega^{\geq p}_X$. It has the terms $\Omega^j_X$ with $j < p$. There are exact sequences
$$ 0 \to \Omega^{p-1}_X[-(p-1)] \to \mathcal{Q}_p \to \mathcal{Q}_{p-1} \to 0 . $$ {#eq:adrc-quotients}

*Part 1.* For $n = 0$ the scheme $X$ is $\operatorname{Spec} k$. Let $n \geq 1$. The group $H^m(X, \Omega^j_X[-j]) = H^{m-j}(X, \Omega^j_X)$ is $0$ for $m > n + j$. By @eq:adrc-quotients therefore $H^{2n}(X, \mathcal{Q}_n) = 0$, and $H^n(X, \Omega^{n-1}_X) \to H^{2n-1}(X, \mathcal{Q}_n)$ is onto. Now $0 \to \Omega^n_X[-n] \to \Omega^\bullet_X \to \mathcal{Q}_n \to 0$ gives the exact sequence
$$ H^{2n-1}(X, \mathcal{Q}_n) \xrightarrow{\ \delta\ } H^n(X, \omega_X) \to H^{2n}_{\mathrm{dR}}(X/k) \to 0 . $$
The composite $H^n(X, \Omega^{n-1}_X) \to H^{2n-1}(X, \mathcal{Q}_n) \to H^n(X, \omega_X)$ is the map induced by $d$, up to sign. It is $0$ by @lem:adrc-trace-exact, so $\delta = 0$. By @lem:adrc-cup-duality the trace $H^n(X, \omega_X) \to k$ is dual to $k \to H^0(X, \mathcal{O}_X)$, which is an isomorphism (@prop:vlc-constants).

*The pairings.* We use full cochains for a finite affine cover. A product of a cochain of $\Omega^{\geq p}_X$ with one of $\Omega^{\geq n+1-p}_X$ is $0$. So @eq:adrc-product gives a product of cochains of $\Omega^{\geq p}_X$ and $\mathcal{Q}_{n+1-p}$ with values in $\Omega^\bullet_X$, and pairings
$$ H^i(X, \Omega^{\geq p}_X) \times H^{2n-i}(X, \mathcal{Q}_{n+1-p}) \to H^{2n}_{\mathrm{dR}}(X/k) \cong k . $$ {#eq:adrc-pairings}
For $p = n + 1$ both complexes are $0$. For $p = 0$ the pairing is the one of the theorem. We show by descending induction on $p$ that all pairings @eq:adrc-pairings are perfect.

*The step.* Let the claim hold for $p + 1$. The sequence @eq:adrc-truncation for $\Omega^{\geq p}_X$ and the sequence @eq:adrc-quotients for $\mathcal{Q}_{n+1-p}$ give two rows, the second one dualized:
$$ \begin{array}{ccccccc} H^i(\Omega^{\geq p+1}_X) & \to & H^i(\Omega^{\geq p}_X) & \to & H^{i-p}(\Omega^p_X) & \xrightarrow{\delta} & H^{i+1}(\Omega^{\geq p+1}_X) \\ \downarrow & & \downarrow & & \downarrow & & \downarrow \\ H^{2n-i}(\mathcal{Q}_{n-p})^\vee & \to & H^{2n-i}(\mathcal{Q}_{n+1-p})^\vee & \to & H^{n-i+p}(\Omega^{n-p}_X)^\vee & \xrightarrow{\delta^\vee} & H^{2n-i-1}(\mathcal{Q}_{n-p})^\vee \end{array} $$ {#eq:adrc-ladder}
Both rows continue to the left with $H^{i-p-1}(\Omega^p_X)$ and $H^{n-i+p+1}(\Omega^{n-p}_X)^\vee$. All groups have finite dimension.

The maps between groups of $\Omega^p_X$ and $\Omega^{n-p}_X$ come from the cup product and the wedge product, up to sign. The wedge product identifies $\Omega^p_X$ with $(\Omega^{n-p}_X)^\vee \otimes \omega_X$, as in the proof of @cor:sdua-hodge-symmetry. So these maps are isomorphisms by @lem:adrc-cup-duality. The maps for $p + 1$ are isomorphisms by induction.

All pairings come from one product of cochains. So the squares without a connecting map commute. For a square with $\delta$ take cocycles $a$ of $\Omega^p_X[-p]$ and $b$ of $\mathcal{Q}_{n-p}$ with total degrees that add up to $2n - 1$. Lift them to cochains $\tilde{a}$ of $\Omega^{\geq p}_X$ and $\tilde{b}$ of $\mathcal{Q}_{n+1-p}$. By @eq:adrc-leibniz
$$ \partial(\tilde{a} \cdot \tilde{b}) = \partial\tilde{a} \cdot \tilde{b} \pm \tilde{a} \cdot \partial\tilde{b} , $$
and the two terms represent $\delta a \cdot b$ and $a \cdot \delta b$. The left side is $0$ in $H^{2n}_{\mathrm{dR}}$. So the square commutes up to a sign. We can change the signs of the vertical maps such that all squares commute. By the five lemma (@thm:chcx-five) the map for $\Omega^{\geq p}_X$ is an isomorphism.
:::

So $\dim_k H^i_{\mathrm{dR}}(X/k) = \dim_k H^{2n-i}_{\mathrm{dR}}(X/k)$. This holds in every characteristic, and we did not use that the spectral sequence degenerates.

::: example ex:adrc-elliptic-pairing (The pairing on an elliptic curve)
Take $[\omega]$ and $[\eta]$ from @eq:adrc-elliptic-basis. By @eq:adrc-product the product $[\omega][\eta]$ has the one component $-\frac{2x^2}{y}\,\omega$ on $U_0 \cap U_1$, because there are no forms of degree $2$. At $O$ it is $(-2w^{-1} + \cdots)(-2 + \cdots)\,dw$, with the residue $4$. So $\operatorname{tr}([\omega][\eta]) = \pm 4$, where the sign depends on the sign in the isomorphism between Čech classes and residues. By the rule $\beta\alpha = -\alpha\beta$ the squares $[\omega]^2$ and $[\eta]^2$ are $0$. The matrix of the pairing is $\pm\begin{pmatrix} 0 & 4 \\ -4 & 0 \end{pmatrix}$, and it is invertible because the characteristic is not $2$.
:::

::: check chk:adrc-duality

1. Let $k$ have characteristic $\ell > 0$. Show $c_1(\mathcal{L}^{\otimes \ell}) = 0$ for every invertible sheaf $\mathcal{L}$.
2. Find the Hodge numbers of $\mathbb{P}^1 \times \mathbb{P}^2$ and the dimensions of all $H^n_{\mathrm{dR}}$.
3. Where does the proof of @lem:adrc-trace-exact use $n \geq 2$?
4. Which part of @thm:adrc-poincare fails for $X = \mathbb{A}^1$ in characteristic $0$?
:::
