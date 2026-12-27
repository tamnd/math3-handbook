---
title: Addition, multiplication and order on ℕ
---

In this section $(\mathbb{N}, 0, s)$ is a Peano system, and we define its arithmetic. Each operation comes from the recursion theorem, and each rule comes from a proof by induction. The proofs are short, but read them with care. In each one, the induction runs over one variable, and the other variables stay fixed.

## Addition

Fix $m \in \mathbb{N}$. The recursion theorem (@thm:recursion-theorem) with $X = \mathbb{N}$, $a = m$ and $g = s$ gives exactly one function $n \mapsto m + n$ such that
$$ m + 0 = m, \qquad m + s(n) = s(m + n) \quad \text{for each } n \in \mathbb{N} . $$ {#eq:nq-add}
Doing this for each $m$ defines the sum $m + n$ of any two natural numbers. The second rule says: to add one more step, add the steps you have and then take one more step. Here is $3 + 2$, with $2 = s(1)$ and $1 = s(0)$:
$$ 3 + 2 = s(3 + 1) = s(s(3 + 0)) = s(s(3)) = s(4) = 5 . $$
@fig:addition-recursion shows the table of sums filled in this way, one column after the other.

::: figure fig:addition-recursion {fig=f1-addition-recursion width=0.55}
The sums $m + n$ for $m, n$ from 0 to 4. The shaded column is $m + 0 = m$. Each arrow is one use of the rule $m + s(n) = s(m + n)$: the next cell is the successor of the cell before it. The coloured cells are the computation of $3 + 2$.
:::

With $n = 0$ the second rule gives $m + 1 = m + s(0) = s(m + 0) = s(m)$. So the successor of $m$ is $m + 1$, as in Chapter 7. The rules of @eq:nq-add speak about $m + 0$ and $m + s(n)$, with the step on the right. The next lemma moves the zero and the step to the left.

::: lemma lem:nq-add-left (Zero and successor on the left)
For all $m, n \in \mathbb{N}$:

1. $0 + n = n$;
2. $s(m) + n = s(m + n)$.
:::

::: proof
1. By induction on $n$. For $n = 0$: $0 + 0 = 0$ by @eq:nq-add. If $0 + k = k$, then $0 + s(k) = s(0 + k) = s(k)$.

2. Fix $m$, and use induction on $n$. For $n = 0$: $s(m) + 0 = s(m) = s(m + 0)$. If $s(m) + k = s(m + k)$, then
$$ s(m) + s(k) = s(s(m) + k) = s(s(m + k)) = s(m + s(k)) , $$
where the first and the last steps use @eq:nq-add and the middle step uses the induction hypothesis.
:::

::: lean lem:nq-add-left
:::

::: proposition prop:nat-add-comm (Addition is commutative)
For all $m, n \in \mathbb{N}$, $m + n = n + m$.
:::

::: proof
Fix $m$, and use induction on $n$. For $n = 0$: $m + 0 = m = 0 + m$, by @eq:nq-add and part 1 of @lem:nq-add-left. Assume $m + k = k + m$. Then
$$ m + s(k) = s(m + k) = s(k + m) = s(k) + m , $$
by @eq:nq-add, the induction hypothesis, and part 2 of @lem:nq-add-left.
:::

::: lean prop:nat-add-comm
:::

Addition is also associative: $(k + m) + n = k + (m + n)$. The proof is a short induction on $n$, and it is @exr:nq-add-assoc. From now on we use associativity and commutativity freely, and we drop brackets in sums.

::: proposition prop:nq-add-cancel (Cancellation)
For all $k, m, n \in \mathbb{N}$:

1. if $k + m = k + n$, then $m = n$;
2. if $m + n = 0$, then $m = 0$ and $n = 0$.
:::

::: proof
1. By induction on $k$. For $k = 0$, the claim is $m = n$ by part 1 of @lem:nq-add-left. Assume the claim for $k$, and let $s(k) + m = s(k) + n$. By @lem:nq-add-left, $s(k + m) = s(k + n)$. Since $s$ is injective, $k + m = k + n$, and the induction hypothesis gives $m = n$.

2. Suppose $n \neq 0$. By @lem:nq-zero-or-successor, $n = s(j)$ for some $j$, and then $m + n = s(m + j) \neq 0$, since 0 is not a successor. So $n = 0$, and then $m = m + 0 = 0$.
:::

::: lean prop:nq-add-cancel
:::

Cancellation is the fact that Chapter 6 used to prove that the relation of @def:int-pair is transitive. Now it is proved from the axioms.

## Multiplication

Fix $m$. The recursion theorem with $X = \mathbb{N}$, $a = 0$ and $g(x) = x + m$ gives one function $n \mapsto m \cdot n$ with
$$ m \cdot 0 = 0, \qquad m \cdot s(n) = m \cdot n + m . $$ {#eq:nq-mul}
So multiplication is repeated addition: $2 \cdot 3 = 2 \cdot 2 + 2 = (2 \cdot 1 + 2) + 2 = ((2 \cdot 0 + 2) + 2) + 2 = 6$. We write $mn$ for $m \cdot n$, and as usual multiplication binds more strongly than addition.

::: proposition prop:nq-mul-rules (The rules of multiplication)
For all $k, m, n \in \mathbb{N}$:

1. $0 \cdot n = 0$, $\; s(m) \cdot n = mn + n$, and $1 \cdot n = n$;
2. $k(m + n) = km + kn$;
3. $mn = nm$;
4. $(km)n = k(mn)$;
5. if $mn = 0$, then $m = 0$ or $n = 0$.
:::

::: proof
We prove parts 2 and 5. Part 1 is an induction on $n$ like the proof of @lem:nq-add-left. Part 3 is @exr:nq-mul-comm. Part 4 is an induction on $n$ that uses part 2.

*Part 2.* Fix $k$ and $m$, and use induction on $n$. For $n = 0$: $k(m + 0) = km = km + 0 = km + k \cdot 0$. Assume $k(m + j) = km + kj$. Then
$$ k(m + s(j)) = k \cdot s(m + j) = k(m + j) + k = km + kj + k = km + k \cdot s(j) . $$
The steps use @eq:nq-add, @eq:nq-mul, the induction hypothesis, and @eq:nq-mul again.

*Part 5.* Suppose $m \neq 0$ and $n \neq 0$. By @lem:nq-zero-or-successor, $m = s(a)$ and $n = s(b)$ for some $a, b$. Then
$$ mn = m \cdot s(b) = mb + m = mb + s(a) = s(mb + a) \neq 0 . $$
:::

::: lean prop:nq-mul-rules
:::

## Order

::: definition def:nq-nat-order (The order on ℕ)
For $m, n \in \mathbb{N}$, $m \leq n$ means that $n = m + k$ for some $k \in \mathbb{N}$. We write $m < n$ when $m \leq n$ and $m \neq n$.
:::

::: lean def:nq-nat-order
:::

This is the definition that Chapter 7 gave in words. Now we prove that it has the properties that you expect.

::: proposition prop:nq-nat-order (ℕ is totally ordered)
The relation $\leq$ is a total order on $\mathbb{N}$ (@def:total-order). For all $k, m, n \in \mathbb{N}$:

1. $m < n$ if and only if $s(m) \leq n$;
2. if $m \leq n$, then $m + k \leq n + k$ and $mk \leq nk$.
:::

::: proof
Reflexive: $m = m + 0$. Transitive: if $n = m + k$ and $p = n + l$, then $p = m + (k + l)$. Antisymmetric: if $n = m + k$ and $m = n + l$, then $m + 0 = m + (k + l)$. By cancellation $k + l = 0$, so $k = l = 0$ by @prop:nq-add-cancel, and $m = n$.

Total: fix $m$, and prove by induction on $n$ that $m \leq n$ or $n \leq m$. For $n = 0$: $m = 0 + m$, so $0 \leq m$. Assume that $m \leq n$ or $n \leq m$. There are three cases.

- If $m \leq n$, say $n = m + k$, then $s(n) = m + s(k)$, so $m \leq s(n)$.
- If $n = m$, then $s(n) = m + 1$, so $m \leq s(n)$.
- If $n < m$, then $m = n + k$ with $k \neq 0$. So $k = s(j)$ for some $j$, and $m = n + s(j) = s(n) + j$ by @lem:nq-add-left. So $s(n) \leq m$.

1. If $m < n$, then $n = m + k$ with $k \neq 0$, so $k = s(j)$ and $n = s(m) + j$, as in the third case. Conversely, if $n = s(m) + j$, then $n = m + s(j)$, so $m \leq n$. And $n \neq m$, since $m + s(j) = m + 0$ would give $s(j) = 0$ by cancellation.

2. If $n = m + j$, then $n + k = (m + k) + j$ and $nk = mk + jk$, by part 2 of @prop:nq-mul-rules.
:::

::: lean prop:nq-nat-order
:::

Part 1 says that there is no natural number strictly between $m$ and $s(m)$. In @sec:rationals we meet an order where the opposite holds: between any two numbers there is a third.

::: check chk:nq-arith
1. Compute $2 \cdot 2$ from @eq:nq-mul and @eq:nq-add, step by step, using only $1 = s(0)$, $2 = s(1)$, $3 = s(2)$ and $4 = s(3)$.
2. Where does the proof of @prop:nat-add-comm use part 2 of @lem:nq-add-left?
3. Prove that $m \leq m + n$ for all $m, n$, and that $0 \leq n$ for each $n$.
:::
