---
title: Solutions
---

## Check yourself

::: answer chk:pdec-opening
1. $x^2 y^5 = x \cdot x y^5 \in (x)$, and $x^2 y^5 \in (x^2) \subseteq (x^2, y)$. In $(x^2, xy)$ it is $y^5 \cdot x^2$.
2. Put $y = -3x$. Every element of $(x^2, y + 3x)$ becomes a multiple of $x^2$, while $x$ stays $x$.
3. No. The monomial $xy$ lies in $(x^2, xy)$, but neither $x^2$ nor $y^2$ divides it, so $xy \notin (x^2, y^2)$.
:::

::: answer chk:pdec-primary
1. Yes. Its radical $(x, y)$ is maximal, so @prop:pdec-maximal-radical applies.
2. $((x^2, y) : x)$ contains $x$ and $y$, and not $1$, since $x \notin (x^2, y)$. As $(x, y)$ is maximal, the quotient is $(x, y)$. Next, $y + 1 \notin (x, y)$, so $((x^2, y) : y + 1) = (x^2, y)$ by part 3 of @lem:pdec-colon-primary.
3. No. The ideal $(4, 2x)$ consists of the $f$ with $4 \mid f(0)$ and all other coefficients even. So $2 \cdot x \in (4, 2x)$ and $2 \notin (4, 2x)$, while no $x^n$ lies in it.
:::

::: answer chk:pdec-first-uniqueness
1. No. The ideal $(6)$ is not primary, since $2 \cdot 3 \in (6)$ while $2 \notin (6)$ and no power of $3$ lies in $(6)$. A primary decomposition is $(12) = (4) \cap (3)$.
2. By @eq:pdec-monomial-colon, $((x^3, y) : x^2) = (x, y)$. It is maximal, so it is its own radical.
3. Both $(x^2, y)$ and $(x^2, y + x)$ contain $x^2$, $xy = x(y + x) - x^2$ and $y^2 = (y + x)(y - x) + x^2$, so they contain $(x, y)^2$. Modulo $(x, y)^2$ they are the lines spanned by $y$ and by $y + x$ in the plane of $x$ and $y$, which meet in $0$. So their intersection is $(x, y)^2$, and the minimal form is $(x) \cap (x, y)^2$.
:::

::: answer chk:pdec-associated
1. $\operatorname{Ass} \mathbb{Z}/8 = \{(2)\}$, since the class of $4$ has the annihilator $(2)$ and $(8)$ is $(2)$-primary. For $\mathbb{Z} \oplus \mathbb{Z}/6$, part 1 of @prop:pdec-ass-exact applied to $0 \to \mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}/6 \to \mathbb{Z}/6 \to 0$ bounds the set by $\{(0), (2), (3)\}$. The elements $(1, 0)$, $(0, 3)$ and $(0, 2)$ have these annihilators, so $\operatorname{Ass} = \{(0), (2), (3)\}$.
2. The classes $1$, $x$ and $y^b$ for $b \ge 1$ form a basis of $k[x, y]/(x^2, xy)$. Let $f = c + c' x + g(y)$ with $g(0) = 0$. Then $xf \equiv cx$ and $yf \equiv cy + y g(y)$, so $(x, y) f \subseteq I$ forces $c = 0$ and $g = 0$. The classes are the $c' x$ with $c' \neq 0$.
3. No. By @thm:pdec-zero-divisors and @ex:pdec-ass-xy, the zero divisors are the classes of the elements of $(x) \cup (x, y) = (x, y)$, and $1 + x \notin (x, y)$.
:::

::: answer chk:pdec-embedded
1. For $(x^2, xy)$, the prime $(x)$ is isolated and $(x, y)$ is embedded. For $(xy) = (x) \cap (y)$, both $(x)$ and $(y)$ are isolated, since neither contains the other.
2. Here $y \notin (x)$ and $y \cdot x^2 \in I$, so $x^2$ lies in the component. Conversely, if $sa \in I \subseteq (x^2)$ with $x \nmid s$, then $x^2 \mid a$, since $x$ is prime. So the component is $(x^2)$, and indeed $(x^3, x^2 y) = (x^2) \cap (x^3, y)$.
3. $(12) = (4) \cap (3)$ has the radicals $(2)$ and $(3)$. They are maximal and distinct, so neither contains the other.
:::

::: answer chk:pdec-modules
1. The quotients are $\mathbb{Z}^2/(2\mathbb{Z} \oplus \mathbb{Z}) \cong \mathbb{Z}/2$ and $\mathbb{Z}^2/(\mathbb{Z} \oplus 3\mathbb{Z}) \cong \mathbb{Z}/3$. In $\mathbb{Z}/p$ every zero divisor lies in $(p)$ and kills the module, so the pieces are $(2)$-primary and $(3)$-primary. Neither contains the other, and $\operatorname{Ass}(\mathbb{Z}^2/(2\mathbb{Z} \oplus 3\mathbb{Z})) = \{(2), (3)\}$ by @cor:pdec-modules.
2. The submodules of $\mathbb{Z}/4$ are $0 \subseteq (2) \subseteq \mathbb{Z}/4$, a chain, so two nonzero submodules meet in at least $(2)$, and $0$ is irreducible. In $\mathbb{Z}/6$, $0 = (2) \cap (3)$, so $0$ is not irreducible.
3. In $M/\mathbb{Z}(a, 1)$ we have $(0, 1) \equiv -a (1, 0)$, so the class of $(1, 0)$ generates, with order $2a$. So $M/\mathbb{Z}(a, 1) \cong \mathbb{Z}/2a$, and the piece is primary exactly when $2a$ is a prime power, that is, when $a$ is a power of $2$. The intersection is $0$ for every $a$, since $n(a, 1) = (na, \bar n)$ has $na = 0$ only for $n = 0$. Neither piece contains the other. So the answer is $a = 2^j$ with $j \ge 0$.
:::

::: answer chk:pdec-computing
1. Split $x^2 y$ with $u = x^2$ and $v = y$. The leaves are $(x^2 y, y^2, x^2) = (x^2, y^2)$ and $(x^2 y, y^2, y) = (y)$, so $(x^2 y, y^2) = (y) \cap (x^2, y^2)$.
2. The radicals are $(y)$ and $(x, y)$, so $\operatorname{Ass} = \{(y), (x, y)\}$, and $(x, y)$ is embedded.
3. For $I = 0$, the left side is $(x^2)$ and the right side is $(x) \cap (x) = (x)$. The proof needs $u$ and $v$ to share no variable, so that $u \mid w$ and $v \mid w$ give $uv \mid w$.
:::

## Exercises

::: solution exr:pdec-integers
In $\mathbb{Z}$, $(12) = (4) \cap (3)$. The ideal $(4)$ is $(2)$-primary and $(3)$ is prime, the radicals differ, and neither ideal contains the other. In $k[x]$, $x^3 - x^2 = x^2 (x - 1)$. The ideals $(x^2)$ and $(x - 1)$ are comaximal, since $1 = x^2 - (x + 1)(x - 1)$, so their intersection is their product $(x^3 - x^2)$. The ideal $(x^2)$ is $(x)$-primary by @prop:pdec-maximal-radical, and $(x - 1)$ is prime. In both rings the radicals are distinct maximal ideals, so none is embedded.
:::

::: solution exr:pdec-ass-z12
The class of $a$ has the annihilator $(12 / \gcd(12, a))$. This gives $\mathbb{Z}$ for $a = 0$, then $(12)$ for $a = 1, 5, 7, 11$, then $(6)$ for $a = 2, 10$, then $(4)$ for $a = 3, 9$, then $(3)$ for $a = 4, 8$, and $(2)$ for $a = 6$. The primes are $(2)$ and $(3)$. In general the class of $a$ has the annihilator $(n / \gcd(n, a))$. It is a prime $(p)$ exactly when $n/\gcd(n, a) = p$, which forces $p \mid n$, and for $p \mid n$ the class of $n/p$ works.
:::

::: solution exr:pdec-not-power
The radical of $(x^2, y)$ contains $x$ and $y$, and $(x^2, y) \subseteq (x, y)$, so the radical is the maximal ideal $(x, y)$. So $(x^2, y)$ is primary by @prop:pdec-maximal-radical. If $(x^2, y) = \mathfrak{p}^n$ with $\mathfrak{p}$ prime, then $\mathfrak{p} = \operatorname{rad}(\mathfrak{p}^n) = (x, y)$. For $n = 1$ this fails, since $x \notin (x^2, y)$. For $n \ge 2$ it fails, since $y \notin (x, y)^2$, where every term has degree at least $2$.
:::

::: solution exr:pdec-maximal-radical
1. Let $B$ have exactly one prime $\mathfrak{n}$. It is the nilradical by @cor:prsp-radical-primes and the only maximal ideal. An element outside $\mathfrak{n}$ lies in no maximal ideal, so it is a unit.
2. The primes of $A/\mathfrak{q}$ are the $\mathfrak{p}/\mathfrak{q}$ with $\mathfrak{p} \supseteq \mathfrak{q}$, and each such $\mathfrak{p}$ contains $\operatorname{rad}(\mathfrak{q}) = \mathfrak{m}$, so it equals $\mathfrak{m}$. By part 1 a zero divisor of $A/\mathfrak{q}$, which is not a unit, is nilpotent. In $\mathbb{Z}[x]$, $\mathbb{Z}[x]/(p, x) \cong \mathbb{F}_p$, so $(p, x)$ is maximal. It contains $(p^n, x)$, and its generators have powers in $(p^n, x)$, so it is the radical.
3. Let $ab \in (x^2)$ with $a \notin (x^2)$. If $x \nmid b$, then $x^2 \mid a$, since $x$ is prime in the factorial ring $k[x, y]$. So $x \mid b$ and $b^2 \in (x^2)$. The radical $(x)$ is prime and lies strictly in $(x, y)$.
:::

::: solution exr:pdec-power-not-primary
1. The relation $z^2 = xy$ reduces each monomial to some $x^a y^b$ or $x^a y^b z$, so these classes span $A$. A nonzero multiple $(xy - z^2) G$ has degree at least $2$ in $z$, so no nonzero combination of degree at most $1$ in $z$ lies in $(xy - z^2)$. The relation is homogeneous, so $A$ is graded by degree, and the part of degree $1$ has the basis $x, y, z$. The ideal $\mathfrak{p}^2 = (x^2, xz, z^2)$ is generated in degree $2$, so it lies in the parts of degree at least $2$, and $x \notin \mathfrak{p}^2$.
2. $A/\mathfrak{p} = k[x, y, z]/(x, z, xy - z^2) = k[x, y, z]/(x, z) \cong k[y]$, and $A/(x) = k[x, y, z]/(x, z^2) \cong k[y, z]/(z^2)$.
3. As in the proof, an element $f + zg$ with $f \neq 0$ is not a zero divisor. So every zero divisor lies in $(z)$, and it is nilpotent, since $z^2 = 0$. So $(x)$ is primary, and its radical is the preimage $(x, z) = \mathfrak{p}$ of $(z)$.
:::

::: solution exr:pdec-staircase
1. A monomial lies in $(x^2, y) \cap (x, y^3)$ when a generator of each divides it, hence when their least common multiple does. The least common multiples of the pairs give $x^2$, $x^2 y^3$, $xy$ and $y^3$, so the intersection is $(x^2, xy, y^3) = I$. Next, let $J$ be an ideal such that the ideals of $A/J$ form a chain. If $J = J_1 \cap J_2$, then $J_1 / J$ and $J_2 / J$ are comparable, so $J$ is the smaller of $J_1$ and $J_2$. Now $A/(x^2, y) \cong k[x]/(x^2)$ and $A/(x, y^3) \cong k[y]/(y^3)$, whose ideals form chains by @exr:nart-chain.
2. Put $K = (x + y^2, y^3)$. Then $A/K \cong k[y]/(y^3)$ with $x \mapsto -y^2$, so $K$ is irreducible by part 1. Modulo $K$, $x^2 \equiv y^4 \equiv 0$ and $xy \equiv -y^3 \equiv 0$, so $I \subseteq J \cap K$ with $J = (x^2, y)$. For equality, compare dimensions over $k$. The exact sequence $0 \to A/(J \cap K) \to A/J \oplus A/K \to A/(J + K) \to 0$, with $J + K = (x, y)$, gives $\dim_k A/(J \cap K) = 2 + 3 - 1 = 4$. And $A/I$ has the basis $1, x, y, y^2$. So $I = J \cap K$.
3. The ideal $I$ is $(x, y)$-primary, so its minimal primary decomposition has one piece, $I$ itself, and it is unique. The irreducible decompositions are not unique: $x \in (x, y^3)$, while $x \notin K$, since $x \mapsto -y^2 \neq 0$ in $A/K$. What stays the same is the radical $(x, y)$ of each irreducible piece. The number of the pieces, when none is redundant, is also the same, here two. Noether proved this in general, and we do not prove it here.
:::

::: solution exr:pdec-ass-axes
In $k[x, y]$, $(xy) = (x) \cap (y)$, since $x$ and $y$ are distinct primes of a factorial ring. This is a minimal primary decomposition, so $\operatorname{Ass} = \{(x), (y)\}$ by @prop:pdec-ass-decomposition. The class of $y$ has the annihilator $((xy) : y) = (x)$, and the class of $x$ has $(y)$. By @thm:pdec-zero-divisors the zero divisors of $k[x, y]/(xy)$ are the classes of the $f$ with $x \mid f$ or $y \mid f$, with $0$ among them. For $(x^2, xy)$, @eq:pdec-opening gives $\operatorname{Ass} = \{(x), (x, y)\}$, with the classes of $y$ and of $x$ as witnesses, by @ex:pdec-colon-xy. The zero divisors are the classes in $(x) \cup (x, y) = (x, y)$, the $f$ with $f(0, 0) = 0$.
:::

::: solution exr:pdec-symbolic-square
The class of $y$ in $A/\mathfrak{p} \cong k[y]$ is not $0$, so $y \notin \mathfrak{p}$, and $yx = z^2 \in \mathfrak{p}^2$. So $x \in \mathfrak{p}^{(2)}$. By part 1 of @exr:pdec-power-not-primary, $x \notin \mathfrak{p}^2$. By part 3 of @prop:pdec-power-not-primary, $(x)$ is $\mathfrak{p}$-primary and contains $\mathfrak{p}^2$, so $\mathfrak{p}^{(2)} \subseteq (x)$ by @prop:pdec-symbolic. With $x \in \mathfrak{p}^{(2)}$ this gives $\mathfrak{p}^{(2)} = (x)$. Finally $z \neq 0$ in $A/(x) \cong k[y, z]/(z^2)$, so $z \notin \mathfrak{p}^{(2)}$.
:::

::: solution exr:pdec-variables
A prime contains $\mathfrak{p}^m$ exactly when it contains $\mathfrak{p}$, so $\operatorname{rad}(\mathfrak{p}^m) = \mathfrak{p}$. Let $B = k[x_{r + 1}, \dots, x_n]$. The ideal $\mathfrak{p}^m$ is spanned over $B$ by the monomials in $x_1, \dots, x_r$ of degree at least $m$. So $A/\mathfrak{p}^m$ is a free $B$-module, with the monomials in $x_1, \dots, x_r$ of degree less than $m$ as a basis. Write $f = f_0 + f_1$ with $f_0 \in B$ and $f_1 \in \mathfrak{p}$, so $f_1^m \in \mathfrak{p}^m$. Let $f \notin \mathfrak{p}$ and $fg \in \mathfrak{p}^m$. Then $f_0 \neq 0$ and $f_0^m g \equiv (-f_1)^m g \equiv 0$. Multiplication by $f_0^m \neq 0$ is injective on a free module over the domain $B$, so $g \in \mathfrak{p}^m$. So $\mathfrak{p}^m$ is $\mathfrak{p}$-primary, and $\mathfrak{p}^{(m)} = \mathfrak{p}^m$ by @prop:pdec-symbolic.
:::

::: solution exr:pdec-first-uniqueness
1. $ax \in I$ exactly when $ax \in \mathfrak{q}_i$ for each $i$. If $a^n \in J$ and $a^m \in K$, then $a^{n + m} \in J \cap K$, and the other inclusion holds since $J \cap K$ lies in $J$ and in $K$. Induction covers finite intersections.
2. Let $\mathfrak{p} \supseteq J_1 \cap \dots \cap J_t$, and suppose that $a_i \in J_i \setminus \mathfrak{p}$ for each $i$. Then $a_1 \cdots a_t$ lies in every $J_i$, so in $\mathfrak{p}$, and $\mathfrak{p}$ is not prime. In the theorem this applies to $\mathfrak{p} = \operatorname{rad}(I : x) = \bigcap_{i \in T} \mathfrak{p}_i$.
3. $(x) \subseteq (x, y)$, so $(x) \cap (x, y) = (x)$. Since $(x)$ is prime, $((x) : a)$ is $(x)$ for $a \notin (x)$ and $A$ for $a \in (x)$. So the radicals are $(x)$ and $A$, never $(x, y)$. Condition 1 holds, while condition 2 fails: the piece $(x, y)$ contains the intersection $(x)$ of the others.
:::

::: solution exr:pdec-zero-divisors
1. Let $M \neq 0$. The set of the $\operatorname{Ann}(x)$ with $x \neq 0$ is not empty, and it has maximal elements, since $A$ is Noetherian. They are prime by @prop:pdec-ass-nonempty, so $\operatorname{Ass} M \neq \emptyset$. If $ax = 0$ with $x \neq 0$, then $a \in \operatorname{Ann}(x)$, which lies in a maximal $\operatorname{Ann}(x')$, an associated prime. The other inclusion holds since each element of $\operatorname{Ann}(x)$ kills $x$.
2. The ideal $(x_1^2, x_2^2, \dots)$ is spanned by the monomials with some exponent at least $2$. So the squarefree monomials form a basis of $A$. Each $x_i$ is nilpotent, so every prime contains $\mathfrak{m}$, and $\mathfrak{m}$ is maximal, as $A/\mathfrak{m} \cong k$. Now let $f \neq 0$ involve only $x_1, \dots, x_{N - 1}$. Multiplying its squarefree monomials by $x_N$ gives distinct squarefree monomials, so $x_N f \neq 0$, and $\operatorname{Ann}(f) \neq \mathfrak{m}$. Also $\operatorname{Ann}(0) = A$.
3. The only prime is $\mathfrak{m}$, and it is no annihilator, so $\operatorname{Ass}_A A = \emptyset$ although $A \neq 0$. And $x_1 \neq 0$ is a zero divisor, since $x_1 \cdot x_1 = 0$, but it lies in no associated prime. The ring is not Noetherian, so part 1 does not apply.
:::

::: solution exr:pdec-second-uniqueness
1. We use induction on the number $t$ of primes; $t = 1$ holds. Let $J \subseteq \mathfrak{p}_1 \cup \dots \cup \mathfrak{p}_t$ with $t \ge 2$, and suppose $J$ lies in no $\mathfrak{p}_i$. By induction $J$ lies in no union of $t - 1$ of them. So for each $i$ there is $a_i \in J$ outside every $\mathfrak{p}_j$ with $j \neq i$, and then $a_i \in \mathfrak{p}_i$. Put $a = \sum_i \prod_{l \neq i} a_l \in J$. For each $j$, the terms with $i \neq j$ contain $a_j$, so they lie in $\mathfrak{p}_j$. The term with $i = j$ does not, since $\mathfrak{p}_j$ is prime. So $a$ lies in no $\mathfrak{p}_j$, a contradiction.
2. The element $1$ lies in no prime, and if $s, t \notin \mathfrak{p}_i$, then $st \notin \mathfrak{p}_i$. So $S$ is multiplicative. Next, $\mathfrak{p}_j \cap S = \emptyset$ means $\mathfrak{p}_j \subseteq \bigcup_{\mathfrak{p}_i \in \Sigma} \mathfrak{p}_i$. By part 1 this holds exactly when $\mathfrak{p}_j \subseteq \mathfrak{p}_i$ for some $\mathfrak{p}_i \in \Sigma$, that is, when $\mathfrak{p}_j \in \Sigma$.
3. For $\mathfrak{p}_j \notin \Sigma$ pick $s_j \in \mathfrak{p}_j \cap S$ and $n_j$ with $s_j^{n_j} \in \mathfrak{q}_j$. Let $a \in \bigcap_{\mathfrak{p}_i \in \Sigma} \mathfrak{q}_i$ and $s = \prod_{\mathfrak{p}_j \notin \Sigma} s_j^{n_j} \in S$. Then $sa$ lies in every $\mathfrak{q}_j$, so in $I$. Conversely, let $sa \in I$ with $s \in S$, and $\mathfrak{p}_i \in \Sigma$. Then $sa \in \mathfrak{q}_i$, and no power of $s$ lies in $\mathfrak{q}_i$, so $a \in \mathfrak{q}_i$. For an isolated $\mathfrak{p}_i$, the set $\{\mathfrak{p}_i\}$ is isolated, and this is @thm:pdec-second-uniqueness. For $(x^2, xy)$ the isolated sets are $\emptyset$, $\{(x)\}$ and $\{(x), (x, y)\}$, with the intersections $A$, $(x)$ and $I$.
:::

::: solution exr:pdec-monomial
1. In the proof of @prop:pdec-monomial, each variable has in $uv$ the exponent it has in $u$ or in $v$, so $u \mid w$ and $v \mid w$ give $uv \mid w$. For $I = 0$ and $u = v = x$, the left side $(x^2)$ differs from $(x) \cap (x) = (x)$.
2. Split $xy$ with $u = x$, $v = y$, into $(x, yz)$ and $(y, xz)$. Split $yz$ and $xz$ next: $(x, yz) = (x, y) \cap (x, z)$ and $(y, xz) = (x, y) \cap (y, z)$. To check, $(x, y) \cap (x, z)$ is generated by the least common multiples $x, xz, xy, yz$, so it is $(x, yz)$. Then $(x, yz) \cap (y, z)$ is generated by $xy$, $xz$, $yz$ and $yz$, which gives @eq:pdec-three-lines.
3. The three primes are distinct. Also $(x, z) \cap (y, z) = (xy, z)$ is not inside $(x, y)$, since $z \notin (x, y)$, and the same holds for the other two pieces by symmetry. So the decomposition is minimal. Each prime misses a variable that each other prime contains, so no prime contains another, and all three are isolated.
:::

::: solution exr:pdec-monomial-witness
1. @alg:pdec-monomial gives a minimal decomposition $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ by monomial ideals, with radicals $\mathfrak{p}_i$ generated by variables, by @lem:pdec-monomial-pieces. In the proof of @prop:pdec-ass-decomposition, $\bigcap_{j \neq i} \mathfrak{q}_j$ is a monomial ideal not inside $\mathfrak{q}_i$. So we can take the element called $x_i$ in that proof to be a monomial $w$ of it outside $\mathfrak{q}_i$. Let $N$ be the exponent called $n$ there. Then $\mathfrak{p}_i^{N - 1} w$ is a monomial ideal not inside $I$, so we can take the element $y$ of the proof to be a monomial. The proof gives $(I : y) = \mathfrak{p}_i$, and every associated prime is some $\mathfrak{p}_i$.
2. By @eq:pdec-monomial-colon, $(I : m)$ depends only on the exponents $\max(g_i - m_i, 0)$ of each generator $g$. As $g_i \le L_i$, these do not change when we replace $m_i \ge L_i$ by $L_i$. So $(I : m) = (I : m')$, and $m'$ divides $L$.
3. By parts 1 and 2 every associated prime is some $(I : m)$ with $m \mid L$. Conversely a prime $(I : m)$ is the annihilator of the class of $m$, so it is associated. The monomials that divide $L$ are finite in number.
:::

::: solution exr:pdec-lasker
1. By the Hilbert basis theorem $k[x_1, \dots, x_n]$ and $\mathbb{Z}[x_1, \dots, x_n]$ are Noetherian, since $k$ and $\mathbb{Z}$ are. So A4, @thm:noeth-lasker-noether applies, and @prop:pdec-minimal-exists makes the decomposition minimal.
2. Suppose the older condition, and let $ab \in \mathfrak{q}$ with $a \notin \mathfrak{q}$. Take $J = (a)$ and $K = (b)$. Then $b \in \operatorname{rad}(\mathfrak{q})$. Conversely, let $JK \subseteq \mathfrak{q}$ and $a \in J \setminus \mathfrak{q}$. For $b \in K$, $ab \in \mathfrak{q}$, so some $b^n \in \mathfrak{q}$, and $K \subseteq \operatorname{rad}(\mathfrak{q})$.
3. Let $f = 2g$. Then $f \in (4, x)$ exactly when $4 \mid f(0)$, that is, $2 \mid g(0)$, that is, $g \in (2, x)$. So $(2) \cap (4, x) = 2 (2, x) = (4, 2x)$. The ideal $(2)$ is prime, since $\mathbb{Z}[x]/(2) \cong \mathbb{F}_2[x]$. By part 2 of @exr:pdec-maximal-radical, $(4, x)$ is $(2, x)$-primary. Neither piece contains the other, since $2 \notin (4, x)$ and $x \notin (2)$. The prime $(2, x)$ contains $(2)$, so it is embedded.
:::

::: solution exr:pdec-macaulay
1. The radicals $(x) \subsetneq (x, y)$ of @eq:pdec-opening make $(x, y)$ embedded.
2. The ring $k[x_1, \dots, x_n]$ is factorial, so each $f_i$ generates a prime. Let $ab \in (f_i^{e_i})$ with $a \notin (f_i^{e_i})$. If $f_i \nmid b$, then $f_i^{e_i} \mid a$, which fails. So $f_i \mid b$, $b^{e_i} \in (f_i^{e_i})$, and $(f_i^{e_i})$ is $(f_i)$-primary. A polynomial lies in every $(f_i^{e_i})$ exactly when $f$ divides it, by unique factorization. The product of the $f_j^{e_j}$ with $j \neq i$ lies in the other pieces but not in $(f_i^{e_i})$, so the decomposition is minimal. If $(f_i) \subseteq (f_j)$, then $f_j \mid f_i$, so $i = j$, and no prime is embedded.
3. Let $g = xh \in (y, z)$. Setting $y = z = 0$ gives $x h(x, 0, 0) = 0$, so $h \in (y, z)$. So $(x) \cap (y, z) = x (y, z) = (xy, xz)$. The primes $(x)$ and $(y, z)$ are incomparable, so neither is embedded. But $A/(x) \cong k[y, z]$ has dimension at least $2$, by the chain $0 \subsetneq (y) \subsetneq (y, z)$. And $A/(y, z) \cong k[x]$ has dimension $1$, as its nonzero primes are maximal. So the components, the plane $x = 0$ and the $x$-axis, have different dimensions.
:::

::: solution exr:pdec-compute
The minimal generators are $x^3, x^2 y, x y^2 z, z^2$. Split $x^2 y$ into $(x^2, xy^2 z, z^2)$ and the leaf $(x^3, y, z^2)$. Split $x y^2 z$ in the first into the leaf $(x, z^2)$ and $(x^2, y^2 z, z^2)$. Split $y^2 z$ into the leaves $(x^2, y^2, z^2)$ and $(x^2, z)$. No leaf contains another. The leaves with the variables $x, z$ meet in $(x, z^2) \cap (x^2, z) = (x^2, xz, z^2) = (x, z)^2$. Those with $x, y, z$ meet in $(x^3, y, z^2) \cap (x^2, y^2, z^2) = (x^3, x^2 y, y^2, z^2)$. So $I = (x, z)^2 \cap (x^3, x^2 y, y^2, z^2)$, and $\operatorname{Ass}(A/I) = \{(x, z), (x, y, z)\}$, with $(x, y, z) \supseteq (x, z)$ embedded. For $m = x^2 z \notin I$, @eq:pdec-monomial-colon gives $(I : m) = (x, y, y^2, z) = (x, y, z)$.
:::

::: solution exr:pdec-lean
The library proves the statement as `Ideal.isPrime_radical`.

```lean
import Mathlib

example (R : Type*) [CommRing R] {I : Ideal R} (hI : I.IsPrimary) :
    I.radical.IsPrime := by
  exact Ideal.isPrime_radical hI
```
:::
