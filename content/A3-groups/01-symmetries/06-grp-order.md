---
title: Powers and orders
---

Turn a square by $90$ degrees four times and it is back where it started. Reflect it twice and it is back too. The number of steps to return is the order of the move. This section defines powers in any group, proves the laws of exponents, and computes orders.

## Powers

Let $g$ be an element of a group $G$. Define $g^0 = e$, $g^n = g\,g^{n-1}$ for $n \geq 1$, and $g^{-n} = (g^{-1})^n$ for $n \geq 1$. So $g^n$ is the product of $n$ copies of $g$, and $g^{-n}$ the product of $n$ copies of $g^{-1}$. By @prop:grp-general-associativity the brackets do not matter. In a group written with $+$, the power $g^n$ becomes the [multiple]{.idx} $ng$: so $3g = g + g + g$ and $(-2)g = -g - g$. In $\mathbb{Z}$, the multiple $ng$ is the product of the integers $n$ and $g$.

::: proposition prop:grp-exponent-laws (Laws of exponents)
Let $g$ be an element of a group and $m$, $n$ integers. Then
$$ g^m g^n = g^{m+n}, \qquad (g^m)^n = g^{mn}, \qquad (g^n)^{-1} = g^{-n} . $$
If $gh = hg$, then $(gh)^n = g^n h^n$.
:::

::: proof
First, $g\,g^n = g^{n+1}$ for every integer $n$. For $n \geq 0$ this is the definition. For $n = -k$ with $k \geq 1$, we have $g^{-k} = g^{-1} (g^{-1})^{k-1} = g^{-1} g^{-k+1}$, and multiplying by $g$ on the left gives $g\,g^{-k} = g^{-k+1}$. Multiplying $g\,g^{n-1} = g^n$ on the left by $g^{-1}$ gives $g^{-1} g^n = g^{n-1}$ for every $n$.

Now fix $n$ and prove $g^m g^n = g^{m+n}$ by induction on $m$ upward from $0$ and downward from $0$. For $m = 0$ both sides are $g^n$. If it holds for $m$, then $g^{m+1} g^n = g\,g^m g^n = g\,g^{m+n} = g^{m+n+1}$, and $g^{m-1} g^n = g^{-1} g^m g^n = g^{-1} g^{m+n} = g^{m+n-1}$. Here $g^{m+1} = g\,g^m$ and $g^{m-1} = g^{-1} g^m$ are the first step, applied to $m$.

The first law with $m = -n$ gives $g^n g^{-n} = g^0 = e$, which is the third law. For the second, the case $n \geq 0$ follows by induction on $n$ from the first law: $(g^m)^{n+1} = g^m (g^m)^n = g^m g^{mn} = g^{m(n+1)}$. For $n = -k < 0$, $(g^m)^{-k} = ((g^m)^{-1})^k = (g^{-m})^k = g^{-mk}$.

If $gh = hg$, the factors of $(gh)(gh) \cdots (gh)$ can be moved past each other, and the product is $g^n h^n$ for $n \geq 0$. For $n < 0$ apply this to $g^{-1}$ and $h^{-1}$, which commute as well.
:::

::: lean prop:grp-exponent-laws
:::

::: pitfall pit:grp-power-of-product
In a group that is not abelian, $(gh)^2 = ghgh$ need not equal $g^2 h^2 = gghh$. In $D_3$, $(rs)^2 = e$ since $rs$ is a reflection, but $r^2 s^2 = r^2 \neq e$. @exr:grp-square-of-product shows that $(gh)^2 = g^2 h^2$ for all $g$ and $h$ only when the group is abelian.
:::

## The order of an element

::: definition def:grp-order-of-element (Order of an element)
Let $g$ be an element of a group. If $g^n = e$ for some integer $n \geq 1$, the **order** of $g$ is the smallest such $n$, written $\operatorname{ord}(g)$. If there is no such $n$, then $g$ has infinite order.
:::

::: lean def:grp-order-of-element
:::

Some books write $|g|$ or $o(g)$ for the order. The identity is the only element of order $1$. In $D_n$, the turn $r$ has order $n$, and each reflection has order $2$. In $\mathbb{Z}$ under addition, every nonzero element has infinite order, since $ng \neq 0$ for $n \geq 1$. In $\mathbb{Z}/12$ the element $8$ has order $3$, since $8 + 8 = 4$ and $8 + 8 + 8 = 0$. In $\mathbb{C}^\times$ the number $i$ has order $4$, and $\zeta = \cos(2\pi/n) + i\sin(2\pi/n)$ has order $n$.

::: proposition prop:grp-order-divides (Powers that equal the identity)
Let $g$ have order $n$. Then $g^k = e$ exactly when $n$ divides $k$. More generally $g^a = g^b$ exactly when $a \equiv b \pmod{n}$, so the powers $e, g, \dots, g^{n-1}$ are distinct and every power of $g$ is one of them.
:::

::: proof
Divide $k$ by $n$ (@thm:division-algorithm): $k = qn + t$ with $0 \leq t < n$. Then $g^k = (g^n)^q g^t = g^t$ by @prop:grp-exponent-laws. If $n \mid k$, then $t = 0$ and $g^k = e$. If $g^k = e$, then $g^t = e$ with $0 \leq t < n$, and since $n$ is the smallest positive exponent with $g^n = e$, we get $t = 0$. For the second claim, $g^a = g^b$ exactly when $g^{a-b} = e$, that is, when $n \mid a - b$.
:::

::: lean prop:grp-order-divides
:::

If $g$ has infinite order, the same argument shows that the powers $g^a$ are all distinct: $g^a = g^b$ with $a \neq b$ would give $g^{a-b} = e$, and then $g$ or $g^{-1}$ would have finite order.

::: proposition prop:grp-finite-order (Elements of finite groups)
In a finite group every element has finite order, and the order is at most $|G|$.
:::

::: proof
The $|G| + 1$ powers $g^0, g^1, \dots, g^{|G|}$ lie in $G$, so two of them are equal: $g^a = g^b$ with $0 \leq a < b \leq |G|$. Then $g^{b-a} = e$ with $1 \leq b - a \leq |G|$.
:::

::: lean prop:grp-finite-order
:::

Chapter 2 proves much more: the order of an element divides the order of the group.

## The order of a power

::: proposition prop:grp-order-of-power (The order of a power)
Let $g$ have order $n$, and let $k$ be an integer. Then
$$ \operatorname{ord}(g^k) = \frac{n}{\gcd(n, k)} . $$
In particular $g^k$ has order $n$ exactly when $\gcd(n, k) = 1$.
:::

::: proof
Let $d = \gcd(n, k)$, and write $n = d n'$ and $k = d k'$. Then $\gcd(n', k') = 1$. By @prop:grp-order-divides, $(g^k)^m = g^{km} = e$ exactly when $n \mid km$, that is, when $d n' \mid d k' m$, that is, when $n' \mid k' m$. Since $n'$ and $k'$ are coprime, this holds exactly when $n' \mid m$ (@lem:div-coprime-divides). So the smallest $m \geq 1$ with $(g^k)^m = e$ is $n' = n/d$.
:::

::: lean prop:grp-order-of-power
:::

In $\mathbb{Z}/12$ the element $1$ has order $12$. So the element $k$, which is $k$ times $1$, has order $12/\gcd(12, k)$:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| order | 1 | 12 | 6 | 4 | 3 | 12 | 2 | 12 | 3 | 4 | 6 | 12 |

The elements of order 12 are $1, 5, 7, 11$, the units modulo 12. Each order that occurs divides 12. In $U(15)$, @fig:grp-units-table colours each entry by its order: $1$ has order $1$, the elements $4, 11, 14$ have order $2$, and $2, 7, 8, 13$ have order $4$. For instance $2^2 = 4$, $2^3 = 8$ and $2^4 = 16 = 1$.

## The order of a permutation

A cycle of length $l$ has order $l$: each number in the cycle needs $l$ steps to come back. Two disjoint cycles $c$ and $d$ commute. A number moved by $c$ is fixed by $d$, and $c$ maps it to a number that $d$ also fixes. So $cd$ and $dc$ both send it to $c(x)$. The same holds with $c$ and $d$ exchanged, and numbers moved by neither are fixed by both products.

::: proposition prop:grp-permutation-order (The order of a permutation)
Let $\sigma$ be a product of disjoint cycles of the lengths $l_1, \dots, l_m$. Then $\operatorname{ord}(\sigma) = \operatorname{lcm}(l_1, \dots, l_m)$.
:::

::: proof
Write $\sigma = c_1 c_2 \cdots c_m$. The cycles commute, so $\sigma^k = c_1^k c_2^k \cdots c_m^k$ by @prop:grp-exponent-laws. The power $c_i^k$ moves only numbers of the cycle $c_i$, so $\sigma^k$ agrees with $c_i^k$ on these numbers. Hence $\sigma^k = e$ exactly when $c_i^k = e$ for each $i$, that is, when each $l_i$ divides $k$. The smallest such $k \geq 1$ is the least common multiple (@prop:div-lcm-divides).
:::

::: lean prop:grp-permutation-order
:::

::: algorithm alg:grp-order (The order of a permutation)
1. set $k = 1$ and mark no point as seen
2. for each point $i$ not yet seen
3. | follow $i, \sigma(i), \sigma^2(i), \dots$ until it returns to $i$, marking each point as seen; let $l$ be the number of steps
4. | replace $k$ by $\operatorname{lcm}(k, l) = k l / \gcd(k, l)$
5. return $k$
:::

```go file=examples/A3/perm/perm.go region=order
k := 1
for _, c := range p.Cycles() {
    l := len(c)
    k = k / gcd(k, l) * l // lcm(k, l)
}
return k
```

The cost is $O(n)$ steps to find the cycles, plus one gcd for each cycle. Multiplying $\sigma$ by itself until it returns to $e$ would take $\operatorname{ord}(\sigma)$ products of $n$ steps each, and the order can be huge. In $S_{30}$, the permutation with disjoint cycles of the lengths $2, 3, 5, 7$ and $13$ uses all 30 points and has order $2 \cdot 3 \cdot 5 \cdot 7 \cdot 13 = 2730$.

::: example ex:grp-order-of-permutation (Orders in $S_5$)
The permutation $\sigma = (1\ 3\ 5)(2\ 4)$ of @fig:grp-permutation-arrows has order $\operatorname{lcm}(3, 2) = 6$. Its square $\sigma^2 = (1\ 5\ 3)$ has order $3$, and its cube $\sigma^3 = (2\ 4)$ has order $2$, as @prop:grp-order-of-power predicts: $6/\gcd(6, 2) = 3$ and $6/\gcd(6, 3) = 2$. No element of $S_5$ has order more than $6$, since the lengths of disjoint cycles add up to at most 5.
:::

::: check chk:grp-order
1. Find the orders of $3$ and of $4$ in $\mathbb{Z}/10$.
2. Find the order of $(1\ 2\ 3\ 4)(5\ 6)$ in $S_6$.
3. If $g$ has order 10, what is the order of $g^4$? Of $g^5$?
:::
