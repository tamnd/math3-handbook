---
title: The snake lemma
---

## The statement

Take a map of exact rows as in @eq:exsq-ses-map. The maps $a$, $b$ and $c$ have kernels and cokernels, and the maps of the rows induce maps between them. If $a(x) = 0$, then $b(f(x)) = f'(a(x)) = 0$, so $f$ maps $\ker a$ into $\ker b$, and likewise $g$ maps $\ker b$ into $\ker c$. On the cokernels, $f'$ sends $\operatorname{im} a$ into $\operatorname{im} b$, so it induces $\bar f': \operatorname{coker} a \to \operatorname{coker} b$, and $g'$ induces $\bar g': \operatorname{coker} b \to \operatorname{coker} c$. The **snake lemma** joins the two rows of three by one more map.

::: theorem thm:exsq-snake (The snake lemma)
Let
$$ \begin{array}{ccccccccc} & & A & \xrightarrow{f} & B & \xrightarrow{g} & C & \to & 0 \\ & & \downarrow a & & \downarrow b & & \downarrow c & & \\ 0 & \to & A' & \xrightarrow{f'} & B' & \xrightarrow{g'} & C' & & \end{array} $$
be a commutative diagram of left $R$-modules with exact rows. There is a homomorphism $\delta: \ker c \to \operatorname{coker} a$ such that
$$ \ker a \xrightarrow{\ f\ } \ker b \xrightarrow{\ g\ } \ker c \xrightarrow{\ \delta\ } \operatorname{coker} a \xrightarrow{\ \bar f'\ } \operatorname{coker} b \xrightarrow{\ \bar g'\ } \operatorname{coker} c $$ {#eq:exsq-snake}
is exact. If $f$ is one to one, so is $\ker a \to \ker b$. If $g'$ is onto, so is $\operatorname{coker} b \to \operatorname{coker} c$.
:::

::: lean thm:exsq-snake
:::

For short exact rows both extra conditions hold, and @eq:exsq-snake becomes an exact sequence of six terms with $0$ at each end. @fig:exsq-opening draws the sequence as a snake that runs along the kernels, turns down through the diagram, and runs along the cokernels.

## The connecting homomorphism

The map $\delta$ is built in four steps, drawn in @fig:exsq-snake-chase. Let $z \in \ker c$.

1. Since $g$ is onto, choose $y \in B$ with $g(y) = z$.
2. Then $g'(b(y)) = c(g(y)) = c(z) = 0$.
3. By exactness of the bottom row, $b(y) = f'(x)$ for one $x \in A'$, one since $f'$ is one to one.
4. Put $\delta(z) = x + \operatorname{im} a$, the class of $x$ in $\operatorname{coker} a$.

The map $\delta$ is the **connecting homomorphism** of the diagram.

::: figure fig:exsq-snake-chase {fig=a6-exsq-snake-chase width=0.9}
The connecting map in four steps. 1: take $z$ in $\ker c$. 2: lift it to $y$ in $B$ with $g(y) = z$. 3: $b(y)$ goes to $g'(b(y)) = 0$ in $C'$, so $b(y) = f'(x)$ for some $x$ in $A'$. 4: $\delta(z)$ is the class of $x$ in $\operatorname{coker} a$.
:::

The choice in step 1 does not change the class. Another lift is $y_1 = y + f(u)$ for some $u \in A$, since $y_1 - y \in \ker g = \operatorname{im} f$. Then $b(y_1) = f'(x) + b(f(u)) = f'(x + a(u))$, so $y_1$ gives $x + a(u)$, which has the same class as $x$. The map $\delta$ is a homomorphism: if $y_1$ and $y_2$ lift $z_1$ and $z_2$, then $y_1 + y_2$ lifts $z_1 + z_2$ and $ry_1$ lifts $rz_1$, and step 3 is linear.

::: proof
We prove exactness at $\ker c$ and at $\operatorname{coker} a$, the two places where $\delta$ enters. The other places are @exr:exsq-snake-ends.

At $\ker c$. If $z = g(y)$ with $y \in \ker b$, use this $y$ in step 1: then $b(y) = 0$, so $x = 0$ and $\delta(z) = 0$. Conversely, let $\delta(z) = 0$. Then the $x$ of step 3 is $a(u)$ for some $u \in A$. The element $y - f(u)$ also lifts $z$, and $b(y - f(u)) = f'(x) - f'(a(u)) = 0$. So $z$ is the image of $y - f(u) \in \ker b$.

At $\operatorname{coker} a$. If $\delta(z)$ is the class of $x$, then $f'(x) = b(y)$ lies in $\operatorname{im} b$, so $\bar f'$ sends the class of $x$ to $0$. Conversely, let $\bar f'$ send the class of $x \in A'$ to $0$, so $f'(x) = b(y)$ for some $y \in B$. Then $c(g(y)) = g'(b(y)) = g'(f'(x)) = 0$, so $z = g(y)$ lies in $\ker c$, and steps 1 to 4 with this $y$ give the class of $x$ as $\delta(z)$.
:::

## An example over the integers

Let $m, n \geq 1$, and let $d = \gcd(m, n)$. Multiplication by $n$ on the sequence $0 \to \mathbb{Z} \xrightarrow{m} \mathbb{Z} \to \mathbb{Z}/m \to 0$ is a map of short exact sequences (@ex:exsq-multiplication). On $\mathbb{Z}$ it has kernel $0$ and cokernel $\mathbb{Z}/n$. On $\mathbb{Z}/m$ its kernel is the set of $x$ with $m \mid nx$, which has $d$ elements, and its image $(n\mathbb{Z} + m\mathbb{Z})/m\mathbb{Z} = d\mathbb{Z}/m\mathbb{Z}$ has $m/d$ elements, so its cokernel is $\mathbb{Z}/d$. The snake sequence is
$$ 0 \to 0 \to 0 \to \mathbb{Z}/d \xrightarrow{\ \delta\ } \mathbb{Z}/n \xrightarrow{\ m\ } \mathbb{Z}/n \to \mathbb{Z}/d \to 0 . $$
The middle map is multiplication by $m$, since $\bar f'$ is induced by the first map of the row. So the snake lemma says that $\delta$ is one to one, with image the kernel of multiplication by $m$ on $\mathbb{Z}/n$. @fig:exsq-snake-example draws the case $m = 4$, $n = 2$.

::: figure fig:exsq-snake-example {fig=a6-exsq-snake-example width=0.95}
The snake lemma for multiplication by $2$ on $0 \to \mathbb{Z} \xrightarrow{4} \mathbb{Z} \to \mathbb{Z}/4 \to 0$. The kernels are $0$, $0$ and $\{0, 2\}$, and the three cokernels have order $2$. The connecting map sends $2$ to $1$, the map between the first two cokernels is $0$, and the last map is an isomorphism. So the six terms are $0 \to 0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$.
:::

In the figure, $z = 2$ lifts to $y = 2$, then $b(y) = 4 = f'(1)$, and $\delta(2)$ is the class of $1$ in $\mathbb{Z}/2$.

## Computing the snake

For finite abelian groups each step can be done by search, and the result can be checked.

::: algorithm alg:exsq-snake (The snake of finite abelian groups)
Input: finite abelian groups $A, B, C, A', B', C'$, written as sums of cyclic groups, and the homomorphisms of a map of short exact sequences, each given by the images of the generators. Output: the six terms of @eq:exsq-snake and the map $\delta$.

1. Check that the rows are short exact and that the squares commute.
2. List the kernels of $a$, $b$, $c$ by testing each element, and list the cokernels by the least element of each coset of the image.
3. For each $z \in \ker c$, search $B$ for $y$ with $g(y) = z$, and search $A'$ for $x$ with $f'(x) = b(y)$. Let $\delta(z)$ be the least element of $x + \operatorname{im} a$.
4. Check exactness at each of the six terms.
:::

::: lean alg:exsq-snake
:::

The loop of step 3 in `examples/A6/exact`:

```go file=examples/A6/exact/exact.go region=snake
imA := a.Image()
for _, z := range s.KerC {
    var y int // 1. lift z to y in B, with g(y) = z
    for y = 0; g.Apply(y) != z; y++ {
    }
    w := b.Apply(y) // 2. g2(b(y)) = c(z) = 0, so w lies in f2(A')
    var x int       // 3. find x in A' with f2(x) = w
    for x = 0; f2.Apply(x) != w; x++ {
    }
    s.Delta[z] = rep(a.To, imA, x) // 4. delta(z) is the class of x
}
```

The tests check three diagrams, each with multiplication by $2$ as the vertical maps. On $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ the six terms have order $2$ and $\delta(1) = 1$. On $0 \to \mathbb{Z}/3 \to \mathbb{Z}/9 \to \mathbb{Z}/3 \to 0$ the map is an isomorphism, and the six terms are zero. The third diagram is multiplication by $2$ on the split sequence with middle term $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, with orders $2, 4, 2, 2, 4, 2$ and $\delta = 0$. In each case the orders satisfy $|\ker a| \, |\ker c| \, |\operatorname{coker} b| = |\ker b| \, |\operatorname{coker} a| \, |\operatorname{coker} c|$, as @sec:exsq-index proves for every exact sequence of finite groups.

::: check chk:exsq-snake
1. In step 3, why is $x$ unique?
2. For the split sequence $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ and multiplication by $2$, why is $\delta = 0$?
3. Use the example with $m = 6$, $n = 4$ to find $d$ and the six terms.
:::
