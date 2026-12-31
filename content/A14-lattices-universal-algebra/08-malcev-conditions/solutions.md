---
title: Solutions
---

## Check yourself

::: answer chk:mlc-opening

1. $d = a - b + c$.
2. No: $2 \mathrel{\theta} b$ forces $b = 2$, and $2$ and $0$ lie in different classes of $\varphi$. Yes: $2 \mathrel{\varphi} 1 \mathrel{\theta} 0$.
:::

::: answer chk:mlc-permuting

1. Both are $\varphi$. From $a \mathrel{\theta} a \mathrel{\varphi} c$ we get $\varphi \subseteq \theta \circ \varphi$, and $\theta \circ \varphi \subseteq \varphi \circ \varphi = \varphi$. The same argument works for $\varphi \circ \theta$.
2. $\theta \vee \varphi = \nabla$, since $0 \mathrel{\theta} 1 \mathrel{\varphi} 2$. It is not $\theta \circ \varphi$, since $(2, 0) \notin \theta \circ \varphi$ by @chk:mlc-opening (2).
:::

::: answer chk:mlc-malcev

1. Only for the varieties that satisfy $x \approx y$, whose members have at most one element. Indeed $p = x$ gives $p(x, x, y) = x$, and this must be $y$.
2. $d = a - b + c = 7$. Indeed $7 - 1 = 6$ and $11 - 7 = 4$.
:::

::: answer chk:mlc-n-permutable

1. $(a, c) \in \theta \circ_3 \varphi$ when $a \mathrel{\theta} a_1 \mathrel{\varphi} a_2 \mathrel{\theta} c$ for some $a_1, a_2$. $(a, c) \in \varphi \circ_3 \theta$ when $a \mathrel{\varphi} a_1 \mathrel{\theta} a_2 \mathrel{\varphi} c$ for some $a_1, a_2$.
2. With $p_0 = x$ and $p_3 = z$: $p_0(x, x, y) = x = xy^{-1}y = p_1(x, y, y)$, then $p_1(x, x, y) = xx^{-1}y = y = p_2(x, y, y)$, and $p_2(x, x, y) = y = p_3(x, y, y)$.
:::

::: answer chk:mlc-conditions

1. $r = 1$, $n_1 = 3$ and $k = 2$, with $\Sigma = \{ f_1(x_1, x_1, x_2) \approx x_2, \ f_1(x_1, x_2, x_2) \approx x_1 \}$.
2. Suppose that $\mathsf{V}(A)$ is congruence permutable. By @thm:mlc-malcev it has a Mal'cev term $p$, and $p^A$ keeps the order. Now $(b, a, a) \leq (b, b, a)$ in each place, so $b = p^A(b, a, a) \leq p^A(b, b, a) = a$. This contradicts $a < b$.
:::

::: answer chk:mlc-modular

1. Only the varieties that satisfy $x \approx u$. For $n = 1$ the identity with $i = 0$ reads $x \approx m_0(x, x, u, u) \approx m_1(x, x, u, u) \approx u$. Conversely, in such a variety $m_0 = x$ and $m_1 = u$ are Day terms.
2. If $b = d$, then $a \mathrel{\theta} b = d \mathrel{\theta} c$, so $a \mathrel{\theta} c$. With $a \mathrel{\varphi} c$ this gives $(a, c) \in \theta \wedge \varphi \subseteq \psi$.
:::

::: answer chk:mlc-abelian

1. Let $B$ be a subalgebra of an abelian algebra $A$. By @prop:hsp-term-preserved (4), each $t^B$ is the restriction of $t^A$. So @eq:mlc-term-condition for elements of $B$ is a case of the condition for $A$.
2. No. By induction on terms, each term operation of $(\mathbb{Z}/3, x - y + z)$ has the form $k_1 x_1 + \dots + k_n x_n$ with $k_1 + \dots + k_n \equiv 1 \pmod 3$. For $x + y$ the sum is $2$.
:::

::: answer chk:mlc-next

1. Yes, for each $n \geq 2$. The variety is congruence permutable (@ex:mlc-boolean), and @exr:mlc-n-plus-one passes from $n$ to $n + 1$.
2. The variety of lattices (@sec:mlc-modular).
:::

::: solution exr:mlc-ideals
If $a - b \in I$ and $b - c \in J$, then $a - c = (a - b) + (b - c) \in I + J$. Conversely, let $a - c = i + j$ with $i \in I$ and $j \in J$. Put $b = a - i$. Then $a - b = i \in I$ and $b - c = j \in J$. So $\theta_I \circ \theta_J = \theta_{I+J}$. Since $I + J = J + I$, the same holds for $\theta_J \circ \theta_I$. By @prop:mlc-join, $\theta_I \vee \theta_J = \theta_I \circ \theta_J = \theta_{I+J}$.
:::

::: solution exr:mlc-unary
Let $\theta \in \operatorname{Con} A$. Applying $s$ again and again gives $a + k \mathrel{\theta} b + k$ for all $k$ when $a \mathrel{\theta} b$. So $a \mathrel{\theta} b$ exactly when $a - b \mathrel{\theta} 0$. Let $H = 0/\theta$. If $a, b \in H$, then $a + b \mathrel{\theta} 0 + b = b \mathrel{\theta} 0$, and $0 = a - a \mathrel{\theta} -a$. So $H$ is a subgroup, and $\theta$ is the congruence of the group $\mathbb{Z}/n$ with class $H$ at $0$ (@exr:alc-group-class). Conversely, each group congruence respects $a \mapsto a + 1$. So $\operatorname{Con} A$ is the congruence lattice of the group $\mathbb{Z}/n$, whose members permute by @ex:mlc-groups-rings.

A term in $x, y, z$ is a variable with $s$ applied $k$ times, by induction on terms. Suppose that $p^A$ were a Mal'cev operation. If $p^A = s^k(x)$, then $p^A(0, 0, y) = k$ for all $y$, but it must be $y$. If $p^A$ is $s^k(y)$ or $s^k(z)$, then $p^A(x, 0, 0) = k$ for all $x$, but it must be $x$. Since $n \geq 2$, both fail. A Mal'cev term of $\mathsf{V}(A)$ would give a Mal'cev term operation of $A$, so $\mathsf{V}(A)$ is not congruence permutable by @thm:mlc-malcev.
:::

::: solution exr:mlc-n5
Let $\theta \subseteq \varphi$. As in @chk:mlc-permuting (1), $\theta \circ \varphi = \varphi = \varphi \circ \theta$.

By @ex:alc-n5-congruences, $\operatorname{Con} N_5 = \{\Delta, \alpha, \beta, \gamma, \nabla\}$ with $\alpha \subseteq \beta$ and $\alpha \subseteq \gamma$. Only $\beta$ and $\gamma$ are not comparable. Each class of $\beta$ meets each class of $\gamma$: $\{0, a, b\}$ meets $\{0, c\}$ in $0$ and $\{a, b, 1\}$ in $a$, and $\{c, 1\}$ meets them in $c$ and in $1$. So for all $u, w$ there is $v$ with $u \mathrel{\beta} v \mathrel{\gamma} w$, and also $v'$ with $u \mathrel{\gamma} v' \mathrel{\beta} w$. Hence $\beta \circ \gamma = \nabla = \gamma \circ \beta$.

The sublattice $\{0, a, 1\}$ is a chain with three elements, and its congruences do not all permute (@ex:mlc-chain-three). It lies in $\mathsf{S}(N_5) \subseteq \mathsf{V}(N_5)$.
:::

::: solution exr:mlc-partitions
The equivalence relations on $\{1, 2, 3\}$ are $\Delta$, $\nabla$, and the three relations $\alpha_1 = \{1, 2\}\{3\}$, $\alpha_2 = \{1, 3\}\{2\}$ and $\alpha_3 = \{2, 3\}\{1\}$. Each two of the $\alpha_i$ meet in $\Delta$, and their join is $\nabla$, since it joins all three points. So the lattice is $M_3$, which is modular by @sec:mdi-modular-law.

Now $2 \mathrel{\alpha_1} 1 \mathrel{\alpha_2} 3$, so $(2, 3) \in \alpha_1 \circ \alpha_2$. A path $2 \mathrel{\alpha_2} v \mathrel{\alpha_1} 3$ needs $v = 2$, since $\{2\}$ is a class of $\alpha_2$. But $(2, 3) \notin \alpha_1$. For an algebra with no operations, each equivalence relation is a congruence. So the set $\{1, 2, 3\}$ is a member of the variety of sets that is not congruence permutable.
:::

::: solution exr:mlc-semilattice
Let $\theta = \{0, 1\}\{2\}$ and $\varphi = \{0\}\{1, 2\}$. Each is the kernel of a map onto $(\{0, 1\}, \min)$ that keeps the order, and such a map keeps $\min$. As in @ex:mlc-chain-three, $(0, 2) \in \theta \circ \varphi$ and $(0, 2) \notin \varphi \circ \theta$.

Suppose that the semilattices were $n$-permutable. Take terms $p_0, \dots, p_n$ as in @thm:mlc-hagemann-mitschke, and read them in $S = (\{0, 1\}, \min)$, a semilattice. Each term operation of $S$ keeps the order, by induction on terms. We show $p_i(1, 1, 0) = 1$ by induction on $i$. For $i = 0$, $p_0 = x$. If $p_i(1, 1, 0) = 1$, then @eq:mlc-hm with $x = 1$ and $y = 0$ gives $p_{i+1}(1, 0, 0) = p_i(1, 1, 0) = 1$. So $p_{i+1}(1, 1, 0) \geq p_{i+1}(1, 0, 0) = 1$. For $i = n$ this contradicts $p_n(1, 1, 0) = 0$, since $p_n = z$. Kearnes and Kiss state this fact [@kearneskiss2013, p. 166].
:::

::: solution exr:mlc-finite-quasigroup
For $a \in Q$ let $L_a(y) = a \cdot y$. The laws $a \backslash (a \cdot y) = y$ and $a \cdot (a \backslash y) = y$ show that $L_a$ is a permutation of $Q$, with inverse $y \mapsto a \backslash y$. The permutations of $Q$ form a group of order $n!$, so $L_a^{n!}$ is the identity by Lagrange's theorem. So $a \backslash b = L_a^{-1}(b) = L_a^{n! - 1}(b)$. In the same way $R_a(y) = y \cdot a$ has the inverse $y \mapsto y / a$, so $b / a = (\cdots ((b \cdot a) \cdot a) \cdots ) \cdot a$, with $n! - 1$ copies of $a$.

Put these terms for $\backslash$ and $/$ into the term $p$ of @prop:mlc-quasigroup. By induction on terms, the result is a term $q$ whose only operation symbol is $\cdot$, with $q^{(Q, \cdot)} = p^Q$. This is a Mal'cev operation. Freese and McKenzie give this exercise [@freesemckenzie1987, Exercise 1, p. 19].
:::

::: solution exr:mlc-compatible
Let $p$ be a term with $p^A$ a Mal'cev operation. A subuniverse of $A^2$ is closed under $p^{A^2}$, which acts in each place by @prop:hsp-term-preserved (3) and (4). Let $(a, b) \in R$. With $(a, a), (b, b) \in R$,
$$ \bigl( p^A(a, a, b), \ p^A(a, b, b) \bigr) = (b, a) \in R . $$
Let $(a, b), (b, c) \in R$. With $(b, b) \in R$,
$$ \bigl( p^A(a, b, b), \ p^A(b, b, c) \bigr) = (a, c) \in R . $$
So $R$ is reflexive, symmetric and transitive. It respects the operations, since it is a subuniverse of $A^2$. So $R \in \operatorname{Con} A$.
:::

::: solution exr:mlc-boolean-four
A Mal'cev operation $f$ has $f(a, a, b) = b$ and $f(a, b, b) = a$. This fixes $f$ at the six points $000, 001, 110, 111, 011, 100$, with the values $0, 1, 0, 1, 0, 1$. The two points $010$ and $101$ have $x \neq y$ and $y \neq z$, so the values there are free. This gives four operations.

A join of conjunctions of the letters $x, y, z$ and their complements takes the value $1$ exactly at the points that one conjunction describes. Let $q = (x' \wedge y' \wedge z) \vee (x \wedge y' \wedge z') \vee (x \wedge y \wedge z)$, true at $001$, $100$ and $111$. Then the four operations are $q$, $q \vee (x \wedge y' \wedge z)$, $q \vee (x' \wedge y \wedge z')$, and $q \vee (x \wedge y' \wedge z) \vee (x' \wedge y \wedge z')$. The term of @ex:mlc-boolean is the second, by its table: it takes the value $1$ at $101$ and $0$ at $010$.
:::

::: solution exr:mlc-latin-squares
The program in `examples/A14/malcev` does this. A Latin square of order $3$ has a first row that is one of the $6$ permutations of $0, 1, 2$. Its second row has no entry equal to the entry above it, so it is one of the $2$ cyclic shifts of the first row. The third row is then fixed. So there are $6 \cdot 2 = 12$ Latin squares, and the program finds the same number.

For each square, the program computes the ternary term operations as the subalgebra of $A^{A^3}$ generated by the projections (@prop:hsp-locally-finite). It finds a Mal'cev operation among them in each case, as @exr:mlc-finite-quasigroup predicts.
:::

::: solution exr:mlc-n-plus-one
The relational product is associative, and $\theta \circ \theta = \theta$. The product $\theta \circ_{n+1} \varphi$ has the factor $\theta$ followed by $\varphi \circ_n \theta$. So
$$ \theta \circ_{n+1} \varphi = \theta \circ (\varphi \circ_n \theta) = \theta \circ (\theta \circ_n \varphi) = \theta \circ_n \varphi . $$
In the same way $\varphi \circ_{n+1} \theta = \varphi \circ_n \theta$. These two are equal, so $A$ is $(n+1)$-permutable. By induction, $\theta \circ_k \varphi = \theta \circ_n \varphi$ for all $k \geq n$. Also $\theta \circ_k \varphi \subseteq \theta \circ_{k+1} \varphi$ for all $k$: repeat the last point of a path. So the union of all $\theta \circ_k \varphi$ is $\theta \circ_n \varphi$, and it is $\theta \vee \varphi$ by @sec:mlc-n-permutable.

Let $p_0, \dots, p_n$ satisfy @eq:mlc-hm. Put $q_i = p_i$ for $i \leq n$ and $q_{n+1} = z$. For $i < n$ the identities are those of the $p_i$. For $i = n$, $q_n(x, x, y) = y = q_{n+1}(x, y, y)$, since $p_n = z$.
:::

::: solution exr:mlc-implication
By @ex:mlc-implication, the four sides are $p_1(x, y, y) = x$, $p_1(x, x, y) = p_2(x, y, y) = x \vee y$ and $p_2(x, x, y) = y$. Direct computation with $a \to b = a' \vee b$ gives:

| $x y$ | $p_1(x, y, y)$ | $p_1(x, x, y)$ | $p_2(x, y, y)$ | $p_2(x, x, y)$ |
|---|---|---|---|---|
| $00$ | $0$ | $0$ | $0$ | $0$ |
| $01$ | $0$ | $1$ | $1$ | $1$ |
| $10$ | $1$ | $1$ | $1$ | $0$ |
| $11$ | $1$ | $1$ | $1$ | $1$ |

So $x \approx p_1(x, y, y)$, $p_1(x, x, y) \approx p_2(x, y, y)$ and $p_2(x, x, y) \approx y$ hold.

In $(\mathbf{2}_\to)^2$, we have $e_1 \to e_2 = e_2$, $e_2 \to e_1 = e_1$, $e_i \to e_i = 1$, $v \to 1 = 1$ and $1 \to v = v$. So $B = \{e_1, e_2, 1\}$ is a subuniverse. Let $\theta$ and $\varphi$ be the kernels of the two projections, restricted to $B$. Their classes are $\{e_1, 1\}, \{e_2\}$ and $\{e_2, 1\}, \{e_1\}$. Then $e_1 \mathrel{\theta} 1 \mathrel{\varphi} e_2$. A path $e_1 \mathrel{\varphi} v \mathrel{\theta} e_2$ needs $v = e_1$, but $(e_1, e_2) \notin \theta$. So $B \in \mathsf{V}(\mathbf{2}_\to)$ is not congruence permutable, while $\mathsf{V}(\mathbf{2}_\to)$ is $3$-permutable by @thm:mlc-hagemann-mitschke.
:::

::: solution exr:mlc-reflexive
($\Rightarrow$) By @thm:mlc-malcev, $\mathcal{V}$ has a Mal'cev term $p$, so $p^A$ is a Mal'cev operation on each $A \in \mathcal{V}$. By @exr:mlc-compatible, each such subuniverse is a congruence, so it is symmetric.

($\Leftarrow$) Let $F = F_{\mathcal{V}}(\{x, y\})$, which lies in $\mathcal{V}$ (@thm:hsp-free-universal (1)). Let $R$ be the subuniverse of $F^2$ generated by $(\bar{x}, \bar{x})$, $(\bar{x}, \bar{y})$ and $(\bar{y}, \bar{y})$. Each element of $F$ is $\bar{t} = t^F(\bar{x}, \bar{y})$ for a term $t$ in $x, y$. By @prop:hsp-term-preserved (3), $(\bar{t}, \bar{t}) = t^{F^2}((\bar{x}, \bar{x}), (\bar{y}, \bar{y})) \in R$. So $R$ contains all pairs $(a, a)$, and by hypothesis it is symmetric. Hence $(\bar{y}, \bar{x}) \in R$.

By @prop:hsp-term-preserved (5), $(\bar{y}, \bar{x}) = h(t)$ for a term $t$ and a homomorphism $h$ that sends each variable to one of the three generators. Rename each variable as $x$, $y$ or $z$, according to its generator. This gives $p \in T(\{x, y, z\})$ with
$$ (\bar{y}, \bar{x}) = p^{F^2}\bigl( (\bar{x}, \bar{x}), (\bar{x}, \bar{y}), (\bar{y}, \bar{y}) \bigr) = \bigl( p^F(\bar{x}, \bar{x}, \bar{y}), \ p^F(\bar{x}, \bar{y}, \bar{y}) \bigr) . $$
By @eq:mlc-substitute, the terms $p(x, x, y)$ and $y$ have the same image in $F$, and so do $p(x, y, y)$ and $x$. By @prop:hsp-free-identities, $\mathcal{V} \models p(x, x, y) \approx y$ and $\mathcal{V} \models p(x, y, y) \approx x$. So $p$ is a Mal'cev term, and $\mathcal{V}$ is congruence permutable by @thm:mlc-malcev.
:::

::: solution exr:mlc-goursat
(1) By @thm:mlc-malcev, $\mathcal{V}$ has a Mal'cev term $p$. Since $R$ is a subuniverse of $A \times B$, it contains
$$ p^{A \times B}\bigl( (a, b), (a, c), (a', c) \bigr) = \bigl( p^A(a, a, a'), \ p^B(b, c, c) \bigr) = (a', b) . $$

(2) The relation $\alpha$ is reflexive, since each $a$ has some $b$ with $(a, b) \in R$. It is symmetric by its definition. Let $a \mathrel{\alpha} a' \mathrel{\alpha} a''$, with $(a, b), (a', b) \in R$ and $(a', c), (a'', c) \in R$. By (1) applied to $(a', b), (a', c), (a'', c)$, we get $(a'', b) \in R$, so $a \mathrel{\alpha} a''$. Let $f$ be a basic operation of arity $k$, and let $a_i \mathrel{\alpha} a'_i$ with $(a_i, b_i), (a'_i, b_i) \in R$. Since $R$ is a subuniverse, $(f(a), f(b))$ and $(f(a'), f(b))$ lie in $R$, where $a$, $a'$ and $b$ are the tuples. So $f(a) \mathrel{\alpha} f(a')$, and $\alpha \in \operatorname{Con} A$. For $\beta$, the same argument works. For transitivity, let $(a, b), (a, b'), (a', b'), (a', b'') \in R$. Then (1) applied to $(a, b), (a, b'), (a', b')$ gives $(a', b) \in R$, so $b \mathrel{\beta} b''$.

(3) Let $h(a/\alpha) = b/\beta$ when $(a, b) \in R$. Each $a$ has such a $b$. The value does not depend on the choices. Let $(a, b), (a', b') \in R$ and $a \mathrel{\alpha} a'$, with $(a, c), (a', c) \in R$. By (1) applied to $(a', b'), (a', c), (a, c)$, $(a, b') \in R$. With $(a, b) \in R$ this gives $b \mathrel{\beta} b'$. The map is onto, since each $b$ has some $a$. It is one-to-one: let $(a, b), (a', b') \in R$ with $b \mathrel{\beta} b'$, say $(d, b), (d, b') \in R$. By (1) applied to $(d, b'), (d, b), (a, b)$, $(a, b') \in R$, so $a \mathrel{\alpha} a'$. For a basic operation $f$ and pairs $(a_i, b_i) \in R$, also $(f(a), f(b)) \in R$. So $h$ is a homomorphism, and a bijective homomorphism is an isomorphism.

If $(a, b) \in R$, then $h(a/\alpha) = b/\beta$ by definition. Conversely, let $h(a/\alpha) = b/\beta$. Take $b'$ with $(a, b') \in R$. Then $b \mathrel{\beta} b'$, say $(d, b), (d, b') \in R$. By (1) applied to $(d, b), (d, b'), (a, b')$, $(a, b) \in R$.
:::

::: solution exr:mlc-one-step
Let $S$ be the set of the pairs $(f(a), f(b))$. The constant polynomials give $(c, c) \in S$ for all $c$. Let $g$ be a basic operation of arity $k$, and let $f_1, \dots, f_k$ be unary polynomials. Then $x \mapsto g(f_1(x), \dots, f_k(x))$ is a unary polynomial: put the terms of the $f_i$ into $g$. So $S$ is a subuniverse of $A^2$ that contains all $(c, c)$. By @exr:mlc-compatible, $S \in \operatorname{Con} A$. The identity polynomial gives $(a, b) \in S$, so $\operatorname{Cg}(a, b) \subseteq S$. Conversely, $S \subseteq \operatorname{Cg}(a, b)$ by @lem:alc-polynomial.

In $C = (\{0, 1, 2\}, \min)$ each unary polynomial is $x$, a constant, or $\min(x, c)$ for some $c$, by induction on terms. Indeed $\min(\min(x, c), d) = \min(x, \min(c, d))$ and $\min(x, x) = x$. The pairs $(f(1), f(2))$ are then $(1, 2)$, the pairs $(c, c)$, and $(\min(1, c), \min(2, c))$, which is $(0, 0)$, $(1, 1)$ or $(1, 2)$. So $(2, 1)$ is not of this form, but it lies in $\operatorname{Cg}(1, 2)$.
:::

::: solution exr:mlc-lean
The tactic `group` normalizes words in a group.

```lean
import Mathlib.Tactic.Group

/-- The Mal'cev term of groups. -/
def malcev {α : Type*} [Group α] (x y z : α) : α := x * y⁻¹ * z

example {α : Type*} [Group α] (x y : α) : malcev x x y = y := by
  unfold malcev
  group

example {α : Type*} [Group α] (x y : α) : malcev x y y = x := by
  unfold malcev
  group
```
:::
