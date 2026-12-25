---
title: The upper numbering
---

The lower numbers belong to $L$, and they are right for subgroups. Herbrand's theorem says how to change the numbers so that they are right for quotients.

::: definition def:lrmg-upper (Upper numbering)
The **upper numbering** of the ramification groups of $L/K$ is
$$ G^v = G_{\psi_{L/K}(v)} \quad (v \geq -1) , \qquad \text{so} \quad G^{\varphi_{L/K}(u)} = G_u . $$ {#eq:lrmg-upper}
A number $v$ is a break in the upper numbering if $G^v \neq G^{v + \varepsilon}$ for all $\varepsilon > 0$.
:::

::: lean def:lrmg-upper
:::

It is the same chain of groups with other labels. We have $G^{-1} = G$ and $G^0 = G_0$. The breaks in the upper numbering are the numbers $\varphi_{L/K}(t)$ for the breaks $t$ in the lower numbering. For $\mathbb{Q}_2(\zeta_8)$ they are $1$ and $2$, and for $\mathbb{Q}_3(\zeta_9)$ they are $0$ and $\frac{3 + 3}6 = 1$.

::: theorem thm:lrmg-upper (The upper numbering passes to quotients) {lean="none: the proof needs Herbrand's theorem, which this library has not stated yet"}
Let $H$ be a normal subgroup of $G$. For all $v \geq -1$
$$ (G/H)^v = G^vH/H . $$ {#eq:lrmg-upper-quotient}
:::

::: proof
Let $M$ be the fixed field of $H$, and let $u = \psi_{L/K}(v)$. By @eq:lrmg-tower $u = \psi_{L/M}(\psi_{M/K}(v))$, so $\varphi_{L/M}(u) = \psi_{M/K}(v)$. Herbrand's theorem gives
$$ G^vH/H = G_uH/H = (G/H)_{\varphi_{L/M}(u)} = (G/H)_{\psi_{M/K}(v)} = (G/H)^v . $$
:::

The upper numbering gives all breaks of a composite from the breaks of its parts. @fig:lrmg-subquotient shows both rules for one field.

::: figure fig:lrmg-subquotient {fig=t5-lrmg-subquotient width=0.95}
The two numberings for $L = \mathbb{Q}_2(\zeta_8)$. The middle row has the breaks of $G$. Top: the group $H = \operatorname{Gal}(L/\mathbb{Q}_2(i))$ keeps the lower break $3$, but its upper break is also $3$ and not $2$. Bottom: the quotient $\operatorname{Gal}(\mathbb{Q}_2(\sqrt2)/\mathbb{Q}_2)$ keeps the upper break $2$, but its lower break is $2$ and not $3$.
:::

::: example ex:lrmg-composite (Three quadratic fields in one)
The field $L = \mathbb{Q}_2(\zeta_8)$ contains $\mathbb{Q}_2(i)$, $\mathbb{Q}_2(\sqrt2)$ and $\mathbb{Q}_2(\sqrt{-2})$. Here $-1$ is in the square class of $7$, and $-2$ in the one of $14$. By @ex:lrmg-quadratic-two the breaks are $1$, $2$ and $2$. For a quadratic extension the lower and the upper break are equal, since $\varphi(u) = u$ up to the first break.

Now we can find the chain of $L$ without any work in $L$. By @thm:lrmg-upper the group $G^v$ is trivial on $\mathbb{Q}_2(i)$ exactly for $v > 1$, and it is trivial on the other two fields exactly for $v > 2$. So $G^v = G$ for $v \leq 1$. For $1 < v \leq 2$ it is a subgroup that is trivial on $\mathbb{Q}_2(i)$ and not trivial on $\mathbb{Q}_2(\sqrt2)$, so it is $\{1, \sigma_5\}$. For $v > 2$ it is trivial. The inverse function has the slope $1$ up to $1$, and then the slope $2$. So $\psi(1) = 1$ and $\psi(2) = 3$, and these are the lower breaks of @ex:lrmg-zeta-eight.
:::

::: corollary cor:lrmg-infinite (Infinite extensions) {lean="none: the statement uses infinite Galois groups with the upper numbering, which this library has not stated yet"}
Let $\Omega/K$ be an infinite Galois extension such that each finite Galois extension of $K$ in $\Omega$ has a separable residue extension, and let $G = \operatorname{Gal}(\Omega/K)$. For $v \geq -1$ let $G^v$ be the set of the $\sigma \in G$ whose image in $\operatorname{Gal}(L/K)$ lies in $\operatorname{Gal}(L/K)^v$, for each finite Galois extension $L$ of $K$ in $\Omega$. Then $G^v$ is a closed normal subgroup of $G$, and its image in $\operatorname{Gal}(L/K)$ is $\operatorname{Gal}(L/K)^v$ for each such $L$.
:::

::: proof
By @thm:igal-galois-limit $G$ is the inverse limit of the finite groups $\operatorname{Gal}(L/K)$. The groups $\operatorname{Gal}(L/K)^v$ are normal subgroups. By @thm:lrmg-upper the map $\operatorname{Gal}(L'/K) \to \operatorname{Gal}(L/K)$ for $L \subseteq L'$ sends $\operatorname{Gal}(L'/K)^v$ onto $\operatorname{Gal}(L/K)^v$. So $G^v$ is the inverse limit of these groups. It is closed and normal.

It remains to show that $G^v \to \operatorname{Gal}(L/K)^v$ is surjective. Let $s \in \operatorname{Gal}(L/K)^v$. For each finite Galois extension $L' \supseteq L$ in $\Omega$ let $C_{L'}$ be the set of the $\sigma \in G$ that have the image $s$ in $\operatorname{Gal}(L/K)$ and an image in $\operatorname{Gal}(L'/K)^v$. It is closed and not empty. Finitely many of these sets contain a common one, for the composite of the fields. The group $G$ is compact, so the intersection of all $C_{L'}$ is not empty. Its elements lie in $G^v$ and have the image $s$.
:::

So the absolute Galois group of a local field has one chain $G^v$ that contains the chains of all finite Galois extensions. For the lower numbering there is no such chain.

## Are the upper breaks whole numbers?

The numbers $\varphi_{L/K}(t)$ are fractions with a denominator that divides $\lvert G_0 \rvert$. In the examples with abelian groups we found whole numbers. This is not an accident.

::: theorem thm:lrmg-hasse-arf (Theorem of Hasse and Arf) {lean="none: the book states this result without a proof"}
Let $L/K$ be a finite Galois extension with an abelian group. Then all breaks in the upper numbering are whole numbers.
:::

This is the **Hasse-Arf theorem**. Hasse proved it for a finite residue field [@hasse1930], and Arf for all separable residue extensions [@arf1940]. We do not prove it here, and no proof in this volume uses it. A proof is in [@serre1979, Chapter V, Section 7]. @exr:lrmg-hasse-arf proves it if the order of $G_1$ divides $p^2$.

::: example ex:lrmg-breaks-s3 (Fractions for the group $S_3$)
For the splitting field of $x^3 - 2$ over $\mathbb{Q}_3$ the lower breaks are $0$ and $1$, and $\varphi(1) = \frac{\lvert G_1 \rvert}6 = \frac12$. For $x^3 - 3$ they are $0$ and $3$, and $\varphi(3) = \frac32$. So the upper breaks are $0, \frac12$ and $0, \frac32$. The group $S_3$ is not abelian, and the theorem says nothing about it.
:::

In @fig:lrmg-s3 the break $3$ of $M/\mathbb{Q}_3(\zeta_3)$ is a whole number, as the theorem requires for this abelian extension. Over $\mathbb{Q}_3$ the tame step changes it to $\varphi(3) = \frac32$.

::: figure fig:lrmg-s3 {fig=t5-lrmg-s3 width=0.95}
The subfields of $M = \mathbb{Q}_3(\sqrt[3]3, \zeta_3)$. The step $M/\mathbb{Q}_3(\zeta_3)$ has the group $A_3$ with the lower break $3$. The step $\mathbb{Q}_3(\zeta_3)/\mathbb{Q}_3$ is tame with the break $0$. The step from a cubic field to $M$ is also tame. A cubic field is not Galois over $\mathbb{Q}_3$, so it has no break.
:::

::: pitfall pit:lrmg-numbering (Two rules, two numberings)
Lower numbers go to subgroups, upper numbers go to quotients. The rules do not mix: in general $H^v \neq H \cap G^v$, and the image of $G_u$ is not $(G/H)_u$. Before you use a table of breaks from a book, check which numbering it has. Some books also shift the numbers by $1$, and then an unramified extension has the break $0$.
:::

::: check chk:lrmg-upper
1. The breaks of two quadratic extensions of $\mathbb{Q}_2$ are $1$ and $1$. What is the third break in their composite? Give the fields.
2. Find $G^v$ for all $v$ for the splitting field of $x^3 - 3$ over $\mathbb{Q}_3$.
3. Let $G$ be abelian with exactly two lower breaks $1$ and $t$, with $\lvert G_0 \rvert = 9$ and $\lvert G_t \rvert = 3$. What does the theorem of Hasse and Arf say about $t$?
:::
