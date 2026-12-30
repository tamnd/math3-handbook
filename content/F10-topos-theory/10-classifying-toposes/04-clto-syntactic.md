---
title: The syntactic category
---

A geometric theory builds a category out of its own formulas. Its objects are formulas in context, and its arrows are formulas that the theory proves to be graphs of functions. This section defines the category and finds its limits, images and unions by deduction. Throughout, $\mathbb{T}$ is a geometric theory over $\Sigma$.

## Objects and arrows

Two formulas in context $\{\vec{x} . \varphi\}$ and $\{\vec{x}' . \varphi'\}$ are *equivalent* if $\vec{x}$ and $\vec{x}'$ have the same list of sorts and $\mathbb{T}$ proves $\varphi' \dashv\vdash_{\vec{x}'} \varphi[\vec{x}'/\vec{x}]$. So we may rename the variables of the context. For each list of sorts we fix one context, and there the set $S_\varphi$ of @lem:clto-normal-form stands for the class of $\varphi$. When we write two objects at once, we choose their contexts disjoint.

::: definition def:clto-syntactic-category (Syntactic category) {lean="none: this chapter has no Lean ties"}
The **syntactic category** $\mathcal{C}_{\mathbb{T}}$ of $\mathbb{T}$ has the following objects and arrows.

1. Its objects are the classes of geometric formulas in context $\{\vec{x} . \varphi\}$ under equivalence.
2. An arrow $\{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$ is a class, under provable equivalence in $\mathbb{T}$, of geometric formulas $\theta$ in context $\vec{x}, \vec{y}$ with three properties:
$$ \begin{aligned} & \theta \vdash_{\vec{x}, \vec{y}} \varphi \wedge \psi , \qquad \varphi \vdash_{\vec{x}} \exists \vec{y} \, \theta , \\ & \theta \wedge \theta[\vec{y}'/\vec{y}] \vdash_{\vec{x}, \vec{y}, \vec{y}'} \vec{y} = \vec{y}' . \end{aligned} $$
3. The composite of $\theta$ with $\eta \colon \{\vec{y} . \psi\} \to \{\vec{z} . \chi\}$ is $\{\vec{x}, \vec{z} . \exists \vec{y} \, (\theta \wedge \eta)\}$. The identity of $\{\vec{x} . \varphi\}$ is $\varphi \wedge \vec{x} = \vec{x}'$.
:::

The second property says that $\theta$ is *total*, and the third says that it is *single-valued*. In $\mathsf{Set}$ these two properties make $[\![ \theta ]\!]$ the graph of a function. @fig:clto-functional shows the three properties.

::: figure fig:clto-functional {fig=f10-clto-functional width=0.85}
Three relations from a set $X$ of four points to a set $Y$ of three points. The first is total and single-valued, so it is the graph of a function and an arrow of the syntactic category. The second leaves a point of $X$ with no partner, and the third gives one point two partners. The program checks the two properties for each relation.
:::

We check that the composite is an arrow. The first property follows from $\theta \wedge \eta \vdash \varphi \wedge \chi$ by rule 5. For totality, $\varphi \vdash \exists \vec{y} \, \theta$ and $\theta \vdash \psi \vdash \exists \vec{z} \, \eta$ give $\varphi \vdash \exists \vec{y} \, (\theta \wedge \exists \vec{z} \, \eta)$. The Frobenius law gives $\varphi \vdash \exists \vec{y} \, \exists \vec{z} \, (\theta \wedge \eta)$. For single values, the Frobenius law gives
$$ \exists \vec{y} \, (\theta \wedge \eta) \wedge \exists \vec{y}' \, (\theta' \wedge \eta') \vdash \exists \vec{y} \, \exists \vec{y}' \, (\theta \wedge \theta' \wedge \eta \wedge \eta') , $$
where the prime replaces $\vec{y}, \vec{z}$ by $\vec{y}', \vec{z}'$. Under the $\exists$, the formula proves $\vec{y} = \vec{y}'$. The equality rule then turns $\eta'$ into $\eta[\vec{z}'/\vec{z}]$, and single values of $\eta$ give $\vec{z} = \vec{z}'$. Rule 5 removes $\vec{y}$ and $\vec{y}'$, since $\vec{z} = \vec{z}'$ has no $\vec{y}$.

Composition is well defined. Indeed, if $\theta \dashv\vdash \theta_1$ and $\eta \dashv\vdash \eta_1$, then $\exists \vec{y} \, (\theta \wedge \eta) \dashv\vdash \exists \vec{y} \, (\theta_1 \wedge \eta_1)$, since $\wedge$ and $\exists$ preserve $\vdash$. Both composites of three arrows are equivalent to $\exists \vec{y} \, \exists \vec{z} \, (\theta \wedge \eta \wedge \zeta)$ by the Frobenius law, so composition is associative. The equality rule gives $\exists \vec{x} \, (\varphi \wedge \vec{x} = \vec{x}' \wedge \theta) \dashv\vdash \theta[\vec{x}'/\vec{x}]$, so the identities are units. The objects in one context form a set by @lem:clto-normal-form. So do the arrows, since an arrow is a class of formulas in the context $\vec{x}, \vec{y}$. So $\mathcal{C}_{\mathbb{T}}$ is small.

## Limits, images and unions

For a formula $\chi$ with $\chi \vdash_{\vec{x}} \varphi$, the formula $\chi \wedge \vec{x} = \vec{x}'$ is an arrow $\{\vec{x} . \chi\} \to \{\vec{x}' . \varphi\}$. We call it the *inclusion*. For an arrow $\theta$ as above and a formula $\xi \vdash_{\vec{x}} \varphi$, write
$$ \theta^\ast \chi = \exists \vec{y} \, (\theta \wedge \chi) \text{ for } \chi \vdash_{\vec{y}} \psi , \qquad \exists_\theta \xi = \exists \vec{x} \, (\theta \wedge \xi) . $$

::: proposition prop:clto-syntactic-structure (Structure of the syntactic category) {lean="none: this chapter has no Lean ties"}
Let $\theta \colon \{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$ be an arrow of $\mathcal{C}_{\mathbb{T}}$.

1. $\{() . \top\}$ is terminal. The product of $\{\vec{x} . \varphi\}$ and $\{\vec{y} . \psi\}$ is $\{\vec{x}, \vec{y} . \varphi \wedge \psi\}$, with the projections $\varphi \wedge \psi \wedge \vec{x} = \vec{x}'$ and $\varphi \wedge \psi \wedge \vec{y} = \vec{y}'$. The equalizer of $\theta$ and $\theta' \colon \{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$ is the inclusion of $\{\vec{x} . \exists \vec{y} \, (\theta \wedge \theta')\}$. So $\mathcal{C}_{\mathbb{T}}$ has finite limits, and the pullback of $\theta$ and $\eta \colon \{\vec{z} . \omega\} \to \{\vec{y} . \psi\}$ is $\{\vec{x}, \vec{z} . \exists \vec{y} \, (\theta \wedge \eta)\}$.
2. Each subobject of $\{\vec{y} . \psi\}$ is the inclusion of a unique $\{\vec{y} . \chi\}$ with $\chi \vdash_{\vec{y}} \psi$, up to provable equivalence. So $\operatorname{Sub}\{\vec{y} . \psi\}$ is the order of these formulas under $\vdash_{\vec{y}}$. It is a complete lattice, with $\wedge$ as meet and $\bigvee$ as join.
3. The pullback of the subobject $\{\vec{y} . \chi\}$ along $\theta$ is $\{\vec{x} . \theta^\ast \chi\}$.
4. The least subobject through which $\theta$ factors is $\{\vec{y} . \exists \vec{x} \, \theta\}$, the *image* of $\theta$. In general $\exists_\theta \dashv \theta^\ast$.
5. Pullback along $\theta$ preserves joins of subobjects and images.
:::

::: proof
*1.* An arrow from $\{\vec{x} . \varphi\}$ to $\{() . \top\}$ is a formula $\theta$ in context $\vec{x}$ with $\theta \vdash \varphi$ and $\varphi \vdash \theta$, so it is unique. Two arrows $\alpha$ and $\beta$ from $\{\vec{w} . \omega\}$ to the factors give the arrow $\alpha \wedge \beta$ to the product, and it is the only arrow whose composites with the projections are $\alpha$ and $\beta$. For the equalizer, take an arrow $\alpha \colon \{\vec{w} . \omega\} \to \{\vec{x} . \varphi\}$. By single values of $\theta$ and $\theta'$, $\exists \vec{x} \, (\alpha \wedge \theta) \dashv\vdash \exists \vec{x} \, (\alpha \wedge \theta')$ if and only if $\alpha \vdash \exists \vec{y} \, (\theta \wedge \theta')$. These arrows are those that factor through the inclusion. The pullback is the equalizer of the two composites from the product, and the formula of the equalizer gives it.

*2.* An arrow $\mu \colon \{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$ is mono if and only if its two projections from its kernel pair are equal. By part 1, this kernel pair is $\{\vec{x}, \vec{x}' . \exists \vec{y} \, (\mu \wedge \mu[\vec{x}'/\vec{x}])\}$. So $\mu$ is mono if and only if $\mu \wedge \mu[\vec{x}'/\vec{x}] \vdash \vec{x} = \vec{x}'$. Then $\mu$, read from $\vec{y}$ to $\vec{x}$, is an arrow $\{\vec{y} . \exists \vec{x} \, \mu\} \to \{\vec{x} . \varphi\}$, inverse to $\mu$. So $\mu$ is isomorphic over $\{\vec{y} . \psi\}$ to the inclusion of $\chi = \exists \vec{x} \, \mu$. An arrow over $\{\vec{y} . \psi\}$ from the inclusion of $\chi$ to that of $\chi'$ exists if and only if $\chi \vdash \chi'$, and it is unique. Joins exist by rule 4, over each set of formulas.

*3.* The pullback of $\theta$ and the inclusion of $\chi$ is $\{\vec{x}, \vec{y} . \theta \wedge \chi\}$, by part 1 and the equality rule. Its projection to $\{\vec{x} . \varphi\}$ is mono, with the image $\exists \vec{y} \, (\theta \wedge \chi)$.

*4.* The arrow $\theta$ factors through the inclusion of $\chi$ if and only if $\theta \vdash \chi$, that is, $\exists \vec{x} \, \theta \vdash \chi$ by rule 5. In the same way, $\exists \vec{x} \, (\theta \wedge \xi) \vdash \chi$ holds if and only if $\xi \vdash \exists \vec{y} \, (\theta \wedge \chi)$. The direction from left to right uses $\xi \vdash \varphi \vdash \exists \vec{y} \, \theta$ and the Frobenius law. The other direction uses the Frobenius law and single values.

*5.* The distributive law and the commutation of $\exists$ with $\bigvee$ (in the proof of @lem:clto-normal-form) give $\theta^\ast \bigvee_i \chi_i \dashv\vdash \bigvee_i \theta^\ast \chi_i$. For images, let $\eta \colon \{\vec{z} . \omega\} \to \{\vec{y} . \psi\}$. By part 1, its pullback along $\theta$ has the image $\exists \vec{z} \, \exists \vec{y} \, (\theta \wedge \eta)$ in context $\vec{x}$. By the Frobenius law this is $\exists \vec{y} \, (\theta \wedge \exists \vec{z} \, \eta) = \theta^\ast(\exists \vec{z} \, \eta)$.
:::

## The theory of a bare sort

::: example ex:clto-bare-sort (The empty theory of one sort)
Let $\mathbb{T}$ have one sort, no symbols and no axioms. A meet $\alpha$ of equations among $x_1, \dots, x_n$ gives an equivalence relation $E$ on $[n]$. Choose one variable in each of the $k$ classes. The formula $\alpha \wedge \vec{x} = \vec{x}'$, with $x'_i$ the chosen variable of the class of $x_i$, gives an isomorphism $\{\vec{x} . \alpha\} \cong \{x_1, \dots, x_k . \top\}$ after renaming. A map $u \colon [m] \to [n]$ gives the arrow $\alpha_u = \bigwedge_j y_j = x_{u(j)}$ from $\{\vec{x} . \top\}$ to $\{\vec{y} . \top\}$. The equality rule gives $\exists \vec{y} \, (\alpha_u \wedge \alpha_v) \dashv\vdash \alpha_{u v}$, so the composite of $\alpha_u$ and $\alpha_v$ is $\alpha_{u v}$.

Each arrow $\{\vec{x} . \top\} \to \{\vec{y} . \top\}$ given by a meet $\alpha$ of equations is some $\alpha_u$. Let $E$ be the equivalence relation of $\alpha$ on the variables. By soundness, totality holds in the set $[n]$ with $x_i = i$. So no two $x_i$ are $E$-equivalent. Single values hold in the set $[n + 2]$, with two new values for $y_j$. So each $y_j$ is $E$-equivalent to one $x_{u(j)}$. Then $\alpha$ and $\alpha_u$ generate the same $E$, and the equality rules give $\alpha \dashv\vdash \alpha_u$. Distinct maps $u$ give distinct arrows, by soundness in $[n]$. So the formulas $\{\vec{x} . \top\}$, with the arrows given by meets of equations, form a category equivalent to $\mathsf{FinSet}^{\mathrm{op}}$, the site of Section 10.1.
:::

::: check chk:clto-syntactic
1. In the theory of groups, write the arrow $\{x, y . \top\} \to \{z . \top\}$ of multiplication. Check that it is total and single-valued.
2. Show that the arrow $\{x . \top\} \to \{() . \top\}$ in the empty theory of one sort is not an isomorphism.
:::
