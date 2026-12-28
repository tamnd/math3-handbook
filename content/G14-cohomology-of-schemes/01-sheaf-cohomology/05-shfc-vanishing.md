---
title: The vanishing theorem of Grothendieck
---

In which degrees can the cohomology of a sheaf be nonzero? This section gives a bound that uses only the space. On a Noetherian space of dimension $n$ every sheaf of abelian groups has $H^i = 0$ for $i > n$.

## A line, first

Before the proof you can see the theorem on a line, together with a sheaf that reaches the bound.

::: example ex:shfc-sharp (The bound is reached)
Let $X$ be an irreducible space of dimension $1$ with two different closed points $0$ and $1$, such as the affine line over a field. Let $Y = \{0, 1\}$, let $i : Y \to X$ be its inclusion, and let $j : U \to X$ be the inclusion of $U = X \setminus Y$. By @eq:shfc-open-closed there is the exact sequence
$$ 0 \to j_!\underline{\mathbb{Z}}_U \to \underline{\mathbb{Z}} \to i_\ast\underline{\mathbb{Z}}_Y \to 0 . $$ {#eq:shfc-sharp}
All nonempty open subsets of $X$ are connected, so $\underline{\mathbb{Z}}$ has the sections $\mathbb{Z}$ on each of them, and it is flasque. The sheaf $i_\ast\underline{\mathbb{Z}}_Y$ is a sum of two skyscraper sheaves, and it is flasque too. So @eq:shfc-sharp is a flasque resolution of $j_!\underline{\mathbb{Z}}_U$, and it ends in degree $1$. Its global sections are $\mathbb{Z} \to \mathbb{Z}^2$, $n \mapsto (n, n)$. We get
$$ H^0(X, j_!\underline{\mathbb{Z}}_U) = 0 , \qquad H^1(X, j_!\underline{\mathbb{Z}}_U) = \mathbb{Z}^2/\mathbb{Z} \cong \mathbb{Z} , \qquad H^i(X, j_!\underline{\mathbb{Z}}_U) = 0 \ \text{ for } i \geq 2 . $$
So a space of dimension $1$ can have a nonzero $H^1$. It is the missing dimension of Section 1.1 again, now for locally constant functions.
:::

## The theorem

Recall that the [[krull-dimension|dimension]] of a space is the largest $n$ for which there is a chain $Z_0 \subsetneq Z_1 \subsetneq \cdots \subsetneq Z_n$ of [[irreducible-space|irreducible]] closed subsets. The empty space has the dimension $-\infty$.

::: theorem thm:shfc-vanishing (Grothendieck's vanishing theorem) {lean="none: Mathlib has no vanishing theorem for the cohomology of sheaves on Noetherian spaces"}
Let $X$ be a Noetherian topological space of finite dimension $n$, or the empty space with $n = -\infty$. Then $H^i(X, \mathcal{F}) = 0$ for every sheaf $\mathcal{F}$ of abelian groups on $X$ and every $i > n$ with $i \geq 0$.
:::

This is **Grothendieck's vanishing theorem** [@grothendieck1957]. The proof has four steps, and @fig:shfc-induction shows them.

1. Cut $X$ into its irreducible components, one at a time. This leaves the case of an irreducible space.
2. Write $\mathcal{F}$ as a union of subsheaves with finitely many generators, and add the generators one at a time. This leaves the sheaves with one generator.
3. Such a sheaf is a quotient of $j_!\underline{\mathbb{Z}}_V$. This leaves the subsheaves $\mathcal{R}$ of the constant sheaf $\underline{\mathbb{Z}}$.
4. On a nonempty open set $V$ the sheaf $\mathcal{R}$ is $d\underline{\mathbb{Z}}_V$ for one integer $d > 0$. Outside $V$ the dimension is smaller, and induction applies.

::: figure fig:shfc-induction {fig=g14-shfc-induction width=0.95}
The four steps of the proof. The first three steps make the space and the sheaf simpler, and each of them uses the tool that is written below its arrow. The last step goes back to the theorem for a closed subset $Y$ of smaller dimension.
:::

::: proof
We use induction on $n$. The empty space has only the sheaf $0$. Let $n \geq 0$, let $X$ have the dimension $n$, and assume the theorem for all Noetherian spaces of dimension less than $n$, the empty space included. We often use this remark. Let $Y \subseteq X$ be closed with the inclusion $i : Y \to X$, and let $\mathcal{G}$ have the stalk $0$ at all points outside $Y$. Then $\mathcal{G} = i_\ast(\mathcal{G}|_Y)$ by @eq:shfc-open-closed. So $H^i(X, \mathcal{G}) = H^i(Y, \mathcal{G}|_Y)$ by @prop:drvf-closed. The space $Y$ is Noetherian, and $\dim Y \leq \dim X$.

*Step 1: irreducible spaces are enough.* Assume the theorem for irreducible spaces of dimension $n$. A Noetherian space has finitely many [[irreducible-component|irreducible components]] (@thm:prsp-components), and we use induction on their number $r$. For $r = 1$ nothing is to prove. Let $r > 1$, let $Z$ be one component, $W$ the union of the other ones, and $U = X \setminus Z$ with the inclusion $j$. In the sequence
$$ 0 \to j_!(\mathcal{F}|_U) \to \mathcal{F} \to i_\ast(\mathcal{F}|_Z) \to 0 $$
the right sheaf has the cohomology of $\mathcal{F}|_Z$ on the irreducible space $Z$. The left sheaf has the stalk $0$ outside $U$, so also outside the closed set $W \supseteq U$. It has the cohomology of a sheaf on $W$, which has $r - 1$ components. The dimensions of $Z$ and $W$ are at most $n$. So for $i > n$ both outer sheaves have $H^i = 0$, and the middle one too.

*Step 2: one generator is enough.* Let $X$ be irreducible. For a finite set $A$ of pairs $(V, s)$, with $V$ open and $s \in \mathcal{F}(V)$, let $\mathcal{F}_A \subseteq \mathcal{F}$ be the image of $\bigoplus_{(V, s) \in A} j_!\underline{\mathbb{Z}}_V \to \mathcal{F}$. The finite sets $A$ form a filtered system, and $\mathcal{F} = \operatorname{colim} \mathcal{F}_A$. By @thm:shfc-colimit it is enough to show $H^i(X, \mathcal{F}_A) = 0$. Add the pairs of $A$ one by one. This gives a filtration of $\mathcal{F}_A$ in which each layer is a quotient of one sheaf $j_!\underline{\mathbb{Z}}_V$. By @lem:shfc-filtration it is enough to treat these layers.

*Step 3: subsheaves of $\underline{\mathbb{Z}}$ are enough.* Let $0 \to \mathcal{R} \to j_!\underline{\mathbb{Z}}_V \to \mathcal{F} \to 0$ be exact. The group $H^i(X, \mathcal{F})$ stands between $H^i(X, j_!\underline{\mathbb{Z}}_V)$ and $H^{i+1}(X, \mathcal{R})$. Both sheaves are subsheaves of the constant sheaf $\underline{\mathbb{Z}}$. So we need this claim: *for each subsheaf $\mathcal{R} \subseteq \underline{\mathbb{Z}}$ on the irreducible space $X$ and each $i > n$ we have $H^i(X, \mathcal{R}) = 0$.*

*Step 4: a subsheaf of $\underline{\mathbb{Z}}$.* The claim is true for $\mathcal{R} = 0$. Otherwise some stalk $\mathcal{R}_x \subseteq \mathbb{Z}$ is not $0$. Let $d$ be the least positive integer that lies in any stalk of $\mathcal{R}$, say $d \in \mathcal{R}_x$. Then there is an open set $V$ around $x$ such that the constant section $d$ lies in $\mathcal{R}(V)$. For $y \in V$ the stalk $\mathcal{R}_y$ is a subgroup $d'\mathbb{Z}$ that contains $d$. So $0 < d' \leq d$, and $d' = d$ since $d$ is the least. Hence $\mathcal{R}|_V = d\,\underline{\mathbb{Z}}_V \cong \underline{\mathbb{Z}}_V$.

Let $Y = X \setminus V$ and $j : V \to X$. Then $Y$ is a closed subset with $Y \neq X$. A chain of irreducible closed subsets of $Y$ becomes longer when we add $X$ at its end. So $\dim Y \leq n - 1$, and for $n = 0$ the set $Y$ is empty. There are two exact sequences:
$$ 0 \to j_!\underline{\mathbb{Z}}_V \xrightarrow{\ d\ } \mathcal{R} \to \mathcal{Q} \to 0 , \qquad 0 \to j_!\underline{\mathbb{Z}}_V \to \underline{\mathbb{Z}} \to i_\ast\underline{\mathbb{Z}}_Y \to 0 . $$ {#eq:shfc-two-vanishing}
The sheaf $\mathcal{Q}$ has the stalk $0$ at the points of $V$, so $H^i(X, \mathcal{Q}) = H^i(Y, \mathcal{Q}|_Y) = 0$ for $i > n - 1$, by induction. In the second sequence $\underline{\mathbb{Z}}$ is flasque, since $X$ is irreducible (@exr:drvf-irreducible). Let $i > n$. If $i \geq 2$, dimension shifting gives $H^i(X, j_!\underline{\mathbb{Z}}_V) \cong H^{i-1}(Y, \underline{\mathbb{Z}})$, and this is $0$ since $i - 1 > n - 1$. If $i = 1$, then $n = 0$ and $Y = \varnothing$, and $j_!\underline{\mathbb{Z}}_V = \underline{\mathbb{Z}}$ has no $H^1$. So in the first sequence both outer sheaves have $H^i = 0$. Hence $H^i(X, \mathcal{R}) = 0$.
:::

## What the bound says

The theorem holds for the topology of a scheme, where closed sets are few. On a [[noetherian-space|Noetherian]] scheme of dimension $n$ it gives $H^i(X, \mathcal{F}) = 0$ for $i > n$, for every $\mathcal{O}_X$-module and every sheaf of abelian groups. A smooth projective variety of dimension $n$ over $\mathbb{C}$ is also a compact manifold of real dimension $2n$, and there the constant sheaf has cohomology up to degree $2n$. The topology of the scheme does not see it: on an irreducible scheme $\underline{\mathbb{Z}}$ is flasque.

More is true for a sheaf with small support. If the stalks of $\mathcal{F}$ are $0$ outside a closed subset $Y$, then $H^i(X, \mathcal{F}) = 0$ for $i > \dim Y$. We used this for $\mathcal{Q}$.

In the top degree the theorem makes the functor right exact. If $\mathcal{G} \to \mathcal{H}$ is onto with the kernel $\mathcal{F}$, then $H^{n+1}(X, \mathcal{F}) = 0$. So $H^n(X, \mathcal{G}) \to H^n(X, \mathcal{H})$ is onto.

::: example ex:shfc-top-degree (Twists on a line)
In @eq:shfc-points the sheaf on the right lives on finitely many closed points, which have the dimension $0$. So $H^1(X, \mathcal{O}(d)|_Z) = 0$, and for every $e$ the map $H^1(\mathbb{P}^1_k, \mathcal{O}(e - 1)) \to H^1(\mathbb{P}^1_k, \mathcal{O}(e))$ is onto. As $e$ grows, the space $H^1(\mathbb{P}^1_k, \mathcal{O}(e))$ can only become smaller. In all degrees $i \geq 2$ the line has no cohomology at all.
:::

::: check chk:shfc-vanishing

1. Let $X$ be a Noetherian space of dimension $0$. Show directly, without the theorem, that $H^i(X, \mathcal{F}) = 0$ for $i > 0$.
2. On the line $X = \mathbb{A}^1_{\mathbb{Q}}$ let $\mathcal{R} \subseteq \underline{\mathbb{Z}}$ be the subsheaf of the sections whose value is even at the point $0$ and divisible by $3$ at the point $1$. What are $d$, $V$ and $Y$ in step 4? Can $V$ be larger?
3. Why does step 3 need the degree $i + 1$, and why is this no problem?
4. In @ex:shfc-sharp replace the two points by $r \geq 1$ points. Compute $H^1$.
:::
