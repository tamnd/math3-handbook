---
title: Exercises
---

As always in this book, $k$ is an algebraically closed field.

::: exercise exr:mrat-conic {level=1}
Show that $[s : t] \mapsto [s^2 : st : t^2]$ is an isomorphism from $\mathbb{P}^1$ to the conic $xz = y^2$ in $\mathbb{P}^2$, in every characteristic. Write the inverse with two formulas. Does one of them define the inverse on the whole conic?
:::

::: exercise exr:mrat-cusp-domain {level=1}
Let $Y = V(y^2 - x^3) \subseteq \mathbb{A}^2$. Find the domain of definition of the rational function $y/x$ on $Y$. Is $(y/x)^2$ defined at more points?
:::

::: exercise exr:mrat-segre-image {level=1}
Let $\sigma$ be the Segre embedding of $\mathbb{P}^1 \times \mathbb{P}^1$ into $\mathbb{P}^3$ with the image $xw = yz$. Find the equations of the images of $\{ [1 : 2] \} \times \mathbb{P}^1$, of $\mathbb{P}^1 \times \{ [1 : 2] \}$, and of the diagonal. Which of them are lines?
:::

::: exercise exr:mrat-node-inverse {level=1}
The map $\varphi(t) = (t^2 - 1, t^3 - t)$ goes from $\mathbb{A}^1$ to the nodal cubic $C = V(y^2 - x^3 - x^2)$. Find a rational map $C \dashrightarrow \mathbb{A}^1$ that is inverse to $\varphi$. Let $\operatorname{char} k \ne 2$. Show that this inverse is not defined at $(0, 0)$.
:::

::: exercise exr:mrat-line-minus-point {level=2}
Prove that $\mathbb{A}^1 \setminus \{ 0 \}$ is affine and not isomorphic to $\mathbb{A}^1$. Then find all isomorphisms from $\mathbb{A}^1 \setminus \{ 0 \}$ to itself.
:::

::: exercise exr:mrat-line-to-affine {level=2}
Do not use @thm:mrat-complete in this exercise.

1. Prove that every regular function on $\mathbb{P}^1$ is constant. Use its restrictions to the two standard affine pieces.
2. Conclude that every morphism from $\mathbb{P}^1$ to an affine variety is constant.
3. Prove that every morphism from $\mathbb{P}^n$ to an affine variety is constant.
:::

::: exercise exr:mrat-graph {level=2}
Prove @prop:mrat-graph.
:::

::: exercise exr:mrat-cremona-line {level=2}
Let $\kappa$ be the quadratic Cremona transformation, and let $L$ be the line $ax + by + cz = 0$ in $\mathbb{P}^2$. Find the image of $L \cap \operatorname{dom} \kappa$ and its closure in these cases: $abc \ne 0$; exactly one of $a, b, c$ is $0$; exactly two of them are $0$. Which lines have a line as the closure of their image?
:::

::: exercise exr:mrat-complement {level=2}
Let $F$ be a nonzero form of degree $d \ge 1$ in $S = k[x_0, \dots, x_n]$, and let $X = \mathbb{P}^n \setminus V(F)$.

1. Let $n = 2$ and $F = xy - z^2$. By @eq:mrat-hyperplane-section, $\nu_2$ carries $X$ to a closed subset of $\mathbb{P}^5 \setminus H_F \cong \mathbb{A}^5$. Choose coordinates on this $\mathbb{A}^5$, write them as functions on $X$, and find the equations of the closed subset.
2. Prove that the regular functions on $X$ are the quotients $G/F^m$ with $m \ge 0$ and a form $G$ of degree $md$.
3. Let $n \ge 1$ and $F = x_0x_1$. Prove that $X$ is not isomorphic to $\mathbb{A}^n$.
:::

::: exercise exr:mrat-quadric-plane {level=3}
1. Let $F, G \in k[x, y, z]$ be forms of degrees $m, n \ge 1$. Prove that $V(F, G) \subseteq \mathbb{P}^2$ is not empty. Hint: assume that it is empty, and estimate the dimension of the part of degree $d$ of the ideal $(F, G)$ for large $d$.
2. Prove that $\mathbb{P}^1 \times \mathbb{P}^1$ and $\mathbb{P}^2$ are birational.
3. Prove that $\mathbb{P}^1 \times \mathbb{P}^1$ and $\mathbb{P}^2$ are not isomorphic.
:::

::: exercise exr:mrat-to-affine {level=3}
Prove @prop:mrat-to-affine.
:::

::: exercise exr:mrat-curve-extend {level=3}
1. Let $X \subseteq \mathbb{P}^m$ be a projective variety. Prove that every rational map $\mathbb{P}^1 \dashrightarrow X$ is a morphism, that is, its domain is $\mathbb{P}^1$.
2. Show that this is false for $\mathbb{P}^2$ in the place of $\mathbb{P}^1$, and for $\mathbb{A}^1$ in the place of $X$.
:::

::: exercise exr:mrat-pgl2 {level=3}
Prove that every isomorphism from $\mathbb{P}^1$ to itself has the form $[s : t] \mapsto [as + bt : cs + et]$ with $ae - bc \ne 0$. Do not use @exr:mrat-pgln.
:::

::: exercise exr:mrat-resultant {level=3}
Let $m, n \ge 1$. A pair of binary forms $F = \sum a_is^{m - i}t^i$ and $G = \sum b_js^{n - j}t^j$ is a point of $\mathbb{A}^{m + n + 2}$. Let $R$ be the set of the pairs that have a common zero in $\mathbb{P}^1$.

1. Prove with @thm:mrat-complete that $R$ is closed.
2. Let $\operatorname{Res}(F, G)$ be the determinant of the linear map $S_{n - 1} \times S_{m - 1} \to S_{m + n - 1}$, $(A, B) \mapsto AF + BG$, in the bases of the monomials. Prove that $R$ is the hypersurface $\operatorname{Res} = 0$, also for pairs with $a_0 = 0$ or $b_0 = 0$.
3. Compare $\operatorname{Res}$ with the resultant of two polynomials in A5 (@def:splf-resultant). What can the resultant of $F(s, 1)$ and $G(s, 1)$ miss?
:::

::: exercise exr:mrat-pgln {level=4 source=harris1992}
1. Let $\varphi : \mathbb{P}^n \dashrightarrow \mathbb{P}^m$ be a rational map. Prove that there are forms $F_0, \dots, F_m$ of one degree and without a common factor that give $\varphi$ on a nonempty open set, and that they are unique up to a common constant. Prove that $\operatorname{dom} \varphi$ is the set where they do not all vanish.
2. Prove that every isomorphism from $\mathbb{P}^n$ to itself is given by an invertible matrix, so that the group of these isomorphisms is $\mathrm{PGL}_{n + 1}(k)$.
:::

::: exercise exr:mrat-cubic-threefold {level=4 source=clemensgriffiths1972}
Let $\operatorname{char} k \ne 2$, and let $X = V(F) \subseteq \mathbb{P}^4$ be a cubic hypersurface that is *smooth*: the form $F$ of degree $3$ and its five partial derivatives have no common zero. Suppose that $X$ contains a line $L$. (Every cubic threefold contains lines.) Prove that $X$ is unirational, in the following steps.

1. Prove that $X$ is irreducible and contains no plane.
2. Choose coordinates $[s : t : y]$ with $y = (y_1, y_2, y_3)$ such that $L$ is given by $y = 0$. Show that
$$ F = a s^2 + b st + c t^2 + d s + e t + f , $$ {#eq:mrat-threefold}
where $a, b, c$ are linear forms in $y$, $d, e$ are forms of degree $2$, and $f$ is a form of degree $3$. Show that $\ell_p = as^2 + bst + ct^2$ is not the zero form in $y$ for any $p = [s : t] \in L$.
3. Let $p \in L$ and $\ell_p(y) = 0$ with $y \ne 0$. Show that a line through $p$ and a point $[u : v : y]$ meets $X$ at $p$ at least twice, and find its third common point with $X$. Construct a rational map $\mathbb{A}^4 \dashrightarrow X$ from this.
4. A plane that contains $L$ meets $X$ in $L$ and in a conic. Prove that this conic is irreducible for at least one plane.
5. Prove that the map of step 3 is dominant.
:::

::: exercise exr:mrat-quadric-f7 {level=2 compute=true}
Write a program for the maps $\pi$ and $\rho$ of @eq:mrat-segre-plane over $\mathbb{F}_7$. For each point of the plane, list the points of the quadric $xw = yz$ that $\pi$ sends to it, and its image under $\rho$. At which points do the maps fail to be a bijection? Check the numbers by hand.
:::

::: exercise exr:mrat-segre-lean {level=2 lean=true}
Prove that the Segre map of $\mathbb{P}^1 \times \mathbb{P}^1$ is injective, in coordinates over any field: if $a'_ib'_j = c\,a_ib_j$ for all $i, j \in \{ 0, 1 \}$ with $c \ne 0$ and nonzero vectors $a, a', b, b'$, then $a'$ is a nonzero multiple of $a$. Then prove it in Lean.

```lean
import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic

example {k : Type*} [Field k] {a a' b b' : Fin 2 → k} (ha' : a' ≠ 0) (hb' : b' ≠ 0)
    {c : k} (h : ∀ i j, a' i * b' j = c * (a i * b j)) :
    ∃ r : k, r ≠ 0 ∧ ∀ i, a' i = r * a i := by
  sorry
```
:::

## Talk about it

- Explain to a friend why a function without poles on $\mathbb{P}^1$ is constant, while $\mathbb{A}^1$ has many such functions. Where do you use the point at infinity?
- Discuss with your group: a morphism has a value at every point, and a rational map may miss some points. Find examples in which a second formula gives the missing value, and examples in which no formula can. How do you prove the second kind?
- Teach the main idea in your own words: why does the field of rational functions know almost everything about a variety, and what does it forget? Use the line, the circle and the cuspidal cubic.
- Project: choose a quadric with a rational point, for example the hyperboloid $x^2 + y^2 = z^2 + 1$. Write a program that lists rational points on it with @alg:mrat-param, and plot them. Show others the picture and three points that they can check by hand.
