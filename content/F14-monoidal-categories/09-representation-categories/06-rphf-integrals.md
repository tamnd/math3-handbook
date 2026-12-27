---
title: Integrals and the theorem of Maschke
---

The element $t = \sum_{g \in G} g$ of a group algebra satisfies $ht = t$ for all $h \in G$. The proof of Maschke's theorem divides $t$ by $|G|$ and takes a mean with it (@eq:msk-average-projection). Which element takes the place of $t$ in a finite-dimensional Hopf algebra? And when can we divide?

::: definition def:rphf-integral (Integral)
Let $H$ be a Hopf algebra over $K$. A left **integral in a Hopf algebra** $H$ is an element $t \in H$ with $ht = \varepsilon(h) t$ for all $h \in H$. A right integral satisfies $th = \varepsilon(h) t$ for all $h$.
:::

::: example ex:rphf-integrals (Three integrals)
1. In $K[G]$ for a finite group $G$ the condition for $t = \sum_g a_g g$ is $ht = t$ for $h \in G$. So all $a_g$ are equal, and the left integrals are the multiples of $\sum_g g$. They are right integrals too.
2. In $K^G$ we have $\varepsilon(f) = f(1)$. The condition $ft = f(1) t$ for all $f$ says that $t$ is 0 outside $1$. So the integrals are the multiples of $\delta_1$.
3. In Sweedler's algebra $H$ with the basis $1, g, x, gx$ the element $t = x + gx = (1 + g) x$ is a left integral, since $gt = t$ and $xt = xgx = -gx^2 = 0$. A right integral is $x - gx = x(1 + g)$. The two are not proportional if the characteristic is not 2.
:::

The name comes from the dual algebra. A left integral of $H^*$ is a linear form $\lambda$ on $H$ with $f \lambda = f(1) \lambda$ for all $f \in H^*$. This means that
$$ \sum h_1 \lambda(h_2) = \lambda(h) 1 \qquad (h \in H) . $$ {#eq:rphf-haar}
For $H = K^G$ write $(L_a h)(b) = h(ab)$. Then @eq:rphf-haar says $\lambda(L_a h) = \lambda(h)$ for all $a \in G$. So $\lambda$ is a multiple of $h \mapsto \sum_{g} h(g)$, an integral over $G$ that is invariant under translation.

Is there always a nonzero integral, and is it unique up to a factor? For $\dim H = n$ the definition gives $n^2$ linear equations for $n$ unknown numbers, so a count of equations does not help. We use a structure theorem.

## Hopf modules

::: definition def:rphf-hopf-module (Hopf module)
Let $H$ be a Hopf algebra. A right **Hopf module** is a vector space $M$ that is a right $H$-module and a right $H$-comodule, such that
$$ \rho(mh) = \sum m_0 h_1 \otimes m_1 h_2 . $$ {#eq:rphf-hopf-module}
The space of *coinvariants* is $M^{\mathrm{co}} = \{ m \in M : \rho(m) = m \otimes 1 \}$.
:::

The algebra $H$ itself is one, with its product and $\rho = \Delta$. More generally for a vector space $U$ the space $U \otimes H$ is one with $(u \otimes h) h' = u \otimes hh'$ and $\rho = 1 \otimes \Delta$. Up to isomorphism these are all the Hopf modules, for each Hopf algebra $H$ over a field, of finite dimension or not.

::: theorem thm:rphf-hopf-modules (Structure of Hopf modules)
Let $H$ be a Hopf algebra and $M$ a right Hopf module over $H$. Then the map
$$ \Phi \colon M^{\mathrm{co}} \otimes H \to M , \qquad m \otimes h \mapsto mh , $$
is an isomorphism of modules and of comodules.
:::

::: proof
The plan: define a projection $P$ of $M$ to the coinvariants with the help of $S$, and check that $\Psi(m) = \sum P(m_0) \otimes m_1$ is inverse to $\Phi$.

*The projection.* Let $P(m) = \sum m_0 S(m_1)$. By @eq:rphf-hopf-module and $\Delta(S(h)) = \sum S(h_2) \otimes S(h_1)$ from @thm:hpfm-antipode,
$$ \rho(P(m)) = \sum m_0 S(m_3) \otimes m_1 S(m_2) = \sum m_0 S(m_1) \otimes 1 = P(m) \otimes 1 . $$
Here $\sum m_0 \otimes m_1 \otimes m_2 \otimes m_3$ is the result of three coactions, and the second step uses $\sum h_1 S(h_2) = \varepsilon(h) 1$ in the middle. So $P(m) \in M^{\mathrm{co}}$, and $\Psi$ is a map $M \to M^{\mathrm{co}} \otimes H$.

*Both composites.* First $\Phi(\Psi(m)) = \sum m_0 S(m_1) m_2 = \sum m_0 \varepsilon(m_1) = m$, as in @fig:rphf-hopf-module. Now let $m$ be coinvariant. Then $\rho(mh) = \sum m h_1 \otimes h_2$. So $P(mh) = \sum m h_1 S(h_2) = \varepsilon(h) m$, and
$$ \Psi(\Phi(m \otimes h)) = \sum P(m h_1) \otimes h_2 = \sum \varepsilon(h_1) m \otimes h_2 = m \otimes h . $$

*Structure.* The map $\Phi$ respects the action of $H$. The equation $\rho(mh) = \sum m h_1 \otimes h_2$ says that it respects the coactions.
:::

::: figure fig:rphf-hopf-module {fig=f14-rphf-hopf-module width=0.95}
The composite $\Phi \circ \Psi$ in the proof of @thm:rphf-hopf-modules. The first picture has two coactions, the antipode and two actions. The antipode axiom removes the loop, and the counit law leaves the strand of $M$.
:::

If $M \ne 0$, then $M^{\mathrm{co}} \ne 0$. If $H$ and $M$ have finite dimension, then $\dim M = \dim M^{\mathrm{co}} \cdot \dim H$. This is the count that we need. We must find a Hopf module of the dimension of $H$ whose coinvariants are integrals.

## Existence and uniqueness

::: theorem thm:rphf-integrals (Integrals of finite-dimensional Hopf algebras)
Let $H$ be a Hopf algebra of finite dimension over a field $K$.

1. The left integrals of $H$ form a space of dimension 1, and so do the right integrals.
2. The antipode $S$ is bijective.
3. $H$ is a [[frobenius-algebra|Frobenius algebra]]. Each nonzero left integral $\lambda$ of $H^*$ is a Frobenius form on $H$.
:::

::: proof
*A Hopf module.* The dual $H^*$ is a left module over the algebra $H^*$ by its product. By @prop:rphf-dual-modules it is a right comodule over $H$, and the coaction is determined by
$$ f' f = \sum f_0 \, f'(f_1) \qquad (f, f' \in H^*) . $$ {#eq:rphf-dual-coaction}
We let $H$ act on $H^*$ from the right by $(f \cdot h)(y) = f(y S(h))$. This is an action, since $S$ reverses products. We check @eq:rphf-hopf-module. We apply $1 \otimes f'$ to both sides and evaluate at $y \in H$. The left side is $(f' (f \cdot h))(y) = \sum f'(y_1) f(y_2 S(h))$ by @eq:rphf-dual-coaction. On the right side we get $\sum f_0(y S(h_1)) \, f'(f_1 h_2)$. By @eq:rphf-dual-coaction for the form $z \mapsto f'(z h_2)$ in place of $f'$ and at the point $y S(h_1)$ in place of $y$, this is
$$ \sum f'(y_1 S(h_2) h_3) \, f(y_2 S(h_1)) = \sum f'(y_1) f(y_2 S(h)) . $$
We used $\Delta(S(h)) = \sum S(h_2) \otimes S(h_1)$ and then $\sum S(h_2) h_3 = \varepsilon(h_2) 1$. The two sides are equal for all $f'$ and $y$, so $H^*$ is a Hopf module over $H$.

*Its coinvariants.* The equation $\rho(f) = f \otimes 1$ says $f' f = f'(1) f$ for all $f'$. Since $f' \mapsto f'(1)$ is the counit of $H^*$, the coinvariants are the left integrals of $H^*$. By @thm:rphf-hopf-modules, $\dim H^* = \dim (H^*)^{\mathrm{co}} \cdot \dim H$. So the left integrals of $H^*$ have dimension 1. This holds for each finite-dimensional Hopf algebra. We apply it to $H^*$ in place of $H$ and use $H^{**} = H$ (@thm:hpfm-dual). So the left integrals of $H$ have dimension 1.

*The antipode.* Let $\lambda \neq 0$ be a left integral of $H^*$. By @thm:rphf-hopf-modules the map
$$ H \to H^* , \qquad h \mapsto \lambda \cdot h = (y \mapsto \lambda(y S(h))) , $$ {#eq:rphf-integral-iso}
is bijective. If $S(h) = 0$, then $\lambda \cdot h = 0$ and $h = 0$. So $S$ is injective, and it is bijective since $H$ has finite dimension.

*The rest.* If $t$ is a left integral, then $S(t) S(h) = S(ht) = \varepsilon(h) S(t) = \varepsilon(S(h)) S(t)$. Since $S$ is surjective, $S(t)$ is a right integral. In the same way $S$ takes right integrals to left ones. So $S$ is an injective map between the two spaces in both directions, and the right integrals have dimension 1. Last, the map @eq:rphf-integral-iso is $S$ followed by $a \mapsto (y \mapsto \lambda(ya))$. So the second map is bijective. This is condition 2 of @thm:hpfm-frobenius for the form $\lambda$.
:::

For $K[G]$ the form $\lambda$ is the coefficient of $1$, by item 2 of @ex:rphf-integrals. This is the Frobenius form of @ex:hpfm-frobenius. For Sweedler's algebra $\lambda$ is the coefficient of $x$ in the basis $1, g, x, gx$. Indeed @eq:rphf-haar holds for $1$ and $g$ with 0 on both sides, for $x$ since $\Delta(x) = 1 \otimes x + x \otimes g$, and for $gx$ since $\Delta(gx) = g \otimes gx + gx \otimes 1$.

## When the category is semisimple

::: theorem thm:rphf-maschke (Maschke's theorem for Hopf algebras)
Let $H$ be a Hopf algebra of finite dimension over a field $K$, and let $t \ne 0$ be a left integral. The algebra $H$ is semisimple if and only if $\varepsilon(t) \neq 0$.
:::

::: proof
*From semisimple to $\varepsilon(t) \ne 0$.* The kernel $H^+$ of $\varepsilon$ is a left ideal. Since $H$ is a semisimple module over itself, there is a left ideal $L$ with $H = H^+ \oplus L$. It is a line, and $\varepsilon$ is not 0 on it. Let $s \in L$ be nonzero and $h \in H$. Then $hs \in L$, so $hs = cs$ for a number $c$. Apply $\varepsilon$ to get $\varepsilon(h) \varepsilon(s) = c \, \varepsilon(s)$ and $c = \varepsilon(h)$. So $s$ is a left integral, and by @thm:rphf-integrals $t$ is a multiple of $s$. Hence $\varepsilon(t) \neq 0$.

*From $\varepsilon(t) \ne 0$ to semisimple.* We may assume $\varepsilon(t) = 1$. First, for all $h \in H$,
$$ \sum h t_1 \otimes S(t_2) = \sum t_1 \otimes S(t_2) h . $$ {#eq:rphf-casimir}
Indeed $\sum h_1 t_1 \otimes h_2 t_2 = \varepsilon(h) \sum t_1 \otimes t_2$ since $t$ is an integral. We use this for $h_1$ in place of $h$:
$$ \sum h t_1 \otimes S(t_2) = \sum h_1 t_1 \otimes S(t_2) S(h_2) h_3 = \sum h_1 t_1 \otimes S(h_2 t_2) h_3 = \sum t_1 \otimes S(t_2) h . $$
Now let $M$ be any left $H$-module, $N$ a submodule, and $\pi \colon M \to N$ a linear projection. Put
$$ \bar{\pi}(m) = \sum t_1 \, \pi(S(t_2) m) . $$ {#eq:rphf-average}
By @eq:rphf-casimir, $h \bar{\pi}(m) = \bar{\pi}(hm)$. The values are in $N$. For $n \in N$ we have $S(t_2) n \in N$, so $\bar{\pi}(n) = \sum t_1 S(t_2) n = \varepsilon(t) n = n$. Hence $M = N \oplus \ker \bar{\pi}$ as modules. Each submodule of each module has a complement, so $H$ is semisimple (@thm:ssm-equivalent).
:::

Let $H = K[G]$. If $|G|$ is not 0 in $K$, take $t = \frac{1}{|G|} \sum_g g$. Then @eq:rphf-average is the mean $\frac{1}{|G|} \sum_g g \pi g^{-1}$ of @eq:msk-average-projection. Since $\varepsilon(\sum_g g) = |G|$, we get @thm:msk-maschke with its converse: $K[G]$ is semisimple exactly if the characteristic of $K$ does not divide $|G|$. For $K^G$ the integral $\delta_1$ has $\varepsilon(\delta_1) = 1$, so $K^G$ is semisimple over each field. For Sweedler's algebra $\varepsilon(x + gx) = 0$. So it is not semisimple. For instance the line of $e_1$ in the module $P$ of @ex:rphf-sweedler-modules has no complement, since $x$ sends each vector outside this line to a nonzero multiple of $e_1$.

What is the order of $S$? For Taft's algebras it is $2n$ (@thm:hpfm-taft), so it can be large. We state two results without proof. Radford proved that $S$ has finite order for each finite-dimensional Hopf algebra [@radford1976]. Larson and Radford proved that $S^2 = 1$ if $H$ is semisimple and $K$ has characteristic 0. One paper shows that $H^*$ is then semisimple too [@larsonradford1988b], and the other one shows $S^2 = 1$ if both $H$ and $H^*$ are semisimple [@larsonradford1988]. In this case @prop:rphf-dual gives $V \cong V^{**}$ for all modules of finite dimension, by the usual map.

::: check chk:rphf-integrals
1. Why is a left integral of a commutative Hopf algebra also a right integral?
2. The space $H \otimes H$ with $(a \otimes b) h = \sum a h_1 \otimes b h_2$ and $\rho = 1 \otimes \Delta$ is a Hopf module. Find its coinvariants and the map $\Phi$. Compare with the shear map of @thm:hpfm-shear.
3. A module over $K^G$ is a $G$-graded space $M$. What does @eq:rphf-average with $t = \delta_1$ do with a linear projection $\pi$ of $M$?
:::
