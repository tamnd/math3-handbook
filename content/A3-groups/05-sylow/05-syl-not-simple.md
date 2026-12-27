---
title: No simple group of this order
---

A group other than $\{e\}$ is simple when its only normal subgroups are $\{e\}$ and the group itself. Chapter 6 studies simple groups and proves that $A_5$ is one. Here we use the Sylow theorems to show that many orders have no simple group. The method is to count. If $n_p = 1$ for some prime $p$ that divides $|G|$, then the Sylow $p$-subgroup is normal by @cor:syl-normal-iff-unique, and it is neither $\{e\}$ nor $G$ unless $|G|$ is a power of $p$.

Groups of prime power order are settled already. A group of order $p$ is cyclic and simple. A group $G$ of order $p^k$ with $k \geq 2$ is not simple: its center is not $\{e\}$ (@prop:act-p-group-center), and it is normal. If the center is all of $G$, then $G$ is abelian, and a subgroup of order $p$, which exists by Cauchy's theorem, is normal and is neither $\{e\}$ nor $G$.

## Groups of order pq

::: proposition prop:syl-order-pq-cyclic (Groups of order pq)
Let $p < q$ be primes with $p \nmid q - 1$. Every group of order $pq$ is cyclic.
:::

::: proof
By @thm:syl-third, $n_q$ divides $p$ and $n_q \equiv 1 \pmod q$. Since $1 < p < q + 1$, the number $p$ is not congruent to 1 modulo $q$, so $n_q = 1$. In the same way $n_p$ divides $q$, and $q \not\equiv 1 \pmod p$ by the hypothesis, so $n_p = 1$. Let $P = \langle x \rangle$ and $Q = \langle y \rangle$ be the Sylow subgroups, of orders $p$ and $q$. Both are normal. Their intersection is a subgroup of both, so its order divides $p$ and $q$, and $P \cap Q = \{e\}$.

The element $c = xyx^{-1}y^{-1}$ lies in $Q$, since $c = (xyx^{-1}) y^{-1}$ and $Q$ is normal. It lies in $P$, since $c = x (yx^{-1}y^{-1})$ and $P$ is normal. So $c = e$, and $xy = yx$. Then $(xy)^j = x^j y^j$ for every $j$. The order of $xy$ divides $pq$. If $(xy)^p = e$, then $y^p = x^{-p} = e$, so $q$ divides $p$, which is false. If $(xy)^q = e$, then $x^q = y^{-q} = e$, so $p$ divides $q$, which is false. And $xy \neq e$, since $x \notin Q$. So $xy$ has order $pq$, and $G = \langle xy \rangle$.
:::

::: lean prop:syl-order-pq-cyclic
:::

So every group of order $15 = 3 \cdot 5$, $33 = 3 \cdot 11$ or $35 = 5 \cdot 7$ is cyclic. The condition $p \nmid q - 1$ is needed. For $6 = 2 \cdot 3$ we have $2 \mid 2$, and $S_3$ is not cyclic. For $21 = 3 \cdot 7$ we have $3 \mid 6$, and Chapter 7 builds a group of order 21 that is not abelian. In every group of order $pq$ with $p < q$ the first step of the proof still works: $n_q = 1$, so the group is not simple.

## Counting elements

When $n_p > 1$ for every $p$, the counts of elements can still rule out an order. Two distinct subgroups of prime order $p$ meet only in $e$, since their intersection is a subgroup whose order divides $p$. So $n_p$ subgroups of order $p$ hold $n_p (p - 1)$ elements of order $p$.

::: proposition prop:syl-not-simple (No simple group of these orders)
Let $G$ be a group whose order $n$ satisfies $1 < n < 60$ and is not a prime. Then $G$ is not simple.
:::

::: proof
If $n$ is a power of a prime, $G$ is not simple, as shown above. If some prime $p$ that divides $n$ has only $n_p = 1$ allowed by @thm:syl-third, then $G$ is not simple. A check of all orders below 60, by hand or by the program below, leaves six orders: 12, 24, 30, 36, 48 and 56. We take them one by one, and suppose that $G$ is simple, so that $n_p > 1$ for each prime $p$ that divides $n$.

1. $n = 12 = 4 \cdot 3$. Then $n_3 = 4$. Four subgroups of order 3 hold $4 \cdot 2 = 8$ elements of order 3. A Sylow 2-subgroup has 4 elements, none of order 3, so it consists of the 4 other elements. So there is only one, and $n_2 = 1$, a contradiction.
2. $n = 24 = 8 \cdot 3$ or $n = 48 = 16 \cdot 3$. Then $n_2 = 3$. Let $G$ act on its three Sylow 2-subgroups by conjugation. This gives a homomorphism $\rho : G \to S_3$. Its kernel is not $G$, since the action is transitive by @thm:syl-second. It is not $\{e\}$, since $|G| > 6 = |S_3|$. So the kernel is a normal subgroup other than $\{e\}$ and $G$.
3. $n = 36 = 4 \cdot 9$. Then $n_3 = 4$, and the action on the four Sylow 3-subgroups gives a homomorphism $G \to S_4$. As in case 2, its kernel is not $G$, and it is not $\{e\}$, since $36 > 24$.
4. $n = 30 = 2 \cdot 3 \cdot 5$. Then $n_3 = 10$ and $n_5 = 6$. This gives $10 \cdot 2 = 20$ elements of order 3 and $6 \cdot 4 = 24$ elements of order 5. But $20 + 24 = 44 > 30$.
5. $n = 56 = 8 \cdot 7$. Then $n_7 = 8$, which gives $8 \cdot 6 = 48$ elements of order 7. The 8 other elements must form the only Sylow 2-subgroup, as in case 1, so $n_2 = 1$.

Each case ends in a contradiction, so no group of these orders is simple.
:::

The grid of @fig:syl-count-table shows how the orders up to 60 fall. Most orders that are not prime powers have some $p$ with only $n_p = 1$ allowed. Order 60 is the first that the counts and the arguments above leave open, and Chapter 6 shows that $A_5$ is simple.

::: figure fig:syl-count-table {fig=a3-syl-count-table width=0.95}
The orders 1 to 60, in four shades. They mark the primes, the other prime powers, the orders where @thm:syl-third forces $n_p = 1$ for some $p$, and the seven orders 12, 24, 30, 36, 48, 56 and 60 that it leaves open. The proof of @prop:syl-not-simple settles the first six of the open orders. $A_5$ has order 60.
:::

## A sieve for orders

The first step of the proof is mechanical, so a program can do it for all orders up to a bound.

::: algorithm alg:syl-sieve (Orders left open by the third theorem)
Input: a bound $B$. Output: the orders $n \leq B$ that are not prime powers and for which @thm:syl-third allows some $n_p > 1$ for every prime $p$ that divides $n$.

1. For each $n$ from 2 to $B$, find the primes that divide $n$.
2. If there is only one, $n$ is a prime power: skip it.
3. Otherwise, for each such prime $p$, find the allowed counts with @alg:syl-admissible. If for some $p$ the only allowed count is 1, skip $n$.
4. Keep the other $n$.
:::

```go file=examples/A3/sylow/sylow.go region=sieve
for n := 2; n <= bound; n++ {
    ps := Primes(n)
    if len(ps) == 1 {
        continue // a prime power
    }
    left := true
    for _, p := range ps {
        if len(Admissible(n, p)) == 1 {
            left = false // n_p = 1 is forced
            break
        }
    }
    if left {
        open = append(open, n)
    }
}
```

Below 200 the sieve leaves 22 orders (@fig:syl-orders-ruled-out), and the test checks the list. Two of them are the orders of simple groups: 60, of $A_5$, and 168, of $\mathrm{GL}_3(\mathbb{F}_2)$, which is simple as well, though we do not prove it here. For the other 20 orders, finer arguments of the same kind show that no group of that order is simple. Some of them are in the exercises.

::: figure fig:syl-orders-ruled-out {fig=a3-syl-orders-ruled-out width=0.95}
The numbers 0 to 199 in four rows of 50. The 22 orders that @alg:syl-sieve leaves open have tall ticks with their numbers. The orders 60 and 168 of the simple groups $A_5$ and $\mathrm{GL}_3(\mathbb{F}_2)$ are marked. The program in `examples/A3/sylow/` computes the list.
:::

::: check chk:syl-not-simple
1. Why is every group of order 77 cyclic?
2. A group of order 21 has $n_7 = 1$. Is it simple?
3. In case 4 of the proof, why can an element not have order 3 and order 5 at once, so that the two counts do not overlap?
4. Which orders from 100 to 150 does the sieve leave open?
:::
