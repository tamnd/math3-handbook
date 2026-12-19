---
title: The square roots of all primes
---

The last example shows how far closed subgroups can be from all subgroups. Adjoin to $\mathbb{Q}$ the square roots of all primes. The Galois group is a product of countably many copies of $\mathbb{Z}/2$. It has only countably many closed subgroups of index 2, one for each quadratic field, but uncountably many subgroups of index 2 in all.

## The group of signs

Let $p_1 = 2, p_2 = 3, p_3 = 5, \dots$ be the primes, let $L_n = \mathbb{Q}(\sqrt{p_1}, \dots, \sqrt{p_n})$, and let $L = \bigcup_n L_n$. Each $L_n$ is the splitting field of the separable polynomial $(x^2 - p_1)\cdots(x^2 - p_n)$, so $L/\mathbb{Q}$ is Galois. For a square-free $d = p_{i_1}\cdots p_{i_r}$ write $\sqrt d = \sqrt{p_{i_1}}\cdots\sqrt{p_{i_r}}$.

::: proposition prop:igal-square-roots (The square roots of the primes)
1. $[L_n : \mathbb{Q}] = 2^n$, and $\operatorname{Gal}(L_n/\mathbb{Q}) \cong (\mathbb{Z}/2)^n$. An automorphism is given by signs $\varepsilon_i = \pm 1$ with $\sqrt{p_i} \mapsto \varepsilon_i\sqrt{p_i}$, and each choice of signs occurs.
2. $\operatorname{Gal}(L/\mathbb{Q})$ is the group of all sign sequences $\varepsilon = (\varepsilon_1, \varepsilon_2, \dots)$, multiplied term by term. It is uncountable.
3. The quadratic subfields of $L$ are the fields $\mathbb{Q}(\sqrt d)$ for square-free $d > 1$, and there are countably many. The field $\mathbb{Q}(\sqrt d)$ is the fixed field of $H_d = \{\varepsilon : \chi_d(\varepsilon) = 1\}$, where $\chi_d(\varepsilon) = \prod_{p_i \mid d} \varepsilon_i$.
:::

::: proof
1. By induction on $n$, starting from $L_0 = \mathbb{Q}$. Assume part 1 for $n$, and let $G_n = \operatorname{Gal}(L_n/\mathbb{Q})$. The $2^n$ numbers $\sqrt d$ with $d \mid p_1\cdots p_n$ span $L_n$ over $\mathbb{Q}$, by the tower law. So they form a basis. Each $\varepsilon \in G_n$ sends $\sqrt d$ to $\chi_d(\varepsilon)\sqrt d$.

Suppose $\sqrt{q} \in L_n$, with $q = p_{n+1}$. Each $\varepsilon$ sends $\sqrt q$ to a root of $x^2 - q$, so $\varepsilon(\sqrt q) = \chi(\varepsilon)\sqrt q$ with $\chi(\varepsilon) = \pm 1$. Write $\sqrt q = \sum_d c_d\sqrt d$ with $c_d \in \mathbb{Q}$. Applying $\varepsilon$ and comparing coefficients gives $c_d\chi_d(\varepsilon) = c_d\chi(\varepsilon)$ for every $\varepsilon$. The $\chi_d$ are distinct functions on $G_n$, so $c_d \neq 0$ for at most one $d$. Then $\sqrt q = c\sqrt d$ and $q = c^2 d$. The prime $q$ divides the left side once and the right side an even number of times, a contradiction. So $[L_{n+1} : L_n] = 2$, and $L_{n+1}$ has degree $2^{n+1}$. It is Galois, so it has $2^{n+1}$ automorphisms. Each is fixed by its signs, and there are $2^{n+1}$ sign vectors, so each one occurs.

2. Each finite subextension of $L$ lies in some $L_n$. So, as in the proof of @thm:igal-cyclotomic, @thm:igal-galois-limit makes an automorphism a compatible family of sign vectors of lengths $n = 1, 2, \dots$. That is a single infinite sign sequence. The 0-1 sequences are uncountable (@thm:cantor-diagonal).

3. A quadratic subfield $F = \mathbb{Q}(\alpha)$ lies in some $L_n$, since $\alpha$ does. Its group $\operatorname{Gal}(L_n/F)$ has index 2 in $G_n$, the kernel of a nontrivial homomorphism $G_n \to \{\pm 1\}$. Those homomorphisms are the $2^n - 1$ functions $\chi_d$ with $1 < d \mid p_1\cdots p_n$. The kernel of $\chi_d$ fixes $\sqrt d$, so $F = \mathbb{Q}(\sqrt d)$. The fixed field of $H_d$ in $L$ follows by part 2 of @thm:igal-fundamental.
:::

For example, the sign vector that changes $\sqrt 2$ and $\sqrt 3$ and fixes the other $\sqrt{p_i}$ fixes $\sqrt 6$ and $\sqrt{30}$, and changes $\sqrt{10}$ and $\sqrt{15}$. @fig:igal-quadratic-lattice shows the seven quadratic subfields of $L_3 = \mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5)$, each with its subgroup $H_d$.

::: figure fig:igal-quadratic-lattice {fig=a5-igal-quadratic-lattice width=0.95}
The seven quadratic subfields $\mathbb{Q}(\sqrt d)$ of $\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5)$, for $d = 2, 3, 5, 6, 10, 15, 30$. Each box gives a field and the condition on the signs $(\varepsilon_1, \varepsilon_2, \varepsilon_3)$ of $\sqrt 2, \sqrt 3, \sqrt 5$ that defines its subgroup of index 2. The edges from $\mathbb{Q}$ have degree 2 and those to the top have degree 4. In $L$ the same conditions define the closed subgroups $H_d$ of index 2.
:::

## Subgroups of index 2 that are not closed

Write the group $G = \operatorname{Gal}(L/\mathbb{Q})$ additively, with $0$ for $+1$ and $1$ for $-1$. Then $G = \mathbb{F}_2^{\mathbb{N}}$, a vector space over $\mathbb{F}_2$. A subgroup of index 2 is the kernel of a nonzero linear map $G \to \mathbb{F}_2$, and the map is fixed by its kernel.

::: proposition prop:igal-index-two (Subgroups of index 2)
1. The closed subgroups of index 2 of $G$ are the $H_d$, and there are countably many.
2. There are uncountably many subgroups of index 2. All but countably many of them are not closed, and each of those is dense, with fixed field $\mathbb{Q}$.
:::

::: proof
1. A closed subgroup of index 2 is open by @prop:igal-closed-open. Its fixed field has degree 2 by part 3 of @thm:igal-fundamental, so it is some $\mathbb{Q}(\sqrt d)$, and the subgroup is $H_d$.

2. The closure of a subgroup $H$ of index 2 is a subgroup containing $H$, so it is $H$ or $G$. If $H$ is not closed, it is dense, and $\operatorname{Gal}(L/L^H) = G$ by part 1 of @thm:igal-fundamental. Then $L^H = L^G = \mathbb{Q}$ by part 2. It remains to find uncountably many such $H$.

Let $W \subseteq G$ be the sequences with finitely many 1s. It is a countable subspace, since each element is a finite set of indices. The space $V = G/W$ is uncountable, since $G$ is uncountable and each coset of $W$ is countable (@prop:card-countable-union). By @thm:fld-basis-exists, $V$ has a basis $B$. It is infinite, since a finite $B$ would make $V$ finite.

For each nonempty $S \subseteq B$ there is one linear map $f_S \colon V \to \mathbb{F}_2$ with $f_S(b) = 1$ for $b \in S$ and $f_S(b) = 0$ for $b \notin S$. Let $H_S$ be the kernel of $G \to V \to \mathbb{F}_2$. Different $S$ give different maps, and so different subgroups of index 2. By Cantor's theorem (@thm:cantor-power-set) there are uncountably many $S$.

Each $H_S$ contains $W$. Every $\varepsilon \in G$ agrees on $L_n$ with an element of $W$: cut its sequence off after $n$ terms. So $W$ is dense, and $\overline{H_S} = G \neq H_S$. So no $H_S$ is closed, and the $H_S$ are uncountably many dense subgroups of index 2.
:::

So the naive correspondence breaks in two ways. Many subgroups have the same fixed field $\mathbb{Q}$. And a subgroup of finite index need not have a fixed field of the same degree. The proof names no single $H_S$. It chooses a basis of an uncountable space, and that choice rests on Zorn's lemma (@thm:fld-zorn).

::: check chk:igal-square-roots
1. Which of $\sqrt 6$, $\sqrt{10}$, $\sqrt{15}$ and $\sqrt{30}$ are fixed by the sign sequence $(-1, -1, +1, +1, \dots)$?
2. How many quadratic subfields does $\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5, \sqrt 7)$ have?
3. Why is the subgroup $W$ of finite sign changes not closed in $G$?
:::
