---
title: Neither commutative nor cocommutative
---

Group algebras are cocommutative, and functions on a group are commutative. In both cases $S \circ S = 1$ by @thm:hpfm-antipode. Is there a Hopf algebra with $S \circ S \neq 1$? It must be neither commutative nor cocommutative.

## Taft's algebra

Let $n \ge 2$, and let the field $K$ contain a primitive $n$-th root of unity $q$. So $q^n = 1$ and $q^k \neq 1$ for $0 < k < n$. We look for an algebra with a group-like element $g$ of order $n$ and an element $x$ with
$$ g^n = 1 , \qquad x^n = 0 , \qquad g x = q \, x g . $$ {#eq:hpfm-taft-relations}
The third relation moves each $g$ to the right. So each word in $g$ and $x$ is a multiple of some $x^i g^j$, and
$$ (x^i g^j)(x^k g^l) = q^{jk} \, x^{i + k} g^{j + l} . $$ {#eq:hpfm-taft-product}

::: definition def:hpfm-taft (Taft algebra)
The **Taft algebra** $H_{n, q}$ is the vector space with the basis $x^i g^j$, for $0 \le i < n$ and $j \in \mathbb{Z}/n$, and the product @eq:hpfm-taft-product, where $x^{i + k} = 0$ for $i + k \ge n$. For $n = 2$ and $q = -1$ it is *Sweedler's algebra*.
:::

The power $q^{jk}$ is defined for $j \in \mathbb{Z}/n$, since $q^n = 1$. The product is associative: both ways to multiply $x^i g^j$, $x^k g^l$ and $x^r g^s$ give $q^{jk + jr + lr} x^{i + k + r} g^{j + l + s}$. The dimension is $n^2$, and @eq:hpfm-taft-relations holds. If $a$ and $b$ in an algebra $A$ satisfy these relations in place of $g$ and $x$, then $x^i g^j \mapsto b^i a^j$ is a homomorphism $H_{n, q} \to A$, because @eq:hpfm-taft-product follows from the relations.

## A coproduct for x

Let $g$ be group-like. If $x$ were primitive, then $\Delta(x)^n$ would contain the term $n \, x^{n - 1} \otimes x$. It is not 0, since a field with a primitive $n$-th root of unity has $n \neq 0$. We put $g$ at one place:
$$ \Delta(g) = g \otimes g , \qquad \Delta(x) = 1 \otimes x + x \otimes g . $$ {#eq:hpfm-taft-coproduct}
Is $\Delta(x)^n = 0$? The two terms $A = 1 \otimes x$ and $B = x \otimes g$ do not commute. They satisfy $BA = x \otimes gx = q \, x \otimes xg = q AB$. In characteristic $p$ the binomial coefficients in the middle of $(A + B)^p$ vanish. Here a root of unity does the same.

::: lemma lem:hpfm-q-binomial (The binomial theorem at a root of unity)
Let $q$ be a primitive $n$-th root of unity, and let $A$ and $B$ be elements of an algebra over $K$ with $BA = q AB$. Then $(A + B)^n = A^n + B^n$.
:::

::: proof
Expand $(A + B)^m$ into $2^m$ words. To write a word as a multiple of $A^k B^{m - k}$, move each $A$ to the left past the letters $B$ in front of it. Each exchange gives a factor $q$. So
$$ (A + B)^m = \sum_{k = 0}^m c(m, k) \, A^k B^{m - k} , $$
where $c(m, k)$ is the sum over all words with $k$ letters $A$ of $q^r$, and $r$ is the number of pairs of a $B$ and a later $A$.

We count the words with $n + 1$ letters and $k$ letters $A$ in two ways, for $1 \le k \le n$. If the last letter is $A$, then it has $n + 1 - k$ letters $B$ in front of it. If the last letter is $B$, then it is in no pair. If the first letter is $A$, then it is in no pair, and if it is $B$, then it has $k$ later letters $A$. So
$$ q^{n + 1 - k} c(n, k - 1) + c(n, k) = c(n + 1, k) = c(n, k - 1) + q^k c(n, k) . $$
Hence $(1 - q^k) \, c(n, k) = (1 - q^{n + 1 - k}) \, c(n, k - 1)$. For $k = 1$ the right side is 0, since $q^n = 1$. So $c(n, 1) = 0$. For $k = 2, \dots, n - 1$ we get $c(n, k) = 0$ from $c(n, k - 1) = 0$, because $1 - q^k \neq 0$. Only $c(n, 0) = c(n, n) = 1$ remain.
:::

::: theorem thm:hpfm-taft (Taft's algebra)
There is exactly one Hopf algebra structure on the algebra $H_{n, q}$ with @eq:hpfm-taft-coproduct. It has $\varepsilon(g) = 1$, $\varepsilon(x) = 0$, $S(g) = g^{-1}$ and $S(x) = -x g^{-1}$. It is neither commutative nor cocommutative. Moreover $S^2(x) = q x$, and $S$ has order $2n$.
:::

::: proof
The plan: define $\Delta$, $\varepsilon$ and $S$ on $g$ and $x$, check @eq:hpfm-taft-relations for the images, and check the axioms on the generators.

*The coproduct.* We have $\Delta(g)^n = 1$, and $\Delta(x)^n = A^n + B^n = 1 \otimes x^n + x^n \otimes g^n = 0$ by @lem:hpfm-q-binomial. Also
$$ \Delta(g) \Delta(x) = g \otimes gx + gx \otimes g^2 = q \, (g \otimes xg + xg \otimes g^2) = q \, \Delta(x) \Delta(g) . $$
So $\Delta$ extends to a homomorphism $H_{n, q} \to H_{n, q} \otimes H_{n, q}$. The numbers $\varepsilon(g) = 1$ and $\varepsilon(x) = 0$ satisfy the relations too, so $\varepsilon$ is a homomorphism to $K$.

*The laws of a coalgebra.* All maps in @eq:hpfm-comonoid are homomorphisms, so we compare them on $g$ and $x$. For $g$ they hold as in @ex:hpfm-coalgebras. For $x$ both sides of the coassociative law are
$$ 1 \otimes 1 \otimes x + 1 \otimes x \otimes g + x \otimes g \otimes g . $$
The counit laws are $1 \cdot x + 0 \cdot g = x$ and $1 \cdot 0 + x \cdot 1 = x$. So $H_{n, q}$ is a bialgebra.

*The antipode.* Let $a = g^{-1}$ and $b = -x g^{-1}$. We want a linear map $S$ that reverses products, with $S(g) = a$ and $S(x) = b$. For this $a$ and $b$ must satisfy the relations with the order of all products reversed. We have $a^n = 1$. By @eq:hpfm-taft-product the power $b^n$ is a multiple of $x^n = 0$. The third relation becomes $b a = q \, a b$, and it holds: $g^{-1} x = q^{-1} x g^{-1}$ gives $q \, a b = -q \, g^{-1} x g^{-1} = -x g^{-2} = b a$. So $S$ exists. By @lem:hpfm-generators we test the axiom on the generators. For $g$ it is $g^{-1} g = 1 = g g^{-1}$. For $x$ we get
$$ S(1) x + S(x) g = x - x g^{-1} g = 0 , \qquad 1 \cdot S(x) + x S(g) = -x g^{-1} + x g^{-1} = 0 . $$

*Uniqueness.* A homomorphism $\Delta$ is determined by its values on generators. The counit is determined by $\Delta$ (@exr:hpfm-counit), and $S$ by @thm:hpfm-antipode.

*The last claims.* Since $q \neq 1$, we have $gx = q x g \neq xg$. The elements $1 \otimes x$ and $x \otimes 1$ of the basis of the tensor product show that $1 \otimes x + x \otimes g$ is not symmetric. Next,
$$ S^2(x) = -S(x g^{-1}) = -S(g^{-1}) S(x) = g x g^{-1} = q x , \qquad S^2(g) = g . $$
The map $S^2$ preserves products, so $S^{2k}(x^i g^j) = q^{ki} x^i g^j$. This is the identity exactly if $n$ divides $k$. An odd power of $S$ sends $x$ to a multiple of $S(x) = -x g^{-1}$, and this is not $x$. So the order of $S$ is $2n$.
:::

::: example ex:hpfm-sweedler (Sweedler's algebra)
Let $n = 2$ and $q = -1$, in characteristic different from 2. The basis is $1, g, x, gx$ with $g^2 = 1$, $x^2 = 0$ and $xg = -gx$. For instance $x \cdot gx = -g x^2 = 0$ and $gx \cdot g = -g^2 x = -x$. @fig:hpfm-sweedler has all products. The coproducts are
$$ \Delta(x) = 1 \otimes x + x \otimes g , \qquad \Delta(gx) = \Delta(g) \Delta(x) = g \otimes gx + gx \otimes 1 . $$
The antipode is $S(x) = -xg = gx$ and $S(gx) = S(x) S(g) = gx \cdot g = -x$. So $S$ runs through $x \mapsto gx \mapsto -x \mapsto -gx \mapsto x$, a cycle of length 4.
:::

::: figure fig:hpfm-sweedler {fig=f14-hpfm-sweedler width=0.95}
Sweedler's algebra. Left: the multiplication table, with the row as the first factor. The table is not symmetric, since $gx = -xg$: the coloured products change if the two factors change places. Right: the antipode as a rotation of order 4 on the plane of $x$ and $gx$.
:::

The Go program in `examples/F14/hopf` stores such an algebra by its tables. It checks all axioms on the basis and counts the order of $S$.

```go file=examples/F14/hopf/hopf.go region=taft
at := func(i, j int) int { return i*n + j%n } // the place of x^i g^j
h.One[at(0, 0)] = 1
for i := range n {
    for j := range n {
        for k := range n - i { // (x^i g^j)(x^k g^l) = q^(jk) x^(i+k) g^(j+l)
            for l := range n {
                h.Mul[at(i, j)][at(k, l)][at(i+k, j+l)] = power(q, j*k, p)
            }
        }
    }
}
g, x := h.basis(at(0, 1)), h.basis(at(1, 0))
h.extend(at, n,
    h.Tensor(g, g), h.sum(h.Tensor(h.One, x), h.Tensor(x, g)), // Δ(g), Δ(x)
    h.basis(at(0, n-1)), h.scale(p-1, h.basis(at(1, n-1)))) // S(g), S(x)
```

::: check chk:hpfm-taft
1. Compute $c(2, 1)$ and $c(3, 1)$ in the proof of @lem:hpfm-q-binomial for general $q$. When are they 0?
2. Find $\Delta(x^2)$ in $H_{3, q}$.
3. Why is there no Taft algebra $H_{2, q}$ in characteristic 2?
:::
