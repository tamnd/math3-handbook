---
title: Growth functions
---

::: definition def:grow-function (Growth function)
Let $S$ be a finite symmetric generating set of $G$. The **growth function of a group** $G$ with respect to $S$ is the function $b \colon \mathbb{N} \to \mathbb{N}$ for which $b(n)$ is the number of elements in the ball $B(n) = \{ g \in G : |g| \leq n \}$. We write $b_G$ or $b_S$ if the group or the set must be named.
:::

The function $b$ depends on $S$. For $\mathbb{Z}$ the set $\{ \pm 1 \}$ gives $2n + 1$, and the set $\{ \pm 1, \pm 2 \}$ gives $4n + 1$. We want to compare functions so that such differences vanish.

::: definition def:grow-type (Growth type)
Let $f, g \colon \mathbb{N} \to [0, \infty)$ be nondecreasing. We write $f \lesssim g$ if there is an integer $C \geq 1$ with
$$ f(n) \leq C \, g(Cn) \qquad \text{for all } n \geq 1 . $$ {#eq:grow-type}
If $f \lesssim g$ and $g \lesssim f$, then $f$ and $g$ have the same *growth type*.
:::

The relation is transitive: from $f(n) \leq C g(Cn)$ and $g(n) \leq D h(Dn)$ we get $f(n) \leq CD \, h(CDn)$. For functions $g \geq 1$ it is the same to ask for $f(n) \leq C g(Cn + C) + C$, since $C g(Cn + C) + C \leq 2C g(2Cn)$ for $n \geq 1$. The powers $n^d$ and $n^e$ have different types for $d \neq e$. The functions $2^n$ and $3^n$ have the same type, since $3^n \leq 2^{2n}$.

::: pitfall
The relation $\preceq$ for Dehn functions in @def:wmet-dehn-function allows an extra linear term. Do not use it for growth. With this term the functions $1$ and $n$ are the same, so a finite group and $\mathbb{Z}$ would have the same growth.
:::

::: proposition prop:grow-invariant (Growth and quasi-isometries)
Let $G$ and $H$ be finitely generated groups.

1. If there is a quasi-isometric embedding $G \to H$, then $b_G \lesssim b_H$. So the growth type is a quasi-isometry invariant. It does not depend on the generating set, and a subgroup of finite index has the growth type of the group.
2. If $H$ is a subgroup of $G$, then $b_H \lesssim b_G$.
3. If $Q$ is a quotient of $G$, with the images of the generators of $G$ as generators, then $b_Q(n) \leq b_G(n)$.
:::

::: proof
*1.* Let $f \colon G \to H$ have the integer constants $(L, C)$ with $C \geq 1$, and let $n \geq 1$. For $g \in B_G(n)$ the element $f(1)^{-1} f(g)$ has a length of at most $Ln + C \leq (L + C)n$. If $f(g) = f(g')$, then $d(g, g') \leq LC$ by @eq:qiso-embedding. So at most $b_G(LC)$ elements $g$ have the same image, and
$$ b_G(n) \leq b_G(LC) \cdot b_H((L + C)n) . $$
The other claims follow from @prop:qiso-inverse and @prop:qiso-first.

*2.* Take a finite generating set of $G$ that contains one of $H$. Then $B_H(n) \subseteq B_G(n)$. By part 1 the choice of the sets does not matter.

*3.* The projection maps $B_G(n)$ onto $B_Q(n)$, since each word in the images is the image of a word.
:::

A subgroup of a finitely generated group need not be finitely generated, and then it has no growth function. This will cost us some work in Section 3.4.

## The rate of growth

::: proposition prop:grow-rate (Rate of growth)
For all $m, n \geq 0$ we have $b(m + n) \leq b(m) \, b(n)$. The limit
$$ \lim_{n \to \infty} b(n)^{1/n} = \inf_{n \geq 1} b(n)^{1/n} $$ {#eq:grow-rate}
exists and is at least $1$. If it is more than $1$ for one finite generating set of $G$, then it is more than $1$ for each one.
:::

::: proof
Cut a word of length at most $m + n$ into a word of length at most $m$ and one of length at most $n$. So $B(m + n) \subseteq B(m) B(n)$, and the inequality follows.

Let $\omega$ be the infimum in @eq:grow-rate. It is at least $1$ since $b(n) \geq 1$. Let $\epsilon > 0$, and choose $m \geq 1$ with $b(m)^{1/m} < \omega + \epsilon$. Write $n = qm + r$ with $0 \leq r < m$. Then
$$ b(n) \leq b(m)^q \, b(r) \leq (\omega + \epsilon)^{qm} \, b(m) \leq (\omega + \epsilon)^n \, b(m) , $$
because $\omega + \epsilon > 1$. The $n$-th root of $b(m)$ goes to $1$, so $b(n)^{1/n} < \omega + 2\epsilon$ for all large $n$. It is also at least $\omega$, so the limit is $\omega$. This argument for sequences with $a_{m+n} \leq a_m + a_n$, here $a_n = \log b(n)$, is *Fekete's lemma*.

Let $S$ and $T$ be two generating sets with the rates $\omega_S$ and $\omega_T$. By @prop:wmet-change-generators there is an integer $C \geq 1$ with $b_S(n) \leq b_T(Cn)$ for all $n$. The $n$-th root gives $\omega_S \leq \omega_T^C$. So $\omega_S > 1$ implies $\omega_T > 1$.
:::

::: definition def:grow-polynomial (Polynomial growth)
A finitely generated group $G$ is a **group of polynomial growth** if there are $C, d \geq 0$ with $b(n) \leq C n^d$ for all $n \geq 1$.
:::

::: definition def:grow-exponential (Exponential growth)
A finitely generated group $G$ is a **group of exponential growth** if the limit $\omega$ of @prop:grow-rate is more than $1$. If $\omega = 1$, the group has *subexponential growth*.
:::

By @prop:grow-invariant and @prop:grow-rate both properties do not depend on $S$. The number $\omega$ does. If $\omega > 1$, then $b(n) \geq \omega^n$ for all $n$, since $\omega$ is an infimum. No group grows faster than an exponential function, since $b(n) \leq b(1)^n$. A group of polynomial growth has subexponential growth. Whether there is something between the two is the question of @sec:grow-intermediate.

::: example ex:grow-first-groups (Powers and exponential functions)
In $\mathbb{Z}^2$ there are $4k$ points with $|p| + |q| = k \geq 1$, so $b(n) = 1 + 4(1 + \dots + n) = 2n^2 + 2n + 1$. For $\mathbb{Z}^k$ all points with $|p_i| \leq n/k$ lie in $B(n)$, and all points of $B(n)$ have $|p_i| \leq n$. So the growth type is $n^k$.

In the free group $F_2$ there are $4 \cdot 3^{k-1}$ reduced words of length $k \geq 1$, so $b(n) = 2 \cdot 3^n - 1$ and $\omega = 3$. For $F_k$ the same count gives $\omega = 2k - 1$. This is the largest value that a group with $k$ generators and their inverses can have.
:::

::: example ex:grow-lamplighter (The lamplighter group)
The spheres of $L_2$ have $1, 3, 6, 12, 22, 40, 71, 123, 212$ elements. We show that the rate is $\varphi = \frac{1 + \sqrt5}{2} = 1.618$, a root of $\varphi^2 = \varphi + 1$. The length is known from @prop:wmet-lamplighter-length.

*Lower bound.* Count the elements $(A, w)$ with $w \geq 0$ and $A \subseteq \{ 0, 1, \dots, w \}$. Their length is $|A| + w$. So the number of them of length $m$ is
$$ a_m = \sum_{w=0}^{m} \binom{w + 1}{m - w} , \qquad a_0 = 1 , \quad a_1 = 2 , \quad a_2 = 3 , \quad a_3 = 5 . $$
Pascal's rule gives $a_m = a_{m-1} + a_{m-2}$ for $m \geq 2$. By induction, $\varphi^m \leq a_m \leq \varphi^{m+1}$. So $b(m) \geq a_m \geq \varphi^m$ and $\omega \geq \varphi$.

*Upper bound.* Let $(A, p)$ have the length $k \leq n$, with $l$ and $r$ as in @prop:wmet-lamplighter-length. The width $w = r - l$ satisfies $|A| + w \leq k$. For given $l$ and $p$, the set $A - l$ is one of the sets that we counted. There are at most $n + 1$ values of $l$ and $2n + 1$ values of $p$, so
$$ b(n) \leq (n + 1)(2n + 1) \sum_{m=0}^{n} a_m \leq (2n + 1)^3 \, \varphi^{n+1} . $$
The $n$-th root of the right side goes to $\varphi$. So $\omega = \varphi$.
:::

## Computing the spheres

A program can find $b(n)$ if it can decide when two words are equal. With a normal form for the elements this is easy. The algorithm @alg:wmet-ball keeps the whole ball. For the growth function we need less memory.

::: algorithm alg:grow-spheres (Sizes of the spheres)
*Input:* a normal form for the elements of $G$, the product $(g, s) \mapsto gs$ for $s \in S$, and $n$. *Output:* the numbers of elements of length $0, 1, \dots, n$.

1. Let $S_{-1}$ be empty and $S_0 = \{ 1 \}$.
2. For $k = 1, \dots, n$ let $S_k$ be the set of all $gs$ with $g \in S_{k-1}$ and $s \in S$ that are not in $S_{k-1}$ or $S_{k-2}$.
3. Return the sizes of $S_0, \dots, S_n$.
:::

It is correct because an element next to $S_{k-1}$ has the length $k - 2$, $k - 1$ or $k$. Here we use that $S$ is symmetric. The number of products is $|S| \, b(n - 1)$.

```go file=examples/G17/growth/growth.go region=spheres
// Spheres returns the numbers of elements of length 0, 1, ..., n. The
// elements are normal forms, and gens contains the inverse of each of its
// elements. The program keeps only the last two spheres.
func Spheres[E comparable](one E, gens []E, mul func(g, s E) E, n int) []int {
    last, sphere := map[E]bool{}, map[E]bool{one: true}
    sizes := []int{1}
    for k := 1; k <= n; k++ {
        next := map[E]bool{}
        for g := range sphere {
            for _, s := range gens {
                if h := mul(g, s); !last[h] && !sphere[h] {
                    next[h] = true
                }
            }
        }
        last, sphere = sphere, next
        sizes = append(sizes, len(next))
    }
    return sizes
}
```

With this program we found the first three rows of the table in @sec:grow-opening. For $L_2$ it gives $b(16) = 31762$, with $b(16)^{1/16} = 1.911$ and $b(16)/b(15) = 1.651$. The roots go down to $\varphi$ slowly, because the factor before $\varphi^n$ also has an $n$-th root.

::: check chk:grow-functions
1. Which of the functions $n^2$, $5n^2 + 1$, $n^2 \log(n + 1)$, $2^n$ and $n^2 2^n$ have the same growth type?
2. Can the rate of a group be less than $b(5)^{1/5}$? Can it be more?
3. Let $G$ have exponential growth and let $H$ be a subgroup of finite index. Does $H$ have exponential growth?
:::
