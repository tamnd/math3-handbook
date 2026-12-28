---
title: Which divisors are ample
---

## The criterion

An ample divisor $H$ has $H^2 > 0$ and $H \cdot C > 0$ for each curve $C$ (@cor:rrsf-positive). These numbers decide. For the proof we need a lemma on finite morphisms.

::: lemma lem:rrsf-finite-fibres (Finite fibres) {lean="none: Mathlib has no coherence of direct images"}
Let $X$ be a projective scheme over $k$, $Y$ a separated scheme of finite type over $k$ and $\varphi : X \to Y$ a $k$-morphism. If the fibre over each closed point of $Y$ is a finite set, then $\varphi$ is finite.
:::

::: proof
The proof of @lem:rrcv-finite uses that $X$ is projective, that $Y$ is separated of finite type, and that each fibre over a closed point is a finite set of closed points. We repeat its steps. The morphism is proper, so $\varphi_\ast\mathcal{O}_X$ is coherent, and it is enough that $\varphi$ is affine. Let $y$ be a closed point and $S = \varphi^{-1}(y)$. By @thm:sfin-serre some form on the projective space of $X$ has no zero on $S$, so $S$ lies in an affine open set $U \subseteq X$. The set $\varphi(X \setminus U)$ is closed and does not contain $y$. Let $V$ be an affine open neighbourhood of $y$ that does not meet it. Then $\varphi^{-1}(V) = U \times_Y V$ is closed in $U \times_k V$, so it is affine. The sets $V$ cover $Y$.
:::

The next statement is the **Nakai-Moishezon criterion** for surfaces.

::: theorem thm:rrsf-nakai-moishezon (Nakai and Moishezon) {lean="none: Mathlib has no intersection pairing on a surface"}
An invertible sheaf $\mathcal{L}$ on a surface $X$ is ample if and only if $\mathcal{L}^2 > 0$ and $\mathcal{L} \cdot \mathcal{O}_X(C) > 0$ for each curve $C$ on $X$. Here $\mathcal{L}^2$ is the number $\mathcal{L} \cdot \mathcal{L}$.
:::

::: proof
Only one direction is left. Let the numbers be positive.

*A divisor.* Let $H$ be ample, and take $H$ effective and not $0$. It is a sum of curves, so $\mathcal{L} \cdot \mathcal{O}_X(H) > 0$. By @cor:rrsf-effective some power $\mathcal{L}^m$ with $m \geq 1$ is $\mathcal{O}_X(D)$ with an effective divisor $D \neq 0$. By @lem:lbd-ample-rules we may replace $\mathcal{L}$ by $\mathcal{L}^m$, so let $\mathcal{L} = \mathcal{O}_X(D)$.

*On the divisor.* The degree of $\mathcal{L}$ on each component $C$ of $D$ is $\mathcal{L} \cdot \mathcal{O}_X(C) > 0$. By @prop:rrcv-ample $\mathcal{L}|_D$ is ample, also if $D$ is reducible or nonreduced.

*Sections lift.* For $n \geq 1$ we have the exact sequence
$$ 0 \to \mathcal{L}^{n-1} \to \mathcal{L}^n \to \mathcal{L}^n|_D \to 0 . $$ {#eq:rrsf-restrict}
By @thm:sfin-ample $H^1(D, \mathcal{L}^n|_D) = 0$ for all large $n$. So $H^1(\mathcal{L}^{n-1}) \to H^1(\mathcal{L}^n)$ is surjective for large $n$, and the numbers $h^1(\mathcal{L}^n)$ do not grow. From some $n$ on they are constant, and then these surjective maps are bijective. So $H^0(X, \mathcal{L}^n) \to H^0(D, \mathcal{L}^n|_D)$ is surjective for all large $n$.

*Sections generate.* Let $n$ also be so large that $\mathcal{L}^n|_D$ is globally generated. At a point of $D$ some section of $\mathcal{L}^n|_D$ is not zero, and it lifts to a section of $\mathcal{L}^n$. At a point outside $D$ the section with the divisor $nD$ is not zero. So $\mathcal{L}^n$ is globally generated.

*A finite morphism.* By @thm:lbd-maps there is a $k$-morphism $\varphi : X \to \mathbb{P}^N_k$ with $\varphi^\ast\mathcal{O}(1) \cong \mathcal{L}^n$. If the fibre over a closed point were infinite, it would contain a curve $C$. The restriction of $\mathcal{L}^n$ to $C$ would be a pullback from a point, hence of degree $0$. But the degree is $n\,\mathcal{L} \cdot \mathcal{O}_X(C) > 0$. So $\varphi$ is finite by the lemma, and $\mathcal{L}^n$ is ample by @prop:sfin-ample-finite. Then $\mathcal{L}$ is ample.
:::

::: corollary cor:rrsf-ample-numerical (Ampleness is numerical) {lean="none: Mathlib has no intersection pairing on a surface"}
Let $D \equiv D'$. If $D$ is ample, then $D'$ is ample.
:::

::: proof
The numbers $D^2$ and $D \cdot C$ in @thm:rrsf-nakai-moishezon depend only on the class of $D$ in $\operatorname{Num} X$.
:::

So the ample classes are a subset of $\operatorname{Num} X$. By the criterion a sum of ample divisors is ample: $(D + D') \cdot C > 0$, and $D \cdot D' > 0$ because a multiple of $D'$ is effective. In $\operatorname{Num} X \otimes \mathbb{R}$ they span the *ample cone*.

## Two ample cones

The criterion gives the ample cones of two surfaces, which @fig:rrsf-ample shows.

::: example ex:rrsf-ample-cones (Quadric and plane with one point blown up)

1. On the quadric let $C$ be a curve of type $(c, d)$. Some fibre $F$ and some fibre $G$ do not contain $C$, so $d = C \cdot F \geq 0$ and $c = C \cdot G \geq 0$. They are not both $0$, since $\mathcal{O}(1, 1)$ is ample. So $\mathcal{O}(a, b)$ is ample if and only if $a, b > 0$. These conditions are necessary by $b = \mathcal{O}(a, b) \cdot F$ and $a = \mathcal{O}(a, b) \cdot G$. If they hold, then $2ab > 0$ and $ad + bc > 0$.
2. On $X_1$, the plane with the point $P$ blown up, let $F = L - E$. The strict transforms of the lines through $P$ are the curves in this class, and one goes through each point of $X_1$. We have $F^2 = 0$ and $F \cdot E = 1$. The divisor $D = aL - bE$ is ample if and only if $a > b > 0$. The conditions are necessary, since $D \cdot E = b$ and $D \cdot F = a - b$. Let them hold. Then $D^2 = a^2 - b^2 > 0$. A curve $C \neq E$ in the class $cL - dE$ has $d = C \cdot E \geq 0$, and $c - d = C \cdot F \geq 0$ because some curve of the class $F$ does not contain $C$. If $c = 0$, then $d = 0$ and $C \sim 0$, which is impossible for a curve. So $c > 0$, and $D \cdot C = ac - bd \geq (a - b)c > 0$.
:::

::: figure fig:rrsf-ample {fig=g14-rrsf-ample width=0.95}
The ample cones (shaded) of the quadric and of the plane with one point blown up. The dashed lines are the cone $D^2 = 0$. On the quadric the ample cone is one half of $D^2 > 0$. On $X_1$ the curve $E$ cuts off a part.
:::

## The square is needed

In the examples $\mathcal{L} \cdot C > 0$ for all curves $C$ already implies $\mathcal{L}^2 > 0$. This is not so in general.

::: example ex:rrsf-mumford (Mumford's example)
Let $C$ be a smooth projective curve of genus $g \geq 2$ over $\mathbb{C}$. There is a locally free sheaf $\mathcal{E}$ of rank $2$ and degree $0$ on $C$ all of whose symmetric powers are stable. On the surface $X = \mathbb{P}(\mathcal{E})$ the sheaf $\mathcal{L} = \mathcal{O}(1)$ has a positive degree on each curve, and it is not ample. We state this without a proof. It is Theorem 2.3 with Example 2.5 of [@liuouyang2020], where the example is given as one of Mumford's and quoted from Chapter I, Section 10 of [@hartshorne1970].

The square is $\mathcal{L}^2 = \deg\mathcal{E} = 0$ by @prop:rrsf-ruled, so the criterion agrees. No multiple of $\mathcal{L}$ is effective: if $m\mathcal{L}$ were the class of a sum of curves, then $m\mathcal{L}^2 > 0$.
:::

::: check chk:rrsf-nakai-moishezon

1. Let $X$ be a surface with $\operatorname{Num} X \cong \mathbb{Z}$. Show that each divisor $D$ with $D \cdot C > 0$ for one curve $C$ is ample.
2. On $X_1$ take $\mathcal{L} = \mathcal{O}(L)$. Which condition of the criterion fails, and what does the morphism of $\mathcal{L}$ do?
3. Where does the proof use $\mathcal{L}^2 > 0$?
:::
