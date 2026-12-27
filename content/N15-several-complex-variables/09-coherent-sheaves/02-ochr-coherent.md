---
title: Sheaves of modules
---

A [[sheaf]] and its [[stalk|stalks]] are defined in F6 (@def:shv-sheaf, @def:shv-stalk). Let $X$ be a topological space and $\mathcal{A}$ a sheaf of commutative rings on $X$. In most cases $X$ is a complex manifold and $\mathcal{A} = \mathcal{O}_X$. We state the definitions for a general $\mathcal{A}$, because we need them for smooth functions and for complex spaces too.

A *sheaf of $\mathcal{A}$-modules* is a sheaf $\mathcal{F}$ of abelian groups such that each $\mathcal{F}(U)$ is a module over $\mathcal{A}(U)$, and the restrictions respect the products. Then the stalk $\mathcal{F}_x$ is a module over the ring $\mathcal{A}_x$. A homomorphism $\mathcal{F} \to \mathcal{G}$ is a morphism of sheaves that is linear over $\mathcal{A}(U)$ on each $U$. Its kernel, image and cokernel are sheaves of $\mathcal{A}$-modules. A sequence of sheaves is exact exactly if it is exact on each stalk (@thm:shv-abelian). The sum of $p$ copies of $\mathcal{A}$ is $\mathcal{A}^p$, with the sections $e_1, \dots, e_p$, and $\mathcal{A}_U$ is the restriction of $\mathcal{A}$ to an open set $U$.

*What "generate" means.* Sections $s_1, \dots, s_p \in \mathcal{F}(U)$ *generate* $\mathcal{F}$ on $U$ if for each $x \in U$ their germs generate the module $\mathcal{F}_x$ over $\mathcal{A}_x$. In other words, the homomorphism $\mathcal{A}_U^p \to \mathcal{F}|_U$ with $e_i \mapsto s_i$ is onto as a morphism of sheaves. So each section $s$ of $\mathcal{F}$ over an open set $V \subseteq U$ is a combination $\sum_i a_is_i$ near each point of $V$. It need not be such a combination on all of $V$: a morphism that is onto need not be onto on the sections over $V$. The exponential sequence is an example (@prop:shv-exponential).

::: definition def:ochr-relations (Finite type and relations) {lean="none: rests on def:shv-sheaf"}
Let $\mathcal{F}$ be a sheaf of $\mathcal{A}$-modules on $X$.

1. $\mathcal{F}$ is *of finite type* if each point of $X$ has an open neighborhood $U$ and finitely many sections in $\mathcal{F}(U)$ that generate $\mathcal{F}$ on $U$.
2. Let $s_1, \dots, s_p \in \mathcal{F}(U)$. The **sheaf of relations** $\mathcal{R}(s_1, \dots, s_p)$ is the subsheaf of $\mathcal{A}_U^p$ with
$$ \mathcal{R}(s_1, \dots, s_p)(V) = \Bigl\{ (a_1, \dots, a_p) \in \mathcal{A}(V)^p : \sum_i a_is_i = 0 \text{ in } \mathcal{F}(V) \Bigr\} $$ {#eq:ochr-relations}
for open $V \subseteq U$.
:::

The sheaf of relations is the kernel of the homomorphism $\mathcal{A}_U^p \to \mathcal{F}|_U$, $e_i \mapsto s_i$. So its stalk at $x$ is the module of the relations between the germs of the $s_i$ at $x$.

::: definition def:ochr-coherent (Coherent sheaf) {lean="none: rests on def:ochr-relations"}
A sheaf $\mathcal{F}$ of $\mathcal{A}$-modules is *coherent* if it has two properties.

1. $\mathcal{F}$ is of finite type.
2. For each open set $U \subseteq X$ and for finitely many sections $s_1, \dots, s_p \in \mathcal{F}(U)$ the sheaf $\mathcal{R}(s_1, \dots, s_p)$ on $U$ is of finite type.

A **coherent analytic sheaf** on a complex manifold $X$ is a coherent sheaf of $\mathcal{O}_X$-modules.
:::

Both properties are local. If each point of $X$ has an open neighborhood on which $\mathcal{F}$ is coherent, then $\mathcal{F}$ is coherent.

Let $\mathcal{F}$ be coherent and $a \in X$. Near $a$ there are generators $s_1, \dots, s_p$ of $\mathcal{F}$, and near $a$ there are generators $m_1, \dots, m_q$ of the sheaf of their relations. So on some open neighborhood $U$ of $a$ we have an exact sequence

$$ \mathcal{A}_U^q \xrightarrow{\ M\ } \mathcal{A}_U^p \longrightarrow \mathcal{F}|_U \longrightarrow 0 . $$ {#eq:ochr-presentation}

Here $M$ is a matrix with entries in $\mathcal{A}(U)$ and the columns $m_1, \dots, m_q$. So near each point a coherent sheaf is the cokernel of a matrix. By @cor:ochr-calculus the converse holds for $\mathcal{A} = \mathcal{O}$.

The first property alone has a strong consequence. Finitely many germs at one point control the sheaf in a neighborhood.

::: lemma lem:ochr-near (Generators at a point generate near it) {lean="none: rests on def:ochr-relations"}
Let $\mathcal{F}$ be a sheaf of $\mathcal{A}$-modules and $a \in X$.

1. Let $\mathcal{F}$ be of finite type, and let $s_1, \dots, s_p$ be sections of $\mathcal{F}$ near $a$ whose germs generate $\mathcal{F}_a$. Then $s_1, \dots, s_p$ generate $\mathcal{F}$ on a neighborhood of $a$.
2. Let $\mathcal{F}$ be of finite type with $\mathcal{F}_a = 0$. Then $\mathcal{F} = 0$ near $a$.
3. Let $\mathcal{G}$ and $\mathcal{H}$ be subsheaves of $\mathcal{F}$, and let $\mathcal{G}$ be of finite type. If $\mathcal{G}_a \subseteq \mathcal{H}_a$, then $\mathcal{G} \subseteq \mathcal{H}$ near $a$. So if both are of finite type and $\mathcal{G}_a = \mathcal{H}_a$, then $\mathcal{G} = \mathcal{H}$ near $a$.
:::

::: proof
1. Let $t_1, \dots, t_m$ generate $\mathcal{F}$ on a neighborhood of $a$. At $a$ we have $t_j = \sum_i a_{ji}s_i$ with germs $a_{ji} \in \mathcal{A}_a$. These are finitely many equations between germs. So the $a_{ji}$ are sections near $a$, and all the equations hold on one neighborhood $U$ of $a$. At $x \in U$ the germs of the $s_i$ generate the germs of the $t_j$, and so $\mathcal{F}_x$.
2. This is part 1 with $p = 0$.
3. Let $t_1, \dots, t_m$ generate $\mathcal{G}$ near $a$. Their germs at $a$ are in $\mathcal{H}_a$, so the $t_j$ are sections of $\mathcal{H}$ on a neighborhood of $a$. There $\mathcal{G}_x \subseteq \mathcal{H}_x$ for each $x$. For the last statement use both inclusions.
:::

Three examples show what can fail.

::: example ex:ochr-not-coherent (Three sheaves that are not coherent)
1. *Not of finite type.* For open $U \subseteq \mathbb{C}$ let $\mathcal{F}(U)$ be the set of all $f \in \mathcal{O}(U)$ that are $0$ near $0$ if $0 \in U$. This is a subsheaf of $\mathcal{O}$ with $\mathcal{F}_0 = 0$ and $\mathcal{F}_x = \mathcal{O}_x$ for $x \ne 0$. If $\mathcal{F}$ were of finite type, then $\mathcal{F} = 0$ near $0$ by part 2 of @lem:ochr-near. But $\mathcal{F}_x \ne 0$ for $x \ne 0$.
2. *Of finite type, with bad relations.* Let $\mathcal{G} = \mathcal{O}/\mathcal{F}$ with the sheaf $\mathcal{F}$ of part 1. The class $s$ of $1$ generates $\mathcal{G}$. The relations of $s$ are the functions $h$ with $hs = 0$, so $\mathcal{R}(s) = \mathcal{F}$. This is not of finite type. So the second property in @def:ochr-coherent does not follow from the first one. The stalk $\mathcal{G}_0$ is $\mathcal{O}_0$, and all other stalks are $0$.
3. *Smooth functions.* Let $\mathcal{E}$ be the sheaf of the smooth functions on $\mathbb{R}$, as a sheaf of modules over itself. It is generated by $1$. Let $\varphi$ be the function of @ex:ochr-smooth. If $\mathcal{R}(\varphi)$ were of finite type, its stalk $J$ at $0$ would be finitely generated. So $\mathcal{E}$ is not coherent.
:::

In the first example the point $0$ does not see what happens around it. A section near $0$ with the germ $0$ is $0$ on a whole disc, however small, and the sheaf is not $0$ there. For a coherent sheaf such a jump cannot occur.

::: check chk:ochr-coherent
1. Let $\mathcal{F}$ be the sheaf of part 1 of @ex:ochr-not-coherent. The empty list generates $\mathcal{F}_0$. Does it generate $\mathcal{F}$ near $0$? Why does this not contradict part 1 of @lem:ochr-near?
2. Let $\mathcal{G} = \mathcal{O}/z\mathcal{O}$ on $\mathbb{C}$. Find its stalks, a generator $s$ and the sheaf $\mathcal{R}(s)$.
:::
