---
title: The codes
---

In this section and the next, $(X, x_0)$ is a pointed type in $\mathcal{U}_i$ that is $n$-connected, with $n \ge 0$. We want to show that each type $\lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ with $u : \mathrm{N} = \mathrm{N}$ is contractible. As in Chapter 8, we put these types into a family over all paths from the north pole, and we call its values codes. Over the south pole the codes are types of meridians (@fig:freu-codes):
$$ \mathrm{Code}_{\mathrm{N}}(u) := \Big\lVert \textstyle\sum_{x : X} \sigma(x) = u \Big\rVert_{2n} , \qquad \mathrm{Code}_{\mathrm{S}}(q) := \Big\lVert \textstyle\sum_{x : X} m_x = q \Big\rVert_{2n} , $$
for $u : \mathrm{N} = \mathrm{N}$ and $q : \mathrm{N} = \mathrm{S}$. So $\mathrm{Code}_{\mathrm{N}}(u) \equiv \lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ and $\mathrm{Code}_{\mathrm{S}}(q) \equiv \lVert \mathrm{fib}_{\mathrm{merid}}(q) \rVert_{2n}$.

::: figure fig:freu-codes {fig=f11-freu-codes width=0.75}
The codes over the two poles. Over a loop $u$ at $\mathrm{N}$ the code is a point $x_2$ with a path $\sigma(x_2) = u$. Over a path $q$ to $\mathrm{S}$ it is a point $x$ with a path $m_x = q$. Along the meridian $m_{x_1}$ the loop $u$ goes to $u \bullet m_{x_1}$, and the equivalence $E_{x_1, u}$ carries the codes along.
:::

## Two tools

The first tool computes transport in a family of truncated fibers. Let $h : X \to Z$ and $k : V \to Z$ be maps, $t : v = v'$ a path in $V$, and $s : h(x) = k(v)$. Then
$$ \mathrm{transport}^{w \mapsto \lVert \sum_{y} h(y) = k(w) \rVert_{2n}}\big(t, \lvert (x, s) \rvert\big) = \big\lvert (x, s \bullet \mathrm{ap}_k(t)) \big\rvert . $$ {#eq:freu-transport}
At $t \equiv \mathrm{refl}$ both sides are $\lvert (x, s) \rvert$, since $s \bullet \mathrm{refl} \equiv s$, so path induction on $t$ gives the path. Here and below, $\lvert \cdot \rvert$ is $\lvert \cdot \rvert_{2n}$.

The second tool is a section of two variables, from @thm:freu-wedge-connectivity. Put $P(x_1, x_2) := \mathrm{Code}_{\mathrm{S}}(\sigma(x_2) \bullet m_{x_1})$, a family of $(n + n)$-types over $X \times X$. On the two axes we use the paths
$$ \begin{aligned} \beta_{x_1} &:= \mathrm{lu}_{m_{x_1}}^{-1} \bullet \mathrm{ap}_{- \bullet m_{x_1}}(\sigma_0)^{-1} : m_{x_1} = \sigma(x_0) \bullet m_{x_1} , \\ \alpha_{x_2} &:= \mathrm{ap}_{m_{x_2} \bullet -}(\iota'_{m_{x_0}})^{-1} \bullet \mathrm{assoc}_{m_{x_2}, m_{x_0}^{-1}, m_{x_0}} : m_{x_2} = \sigma(x_2) \bullet m_{x_0} . \end{aligned} $$
The path $\alpha_{x_2}$ starts at $m_{x_2} \equiv m_{x_2} \bullet \mathrm{refl}$. Put $f(x_1) := \lvert (x_1, \beta_{x_1}) \rvert$ and $g(x_2) := \lvert (x_2, \alpha_{x_2}) \rvert$. Both $\beta_{x_0}$ and $\alpha_{x_0}$ are paths $m_{x_0} = (m_{x_0} \bullet m_{x_0}^{-1}) \bullet m_{x_0}$. They are equal: replace $m_{x_0}$ by any path $r : \mathrm{N} = y$ with $y$ free in both formulas, and use based path induction on $r$. At $r \equiv \mathrm{refl}$ every path in the two formulas is $\mathrm{refl}$, so both are $\mathrm{refl}$. Let $c : \beta_{x_0} = \alpha_{x_0}$ be the path we get, and $p := \mathrm{ap}_{s \mapsto \lvert (x_0, s) \rvert}(c) : f(x_0) = g(x_0)$.

@thm:freu-wedge-connectivity, with $A := B := X$ and the connectivity $n$ for both, now gives
$$ e : \textstyle\prod_{x_1, x_2 : X} \mathrm{Code}_{\mathrm{S}}(\sigma(x_2) \bullet m_{x_1}) , \quad H_1 : \prod_{x_1} e(x_1, x_0) = f(x_1) , \quad H_2 : \prod_{x_2} e(x_0, x_2) = g(x_2) . $$
The level $2n$ of the codes is the largest level for which the theorem builds $e$.

## The family of codes

Put $R(z) := (\mathrm{N} = z) \to \mathcal{U}_i$ for $z : \Sigma X$, a type in $\mathcal{U}_{i+1}$. For a path $p$ in $\Sigma X$ let $L_p$ be the equivalence of part 1 of @lem:hits-over-functions. We take it for the family $z \mapsto (\mathrm{N} = z)$ and the type $Y := \mathcal{U}_i$, in the universe $\mathcal{U}_{i+1}$. Over $p := m_{x_1}$ it gives
$$ L_{m_{x_1}} : \big(\mathrm{Code}_{\mathrm{N}} =^R_{m_{x_1}} \mathrm{Code}_{\mathrm{S}}\big) \simeq \textstyle\prod_{u : \mathrm{N} = \mathrm{N}} \mathrm{Code}_{\mathrm{N}}(u) = \mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1}) , $$
since $\mathrm{transport}^{z \mapsto \mathrm{N} = z}(m_{x_1}, u) \equiv u \bullet m_{x_1}$ by part 2 of @thm:pths-transport-paths.

::: lemma lem:freu-codes (The codes) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so a family of types defined over a suspension has no counterpart there"}
Let $(X, x_0)$ in $\mathcal{U}_i$ be pointed and $n$-connected, with $n \ge 0$, and let $e$ be as above. There are equivalences
$$ E_{x_1, u} : \mathrm{Code}_{\mathrm{N}}(u) \simeq \mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1}) \qquad (x_1 : X,\ u : \mathrm{N} = \mathrm{N}) $$
with $E_{x_1, u}(\lvert (x_2, r) \rvert) \equiv \mathrm{transport}^{v \mapsto \mathrm{Code}_{\mathrm{S}}(v \bullet m_{x_1})}(r, e(x_1, x_2))$. There is a family $\mathrm{Code} : \prod_{y : \Sigma X} \big((\mathrm{N} = y) \to \mathcal{U}_i\big)$ with $\mathrm{Code}(\mathrm{N}) \equiv \mathrm{Code}_{\mathrm{N}}$ and $\mathrm{Code}(\mathrm{S}) \equiv \mathrm{Code}_{\mathrm{S}}$, and for each $x_1 : X$ a path
$$ L_{m_{x_1}}\big(\mathrm{apd}_{\mathrm{Code}}(m_{x_1})\big) = \lambda u.\, \mathrm{ua}(E_{x_1, u}) . $$
The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$, and function extensionality for these two universes.
:::

::: proof
Step 1: the maps. Fix $x_1$ and $u$. The type $\mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1})$ is a $2n$-type. So truncation recursion defines $E_{x_1, u}$ by its value on $\lvert (x_2, r) \rvert$ with $r : \sigma(x_2) = u$, and we take the value in the statement. Here $e(x_1, x_2)$ lies over $v \equiv \sigma(x_2)$, and $r$ carries it to $v \equiv u$.

Step 2: the maps at $x_0$ are equivalences. For $r : \sigma(x_2) = u$ put $\varphi(r) := \alpha_{x_2} \bullet \mathrm{ap}_{- \bullet m_{x_0}}(r) : m_{x_2} = u \bullet m_{x_0}$. The map $- \bullet m_{x_0}$ is an equivalence, with the inverse $- \bullet m_{x_0}^{-1}$, so $\mathrm{ap}_{- \bullet m_{x_0}}$ is an equivalence by @thm:eqvt-ap-equivalence. Concatenation with $\alpha_{x_2}$ is an equivalence too, so each $\varphi$ is one. By @thm:eqvt-total, $\mathrm{tot}(\varphi) : \mathrm{fib}_\sigma(u) \to \mathrm{fib}_{\mathrm{merid}}(u \bullet m_{x_0})$ is an equivalence, and so is $F_u := \lVert \mathrm{tot}(\varphi) \rVert_{2n}$, by part 3 of @lem:trnc-functor. We show $E_{x_0, u}(d) = F_u(d)$ for each $d$. These are paths in a $2n$-type, so by truncation induction we may take $d \equiv \lvert (x_2, r) \rvert$. Then
$$ \begin{aligned} E_{x_0, u}(\lvert (x_2, r) \rvert) &\equiv \mathrm{transport}(r, e(x_0, x_2)) = \mathrm{transport}(r, \lvert (x_2, \alpha_{x_2}) \rvert) \\ &= \lvert (x_2, \alpha_{x_2} \bullet \mathrm{ap}_{- \bullet m_{x_0}}(r)) \rvert \equiv F_u(\lvert (x_2, r) \rvert) , \end{aligned} $$
by $H_2(x_2)$, by @eq:freu-transport with $h := \mathrm{merid}$ and $k := - \bullet m_{x_0}$, and by part 1 of @lem:trnc-functor. So $E_{x_0, u}$ is an equivalence by @lem:eqvt-homotopic-equivalence.

Step 3: the maps at each $x_1$ are equivalences. Let $I(x_1) := \prod_{u} \mathrm{biinv}(E_{x_1, u})$. By @thm:uafe-equivalence-property and part 4 of @thm:ntyp-closure, each $I(x_1)$ is a proposition. Here we use $n \ge 0$: the type $X$ is $0$-connected by @lem:trnc-connected-lower, so $\hat x_0 : \mathbf{1} \to X$ is $(-1)$-connected by @prop:trnc-point-connected. Part 1 of @thm:trnc-connected-induction at level $-1$ extends the element of $I(x_0)$ from Step 2 to a section of $I$.

Step 4: the family. Define $\mathrm{Code} := \mathrm{ind}_{\sqcup}(h, k, G) : \prod_{y : \Sigma X} R(y)$ by @def:hits-pushout, with $h(\star) := \mathrm{Code}_{\mathrm{N}}$, $k(\star) := \mathrm{Code}_{\mathrm{S}}$ and
$$ G(x_1) := L_{m_{x_1}}^{-1}\big(\lambda u.\, \mathrm{ua}(E_{x_1, u})\big) : \mathrm{Code}_{\mathrm{N}} =^R_{m_{x_1}} \mathrm{Code}_{\mathrm{S}} . $$
Point constructors compute by a judgement, so $\mathrm{Code}(\mathrm{N}) \equiv \mathrm{Code}_{\mathrm{N}}$ and $\mathrm{Code}(\mathrm{S}) \equiv \mathrm{Code}_{\mathrm{S}}$. The path $\beta_{\sqcup}(x_1) : \mathrm{apd}_{\mathrm{Code}}(m_{x_1}) = G(x_1)$, with $\mathrm{ap}_{L_{m_{x_1}}}$ and the path $L(L^{-1}(\psi)) = \psi$, gives the last claim.

The axioms: Step 4 uses univalence for $\mathcal{U}_i$ in $\mathrm{ua}$, and function extensionality for $\mathcal{U}_{i+1}$ in @lem:hits-over-functions. Steps 2 and 3 and the section $e$ use the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$ and function extensionality for $\mathcal{U}_i$, through the cited results.
:::

The two sides of $e$ have two different jobs. The side $g$ with $H_2$ makes $E_{x_0, u}$ an equivalence. The side $f$ with $H_1$ is used in @sec:freu-proof, to compute a transport. The path at the corner of the square is not used at all.

::: check chk:freu-codes

1. Why does truncation recursion apply in Step 1, and why does truncation induction apply in Step 2?
2. Which step uses $n \ge 0$ outside the wedge connectivity lemma?
3. Why is $\mathrm{Code}$ defined by $\mathrm{ind}_{\sqcup}$ and not by $\mathrm{rec}_{\sqcup}$?
:::
