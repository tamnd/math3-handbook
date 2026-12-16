---
title: Solutions
---

## Check yourself

::: answer chk:zrel-pairs
1. $(1, 1) = \{\{1\}\} = \{\{\{\emptyset\}\}\}$, and $(0, \{1\}) = \{\{0\}, \{0, \{1\}\}\} = \{\{\emptyset\}, \{\emptyset, \{\{\emptyset\}\}\}\}$.
2. If $a = b$, both sets are $\{\{a\}\}$. Conversely, let $\{\{b\}, \{a, b\}\} = \{\{a\}, \{a, b\}\}$. Then $\{b\}$ is $\{a\}$ or $\{a, b\}$. In the first case $b = a$. In the second case $a \in \{b\}$, so $a = b$.
3. No. For a pair $p = (a, b)$, the set $\bigcap p = \{a\}$ is not empty. Here $\bigcap \{\{0\}, \{1\}\} = \{0\} \cap \{1\} = \emptyset$.
:::

::: answer chk:zrel-relations
1. $\{0, 1\} \times \{1\} = \{(0, 1), (1, 1)\} = \{\{\{0\}, \{0, 1\}\}, \{\{1\}\}\}$.
2. $R = \{\{\{0\}, \{0, 1\}\}, \{\{1\}\}\}$, so $\bigcup R = \{\{0\}, \{0, 1\}, \{1\}\}$ and $\bigcup \bigcup R = \{0, 1\}$. Also $\operatorname{dom} R = \{0, 1\}$ and $R^{-1} = \{(1, 0), (1, 1)\}$.
3. In $\operatorname{dom} R \times \operatorname{ran} R$. This is a set by @prop:zrel-product-set, since $\operatorname{dom} R$ and $\operatorname{ran} R$ are cut out of $\bigcup \bigcup R$ by separation.
:::

::: answer chk:zrel-functions
1. The first set is not a function, since $0$ has the two values $1$ and $0$. The second set is a function from $\{0, 1\}$ to any set that contains $1$. It is the constant function with value $1$.
2. There are $3^2 = 9$ functions. Two of them are $\{(0, 0), (1, 0)\}$ and $\{(0, 2), (1, 1)\}$.
3. The product is the set of the functions $f$ on $\{0, 1\}$ with $f(0) = 0$ and $f(1) \in \{0, 1\}$. It is $\{\{(0, 0), (1, 0)\}, \{(0, 0), (1, 1)\}\}$.
:::

::: answer chk:zrel-von-neumann
1. $3 = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$. The three elements are different, since they have $0$, $1$ and $2$ elements.
2. It is transitive. The element $\{\emptyset\}$ has the element $\emptyset$, and $\{\{\emptyset\}\}$ has the element $\{\emptyset\}$, and both are in the set. It is not a natural. Its element $\{\{\emptyset\}\} = \{1\}$ is not $0$, and it does not contain $0$. By the first question of @chk:zrel-recursion, $\{1\}$ is not a natural. But each element of a natural is a natural (@exr:zrel-transitive-subsets).
3. $\bigcup S(n) = \bigcup (n \cup \{n\}) = \bigcup n \cup n$. Since $n$ is transitive, $\bigcup n \subseteq n$, so $\bigcup S(n) = n$.
:::

::: answer chk:zrel-recursion
1. Let $A = \{n \in \omega : n = 0 \text{ or } 0 \in n\}$. Then $0 \in A$. Let $n \in A$. If $n = 0$, then $0 \in \{n\} \subseteq S(n)$. If $0 \in n$, then $0 \in n \subseteq S(n)$. So $S(n) \in A$, and $A = \omega$ by @thm:zrel-omega-induction.
2. The values are $f(0) = 0$, $f(1) = 2$ and $f(2) = 4$. So $f_0 = \{(0, 0)\}$, $f_1 = \{(0, 0), (1, 2)\}$ and $f_2 = \{(0, 0), (1, 2), (2, 4)\}$.
3. In the proof that $s$ is injective. From $m \in n$ and $n \in m$ it gets $m \in m$: since $m$ is transitive, $n \in m$ gives $n \subseteq m$, and so $m \in n \subseteq m$.
:::

::: answer chk:zrel-arithmetic
1. First $0 + 2 = 0 + S(1) = S(0 + 1) = S(S(0 + 0)) = S(S(0)) = 2$. Then
$$ 2 \cdot 2 = 2 \cdot S(1) = 2 \cdot 1 + 2 = 2 \cdot S(0) + 2 = (2 \cdot 0 + 2) + 2 = (0 + 2) + 2 = 2 + 2 = 4 , $$
with $2 + 2 = 4$ from @ex:zrel-two-plus-two.
2. $2 < 4$, so $2 \in 4$. Since $4 < 2$ is false, $4 \notin 2$.
3. Foundation gives an element $y \in X$ with $y \cap X = \emptyset$. Here $2 \cap X = \emptyset$, while $3 \cap X = \{2\}$ and $5 \cap X = \{2, 3\}$. So $y = 2$, the least element of $X$.
:::

::: answer chk:zrel-number-sets
1. The integer $0$ is the class $[(0, 0)] = \{(a, a) : a \in \omega\}$. Three of its elements are $(0, 0)$, $(1, 1)$ and $(2, 2)$.
2. Power set, for $\mathcal{P}(\mathbb{Q})$, and separation, for the cuts in it.
3. Let $C = \{q \in \mathbb{Q} : q < 1\}$. Then $0 \in C$ and $1 \notin C$, so $C \ne \emptyset$ and $C \ne \mathbb{Q}$. If $q < 1$ and $r < q$, then $r < 1$. If $q \in C$, then $q < \frac{q + 1}{2} < 1$, so $C$ has no greatest element.
:::

::: answer chk:zrel-lean
1. `example (A B a b : ZFSet) : ZFSet.pair a b ∈ ZFSet.prod A B ↔ a ∈ A ∧ b ∈ B := ZFSet.pair_mem_prod`.
2. Separation. `ZFSet.sep` cuts the functions out of $\mathcal{P}(A \times B)$.
3. `Ordinal.toZFSet 2` is `{∅, {∅}}`, the set $2 = \{0, 1\}$.
:::

## Exercises

::: solution exr:zrel-pairs-small
1. $(0, 0) = \{\{0\}\} = \{1\}$, with one element. $(0, 1) = \{\{0\}, \{0, 1\}\} = \{1, 2\}$, with two elements. $(1, 0) = \{\{1\}, \{1, 0\}\} = \{\{1\}, 2\}$, with two elements.
2. $(1, 2) = \{\{1\}, \{1, 2\}\}$ and $(2, 1) = \{\{2\}, \{1, 2\}\}$. Each has two elements.
3. Since $\{0\} = 1$, the pair $(\{0\}, 0)$ is $(1, 0) = \{\{1\}, 2\}$.
:::

::: solution exr:zrel-three-four
$3 = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$ and $4 = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}, \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}\}$.

$\bigcup 4 = 0 \cup 1 \cup 2 \cup 3 = 3$, $3 \cap 4 = 3$ and $4 \setminus 3 = \{3\}$. Also $3 \in 4$ and $3 \subseteq 4$. But $4 \not\subseteq 3$, since $3 \in 4$ and $3 \notin 3$.
:::

::: solution exr:zrel-which-transitive
1. Not transitive: $\emptyset \in \{\emptyset\}$, and $\{\emptyset\}$ is an element, but $\emptyset$ is not.
2. Transitive, as in @chk:zrel-von-neumann.
3. Not transitive: $\{\emptyset\} \in \{\{\emptyset\}\}$, but $\{\emptyset\}$ is not an element.
4. Not transitive: $1 \in 2$, but $1 \notin \{0, 2\}$.
5. $\mathcal{P}(2) = \{0, 1, \{1\}, 2\}$. The elements of its elements are $0$ and $1$, and both are in $\mathcal{P}(2)$. So it is transitive. @exr:zrel-transitive-union gives this in general.
:::

::: solution exr:zrel-small-relation
$\operatorname{dom} R = \{0, 1, 2\}$, $\operatorname{ran} R = \{1, 2\}$ and $R^{-1} = \{(1, 0), (2, 1), (2, 2)\}$.

For $R \circ R$, follow two steps of $R$: $0 \to 1 \to 2$, $1 \to 2 \to 2$ and $2 \to 2 \to 2$. So $R \circ R = \{(0, 2), (1, 2), (2, 2)\}$. Also $R[\{0, 1\}] = \{1, 2\}$ and $R \restriction \{0\} = \{(0, 1)\}$.

$R$ is a function from $A$ to $A$, since each of $0$, $1$, $2$ is the first coordinate of exactly one pair. $R^{-1}$ is not: $0$ is not in its domain, and $2$ has the two values $1$ and $2$.
:::

::: solution exr:zrel-pair-coordinates
1. If $a = b$, then $p = \{\{a\}\}$ and $\bigcap p = \{a\}$. If $a \ne b$, then $\bigcap p = \{a\} \cap \{a, b\} = \{a\}$.
2. $\bigcup p = \{a\} \cup \{a, b\} = \{a, b\}$. It has one element exactly when $a = b$. If it has two elements, then $\bigcup p \setminus \bigcap p = \{a, b\} \setminus \{a\} = \{b\}$.

Now let $p = (a, b) = (c, d)$. By part 1, $\{a\} = \bigcap p = \{c\}$, so $a = c$. If $\bigcup p$ has one element, then $b = a$ and $d = c$ by part 2, so $b = d$. If it has two elements, then $b$ and $d$ are both the element of $\bigcup p \setminus \bigcap p$, so $b = d$.
:::

::: solution exr:zrel-other-pair
Let $\{a, \{a, b\}\} = \{c, \{c, d\}\}$.

First we show $a = c$. If $a \ne c$, then $a \in \{c, \{c, d\}\}$ gives $a = \{c, d\}$, and $c \in \{a, \{a, b\}\}$ gives $c = \{a, b\}$. Then $c \in a$ and $a \in c$. This loop is forbidden by @thm:zfc-no-self-member.

So $a = c$, and $\{a, \{a, b\}\} = \{a, \{a, d\}\}$. The element $\{a, b\}$ of the left side is $a$ or $\{a, d\}$. If $\{a, b\} = a$, then $a \in a$, which is forbidden. So $\{a, b\} = \{a, d\}$. If $b = a$, then $\{a\} = \{a, d\}$ and $d = a = b$. If $b \ne a$, then $b \in \{a, d\}$ gives $b = d$.
:::

::: solution exr:zrel-union-pair
1. $\bigcup p = \{a, b\}$ and $\bigcup \bigcup p = a \cup b$. By @exr:zrel-pair-coordinates, $\bigcap p = \{a\}$, so $\bigcap \bigcap p = a$.
2. $\bigcup \bigcap p = \bigcup \{a\} = a$. If $a \ne b$, then $\bigcup p \setminus \bigcap p = \{b\}$, so $b = \bigcup (\bigcup p \setminus \bigcap p)$.
3. Let $(x, y) \in R$. Then $\{x, y\} \in (x, y) \in R$, so $\{x, y\} \in \bigcup R$, and $x, y \in \bigcup \bigcup R$. Conversely, let $z \in w \in p \in R$. Then $p = (x, y)$ for some $x$ and $y$, and $w$ is $\{x\}$ or $\{x, y\}$. So $z = x \in \operatorname{dom} R$ or $z = y \in \operatorname{ran} R$.
:::

::: solution exr:zrel-transitive-union
The set $x$ is transitive when $z \in y \in x$ implies $z \in x$. This says that each element of $\bigcup x$ is in $x$, so it is the condition $\bigcup x \subseteq x$. It also says that each $y \in x$ is a subset of $x$, so it is the condition $x \subseteq \mathcal{P}(x)$.

Let $x$ be transitive. An element $y$ of $S(x) = x \cup \{x\}$ is in $x$ or equal to $x$. In the first case $y \subseteq x \subseteq S(x)$, and in the second case $y = x \subseteq S(x)$. So $S(x)$ is transitive. Next let $y \in \mathcal{P}(x)$ and $z \in y$. Then $z \in x$, so $z \subseteq x$ since $x$ is transitive, and $z \in \mathcal{P}(x)$. So $\mathcal{P}(x)$ is transitive.

The set $T = \{n \in \omega : n \text{ is transitive}\}$ contains $0 = \emptyset$, and it contains $S(n)$ when it contains $n$. So $T = \omega$ by @thm:zrel-omega-induction.
:::

::: solution exr:zrel-no-self-member-nat
Let $A = \{n \in \omega : n \notin n\}$. Then $0 \in A$, since $0 = \emptyset$ has no elements. Let $n \in A$, and suppose that $S(n) \in S(n) = n \cup \{n\}$. Then $S(n) = n$ or $S(n) \in n$. If $S(n) = n$, then $n \in S(n) = n$. If $S(n) \in n$, then $S(n) \subseteq n$, since $n$ is transitive, and $n \in S(n)$ gives $n \in n$. Both cases contradict $n \in A$. So $S(n) \in A$, and $A = \omega$.

The proof that each natural is transitive is an induction with the step of @exr:zrel-transitive-union. It does not use foundation.
:::

::: solution exr:zrel-codes
1. The codes of $0$ to $4$ are $0$, $1$, $3$, $11$ and $2059$. The code of $5$ is $2059 + 2^{2059}$. Since $2059 \log_{10} 2 \approx 619.8$, it has $620$ decimal digits.
2. If $a \ne b$, the code of $(a, b)$ is $2^{2^{c(a)}} + 2^{2^{c(a)} + 2^{c(b)}}$, and the code of $(a, a)$ is $2^{2^{c(a)}}$. So the codes are: $(0, 0)$: $2^1 = 2$; $(0, 1)$: $2^1 + 2^3 = 10$; $(1, 0)$: $2^2 + 2^3 = 12$; $(1, 1)$: $2^2 = 4$; $(0, 2)$: $2^1 + 2^9 = 514$.
3. $c(2) = 3$ and $c(3) = 11$. So $\{2\}$ has code $2^3 = 8$, and $\{2, 3\}$ has code $2^3 + 2^{11} = 2056$. The pair has code $2^8 + 2^{2056}$. Since $2056 \log_{10} 2 \approx 618.9$, it has $619$ decimal digits.
:::

::: solution exr:zrel-recursion-proof
1. For $k = 0$ the domain is $S(0) = \{0\}$, and the only approximation is $f_0 = \{(0, a)\}$. Now let $f_k$ be the only approximation with domain $S(k)$, and let $h = f_k \cup \{(S(k), g(f_k(k)))\}$. Since $S(k) \notin S(k)$, $h$ is a function with domain $S(S(k))$. It satisfies the rule at $j \in k$, where it agrees with $f_k$, and at $j = k$ by its definition. So $h$ is an approximation. If $h'$ is another approximation with domain $S(S(k))$, then $h' \restriction S(k)$ is an approximation with domain $S(k)$. So $h' \restriction S(k) = f_k$, and $h'(S(k)) = g(h'(k)) = g(f_k(k))$. So $h' = h$.
2. Let $h$ and $h'$ have the domains $S(j)$ and $S(k)$ with $j \le k$. Then $S(j) \subseteq S(k)$ by @prop:zrel-order-membership. The restriction $h' \restriction S(j)$ is an approximation with domain $S(j)$, so it is $h$ by part 1. So $h \subseteq h'$.
3. Each approximation is a subset of $\omega \times X$, so separation gives $H = \{h \in \mathcal{P}(\omega \times X) : h \text{ is an approximation}\}$. Let $f = \bigcup H$. If $(n, y)$ and $(n, y')$ are in $f$, they come from two approximations, and these agree at $n$ by part 2. So $f$ is a function. Its domain is $\omega$, since $n$ is in the domain of $f_n$. The rules hold: $f(0) = f_0(0) = a$, and $f(S(n)) = f_{S(n)}(S(n)) = g(f_{S(n)}(n)) = g(f(n))$. If $f'$ also satisfies the two rules, the set $\{n \in \omega : f(n) = f'(n)\}$ is inductive, so $f' = f$.
:::

::: solution exr:zrel-subset-member
Let $m \subsetneq n$. The order is total, so $m < n$, $m = n$ or $n < m$. The case $m = n$ is excluded. If $n < m$, then $n \in m$ by @prop:zrel-order-membership, so $n \in m \subseteq n$ and $n \in n$. This contradicts @thm:zfc-no-self-member. So $m < n$, and $m \in n$ by @prop:zrel-order-membership.
:::

::: solution exr:zrel-transitive-subsets
1. Let $m \in n \in \omega$. Since $\omega$ is transitive (@prop:zrel-nat-transitive), $m \in \omega$.
2. Let $X \ne \omega$. Then $\omega \setminus X$ is not empty, and it has a least element $n$ by @prop:zrel-omega-well-ordered. If $m \in n$, then $m < n$, so $m \in X$ by the choice of $n$. So $n \subseteq X$. Now let $m \in X$. Then $m \ne n$, since $n \notin X$. If $n < m$, then $n \in m \subseteq X$, since $X$ is transitive, and $n \in X$ is false. So $m < n$ and $m \in n$. So $X \subseteq n$, and $X = n$.
3. Each natural $n$ is transitive, and $n \subseteq \omega$ since $\omega$ is transitive. Also $n \ne \omega$, since $n \in \omega$ and $n \notin n$. Conversely, part 2 shows that a transitive set $x \subseteq \omega$ with $x \ne \omega$ is in $\omega$.
:::

::: solution exr:zrel-finite-sequences
1. Let $f \colon n \to \omega$ with $n \in \omega$. Then $n \subseteq \omega$, so $f \subseteq n \times \omega \subseteq \omega \times \omega$. "$f$ is a function from some $n \in \omega$ to $\omega$" is a formula with the parameter $\omega$. So separation gives $\omega^{<\omega} = \{f \in \mathcal{P}(\omega \times \omega) : \exists n \in \omega \; f \text{ is a function from } n \text{ to } \omega\}$.
2. For each $n \in \omega$ there is exactly one set $y = \omega^n$, by @prop:zrel-functions-set. Replacement gives the set $\{\omega^n : n \in \omega\}$, and union gives $\omega^{<\omega} = \bigcup \{\omega^n : n \in \omega\}$.
3. The domain $n$ is a subset of $2$, so $n$ is $0$, $1$ or $2$, and the values are in $2$. There are seven sequences: $\emptyset$; $\{(0, 0)\}$ and $\{(0, 1)\}$; and $\{(0, i), (1, j)\}$ for the four choices of $i, j \in 2$.
:::

::: solution exr:zrel-kuratowski-order
1. No member contains $x$ and not $x$, so $x < x$ is false. Distinct $x$ and $y$ are comparable by (b). For transitivity, let $x < y$ by a member $Y$ with $y \in Y$ and $x \notin Y$, and $y < z$ by a member $Z$ with $z \in Z$ and $y \notin Z$. By (a), $Y \subseteq Z$ or $Z \subseteq Y$. The first case is impossible, since $y \in Y \setminus Z$. So $Z \subseteq Y$. Then $x \notin Z$ and $z \in Z$, so $x < z$.
2. Let $F_x = \{y \in M : x \le y\}$. If $x \le x'$, then $F_{x'} \subseteq F_x$, so any two final segments are comparable, which is (a). If $x < y$, then $F_y$ contains $y$ and not $x$, which gives (b) and shows that $x < y$ in the new order. Conversely, let $F_z$ contain $y$ and not $x$. Then $z \le y$, and $z \le x$ is false, so $x < z$ since the order is total. So $x < z \le y$.
3. $\{\{a, b\}, \{a\}\} = \{\{a\}, \{a, b\}\} = (a, b)$. With $a < b$ the initial segments are $\{y : y \le a\} = \{a\}$ and $\{y : y \le b\} = \{a, b\}$.
:::

::: solution exr:zrel-dedekind-chains
1. The map $s$ is injective, and $0 \notin s[\omega]$, by @thm:zrel-omega-peano. A chain that contains $0$ is a set $K \subseteq \omega$ with $0 \in K$ and $s[K] \subseteq K$, which is an inductive subset of $\omega$. By @def:zrel-omega each inductive set contains $\omega$, so $K = \omega$. So the chain of $\{0\}$ is $\omega$. The definition of $\omega$ takes the intersection of all inductive sets, while Dedekind intersects the chains inside one given set.
2. Let $\varphi \colon S \to S$ be injective, and let $e \in S \setminus \varphi[S]$. Let $N$ be the chain of $\{e\}$ in $S$. The intersection of chains is a chain, so $\varphi[N] \subseteq N$, and $\varphi$ restricted to $N$ is injective with $e \notin \varphi[N]$. A chain $K \subseteq N$ with $e \in K$ is a chain in $S$, so $N \subseteq K$. So $N$ is the chain of $\{e\}$ in $N$ also, and $N$ is a Dedekind system. Conversely, let $N \subseteq S$ be a Dedekind system with $\varphi$ and $e$. Let $\psi$ be $\varphi$ on $N$ and the identity on $S \setminus N$. Then $\psi$ is injective, and $e \notin \psi[S]$. So $S$ is Dedekind infinite.
3. In ZF there is no set of all sets (@thm:zfc-no-universal-set), and "can be an object of thought" is not a formula in $\in$ and $=$. The axiom of infinity takes the place of the argument. It states that an inductive set exists.
:::
