---
title: Exercises
---

::: exercise exr:prj-clear {level=1}
Find the primitive integer vector of the point $(3/4 : 5/6 : 1)$. Modulo which primes does a coordinate of the point become $0$? Give the reductions there.
:::

::: exercise exr:prj-point {level=1}
Let $k$ be a field and let $x$ have the degree $1$. Describe the schemes $\operatorname{Proj} k[x]$ and $\operatorname{Proj} k[x]/(x^2)$.
:::

::: exercise exr:prj-conic-pieces {level=1}
Let $C = \operatorname{Proj} A[x, y, z]/(xz - y^2)$ over a ring $A$. Compute the rings of the pieces $D_+(x)$, $D_+(y)$ and $D_+(z)$. Which two of them cover $C$, and how are these two glued?
:::

::: exercise exr:prj-irrelevant {level=1}
Show that $(x, y)$ is the only homogeneous prime ideal of $k[x, y]$ that is not a point of $\operatorname{Proj} k[x, y]$. Which homogeneous prime ideals of $A[x, y]$ are left out for a ring $A$?
:::

::: exercise exr:prj-intersection {level=2}
Let $f$ and $g$ be homogeneous elements of positive degree of a graded ring.

1. Show that $D_+(f) \cap D_+(g) = D_+(fg)$.
2. Let $f$ and $g$ have the same degree. Show that $D_+(f + g) \subseteq D_+(f) \cup D_+(g)$, and give an example where the two sides are different.
:::

::: exercise exr:prj-empty {level=2}
Show that $\operatorname{Proj} S_\bullet$ is empty if and only if every element of $S_+$ is nilpotent. Give an example in which $\operatorname{Proj} S_\bullet$ is empty and no power of the ideal $S_+$ is $0$.
:::

::: exercise exr:prj-p112 {level=2}
Let $k$ be algebraically closed. Show that $\mathbb{P}_k(1, 1, 2)$ has exactly one closed point $q$ at which the vector space $\mathfrak{m}_q/\mathfrak{m}_q^2$ has a dimension larger than $2$. Does the characteristic matter?
:::

::: exercise exr:prj-saturate {level=2}
Find the saturation of $I = (x^2y, xy^2)$ in $k[x, y]$. From which degree on do $I$ and $I^{\mathrm{sat}}$ agree? Which subscheme of $\mathbb{P}^1_k$ do they define?
:::

::: exercise exr:prj-product {level=2}
Let $X$ and $Y$ be projective over $S$. Show that $X \times_S Y$ is projective over $S$. Then let $S = \operatorname{Spec} k$, $X = V_+(x_0x_1) \subset \mathbb{P}^1_k$ and $Y = \mathbb{P}^1_k$, and find equations for the image of $X \times Y$ in $\mathbb{P}^3_k$.
:::

::: exercise exr:prj-segre-product {level=3}
Let $S_\bullet$ and $T_\bullet$ be graded $A$-algebras with $S_0 = T_0 = A$ that are generated over $A$ by elements of degree $1$, finitely or infinitely many. Let $R_\bullet = \bigoplus_n S_n \otimes_A T_n$. Show that $\operatorname{Proj} R_\bullet \cong \operatorname{Proj} S_\bullet \times_{\operatorname{Spec} A} \operatorname{Proj} T_\bullet$.
:::

::: exercise exr:prj-graph {level=3}
Let $X$ and $Y$ be projective over a field $k$. Show that every $k$-morphism $u : X \to Y$ is projective. What do you use about $Y$?
:::

::: exercise exr:prj-p23 {level=3}
Show that $\mathbb{P}_A(2, 3) \cong \mathbb{P}^1_A$ for each ring $A$. The ring $A[x, y]$ with the degrees $2$ and $3$ is not generated in degree $1$. Which multiple of the degree helps?
:::

::: exercise exr:prj-finite {level=3}
Let $B$ be a finite $A$-algebra. Show that $\operatorname{Spec} B$ is projective over $A$. Then prove it again without @prop:prj-quasi-proper: find a homogeneous ideal $I$ such that $\operatorname{Proj} A[x_0, \dots, x_r]/I$ is $\operatorname{Spec} B$, and show that there are no points with $x_0 = 0$.
:::

::: exercise exr:prj-principal {level=3}
Let $f$ be an element of a ring $A$ that is not a zero divisor. Show that the blow-up of $\operatorname{Spec} A$ in $(f)$ is an isomorphism. What is the blow-up of $\operatorname{Spec} k[x, y]/(xy)$ in $(x)$?
:::

::: exercise exr:prj-hilbert {level=3}
Let $k$ be a field and $S_\bullet = k[x, y]$. For a closed subscheme $Z$ of $\mathbb{P}^1_k$ defined by $I$, let $P_Z$ be the Hilbert polynomial of $S_\bullet/I$ (@thm:hsam-hilbert).

1. Show that $P_Z$ depends only on $Z$.
2. Let $d \ge 1$. Show that $F \mapsto \operatorname{Proj} S_\bullet/(F)$ is a bijection from the nonzero forms of degree $d$, up to a factor in $k^\times$, to the closed subschemes $Z$ with $P_Z = d$.
:::

::: exercise exr:prj-chow {level=4 source=grothendieck1961a}
Let $S$ be a Noetherian scheme, and let $X$ be an integral scheme that is separated and of finite type over $S$. Show that there are an integral scheme $X'$ that is quasi-projective over $S$, a projective surjective $S$-morphism $\pi : X' \to X$ and a nonempty open $U \subseteq X$ with $\pi^{-1}(U) \cong U$. Show that $X'$ is projective over $S$ if $X$ is proper over $S$.
:::

::: exercise exr:prj-compute {level=2 compute=true}
Let $C \subset \mathbb{P}^3$ over $\mathbb{F}_p$ be the twisted cubic with the ideal $I = (x_0x_2 - x_1^2, \ x_1x_3 - x_2^2, \ x_0x_3 - x_1x_2)$. Project $C$ from the points $(1 : 0 : 0 : 0)$, $(0 : 1 : 0 : 0)$ and $(1 : 0 : 0 : 1)$ to $\mathbb{P}^2$, with the coordinates $(x_1 : x_2 : x_3)$, $(x_0 : x_2 : x_3)$ and $(x_1 : x_2 : x_0 - x_3)$. For $p = 7$ and $p = 101$ find the forms of degree at most $3$ on $\mathbb{P}^2$ that are $0$ on the image, by linear algebra over $\mathbb{F}_p$. Here a form is $0$ on the image if its pullback along $(s : t) \mapsto (s^3 : s^2t : st^2 : t^3)$ is $0$ as a polynomial in $s$ and $t$. Zeros at the points over $\mathbb{F}_p$ are not enough. Compare the zeros in $\mathbb{P}^2(\mathbb{F}_p)$ with the images of the points of $C(\mathbb{F}_p)$.
:::

::: exercise exr:prj-lean {level=2 lean=true}
Show in Lean that a closed immersion followed by a proper morphism is proper. Deduce that a closed subscheme of $\operatorname{Proj} S_\bullet$ is proper over $\operatorname{Spec} S_0$ if $S_\bullet$ is a finitely generated algebra over $S_0$.
:::

::: lean exr:prj-lean
:::

## Talk about it

1. A friend says that $\operatorname{Proj}$ is $\operatorname{Spec}$ of the homogeneous ideals. What is right, and what is lost with the irrelevant ideal?
2. The ideals $(x)$ and $(x^2, xy)$ are different and give one point. Is this a fault of the language, or does it help?
3. Which would you rather use to show that a morphism is proper: an embedding in $\mathbb{P}^n_S$ or the valuative criterion? Find a case for each.

Project: choose a surface $uy = x^m$ and find ideals of $k[x, y]$ whose blow-up has this surface as a piece. Then blow up its singular point, and continue until all pieces are planes.
