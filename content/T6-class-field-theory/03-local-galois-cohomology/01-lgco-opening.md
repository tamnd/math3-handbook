---
title: Algebras over the p-adic numbers
---

T5 found exactly one quaternion algebra over $\mathbb{Q}_p$ that is a division algebra (@thm:lqfm-quaternion). Its class in the Brauer group has order $2$, since each quaternion algebra is isomorphic to its opposite. A10 stated without proof that $\operatorname{Br}(\mathbb{Q}_p) \cong \mathbb{Q}/\mathbb{Z}$ (in the paragraph before @eq:grco-brauer-q). So there must be many more division algebras over $\mathbb{Q}_p$. In this section we find two of degree $3$ by hand, and we ask how many there are of each degree.

## Two cyclic algebras of degree three

Let $p$ be a prime, let $K_3$ be the unramified extension of $\mathbb{Q}_p$ of degree $3$, and let $\operatorname{Frob}$ be its Frobenius, the generator of $\operatorname{Gal}(K_3/\mathbb{Q}_p)$ with $\operatorname{Frob}(x) \equiv x^p$ modulo the maximal ideal. T5 writes it $\varphi$ (@eq:lunr-frobenius), but in T6 the letter $\varphi$ is the function of Herbrand. By @cor:grco-cyclic-algebra the cyclic algebras
$$ A_1 = (K_3/\mathbb{Q}_p, \operatorname{Frob}, p) , \qquad A_2 = (K_3/\mathbb{Q}_p, \operatorname{Frob}, p^2) $$
are central simple over $\mathbb{Q}_p$ of degree $3$. In $A_1$ there is a unit $u$ with $ux = \operatorname{Frob}(x)u$ for $x \in K_3$ and $u^3 = p$. In $A_2$ the unit has $u^3 = p^2$.

The same corollary says that $b \mapsto [(K_3/\mathbb{Q}_p, \operatorname{Frob}, b)]$ induces an isomorphism of groups
$$ \mathbb{Q}_p^\times/N(K_3^\times) \cong \operatorname{Br}(K_3/\mathbb{Q}_p) . $$
By @prop:lunr-norm-units, an element $b \in \mathbb{Q}_p^\times$ is a norm from $K_3$ exactly when $3$ divides $v_p(b)$. So the valuation modulo $3$ is an isomorphism $\mathbb{Q}_p^\times/N(K_3^\times) \cong \mathbb{Z}/3$. The group $\operatorname{Br}(K_3/\mathbb{Q}_p)$ has three elements:
$$ [M_3(\mathbb{Q}_p)] , \qquad [A_1] , \qquad [A_2] = [A_1]^2 . $$

Both $A_1$ and $A_2$ are division algebras. By Wedderburn's theorem (@thm:artw-wedderburn), $A_i \cong M_r(D)$ for a central division algebra $D$. Then $r^2 \dim D = 9$, so $r = 1$ or $r = 3$. If $r = 3$, then $A_i \cong M_3(\mathbb{Q}_p)$ and $[A_i] = 1$. This is false, since neither $p$ nor $p^2$ is a norm. So $r = 1$, and $A_i = D$.

The two algebras are not isomorphic. Each Brauer class contains exactly one division algebra up to isomorphism (@def:csa-brauer-equivalence and the remark after it), and $[A_1] \neq [A_2]$. But they are closely related: $[A_1^{\mathrm{op}}] = [A_1]^{-1} = [A_1]^2 = [A_2]$, so $A_2 \cong A_1^{\mathrm{op}}$. @fig:lgco-algebras shows the three classes, with the numbers that Section 7 attaches to them.

::: figure fig:lgco-algebras {fig=t6-lgco-algebras width=0.8}
The group $\operatorname{Br}(K_3/\mathbb{Q}_p)$ as three points on the circle $\mathbb{Q}/\mathbb{Z}$. The point $0$ is the class of the matrix algebra. The points $\frac13$ and $\frac23$ are the classes of the division algebras $A_1$ and $A_2$. The arrow marked $\mathrm{op}$ exchanges them, and so does the square in the group.
:::

## The generator matters

In $A_1$ put $v = u^2$. Then $vx = \operatorname{Frob}^2(x)v$ for $x \in K_3$, and $v^3 = u^6 = p^2$. Also $v^2 = u^4 = pu$, so $u = p^{-1}v^2$, and $K_3$ and $v$ generate $A_1$. So
$$ (K_3/\mathbb{Q}_p, \operatorname{Frob}, p) \cong (K_3/\mathbb{Q}_p, \operatorname{Frob}^2, p^2) . $$
The number $p$ or $p^2$ means nothing until we fix the generator of the Galois group. In this chapter the generator is always the arithmetic Frobenius, which acts on the residue field as $x \mapsto x^q$. With this choice we will attach to $A_1$ the number $\frac13$ and to $A_2$ the number $\frac23$. Section 7 proves that $(K_m/K, \operatorname{Frob}, b)$ has the number $v(b)/m$ modulo $\mathbb{Z}$.

## The questions of the chapter

Other cubic extensions of $\mathbb{Q}_p$ give other cyclic algebras. For example, $x^3 + 7x^2 + 14x + 7$ has the roots $\zeta + \zeta^{-1} - 2$ for the primitive $7$-th roots of unity $\zeta$, so it defines a cyclic cubic extension $L$ of $\mathbb{Q}_7$. It is totally ramified, since the polynomial is Eisenstein. Its cyclic algebras $(L/\mathbb{Q}_7, \sigma, b)$ could give new Brauer classes. They do not: Section 5 shows that $\operatorname{Br}(L/K) = \operatorname{Br}(K_n/K)$ for every Galois extension $L/K$ of degree $n$.

The chapter answers these questions for every local field $K$.

1. How many classes of each order does $\operatorname{Br}(K)$ have? There is one class of order $m$ for each fraction $r/m$ in lowest terms with $0 \leq r < m$. For $m = 3$ these are $A_1$ and $A_2$.
2. Which division algebras are there? Each class of order $m$ contains exactly one division algebra, and it has degree $m$. So the period of a central simple algebra equals its index.
3. How do we compute the class of a given algebra? For a cyclic algebra over $K_m$ we read it off from the valuation, and for a quaternion algebra from the Hilbert symbol of T5.

The tool is Galois cohomology. By @thm:grco-brauer, $\operatorname{Br}(L/K) \cong H^2(\operatorname{Gal}(L/K), L^\times)$. For $L = K_n$ the group $L^\times$ is $\mathbb{Z} \times U_L$, and the units turn out to have no cohomology at all. So $H^2$ comes from $\mathbb{Z}$, where Chapter 2 computed it. For a ramified $L$ the units do have cohomology, and we only find the order of $H^2$, with the Herbrand quotient of Chapter 1.

::: check chk:lgco-opening
1. Is $(K_3/\mathbb{Q}_p, \operatorname{Frob}, p^3)$ a division algebra?
2. Show that $(K_3/\mathbb{Q}_p, \operatorname{Frob}, 5p)$ is isomorphic to $A_1$ when $p \neq 5$.
3. Over $\mathbb{Q}_p$ the quaternion algebra $\mathsf A_{a, b}$ with $a$ a unit that is not a square, $p$ odd, and $b = p$ is $(K_2/\mathbb{Q}_p, \operatorname{Frob}, p)$. Is it a division algebra?
:::
