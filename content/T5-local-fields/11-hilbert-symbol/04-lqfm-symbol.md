---
title: The Hilbert symbol
---

Now we look at forms of rank $3$. If we multiply $ax^2 + by^2 + cz^2$ by $-c$ and write $z$ for $cz$, we get $(-ac)x^2 + (-bc)y^2 - z^2$. So it is enough to study the equation $z^2 = ax^2 + by^2$.

::: definition def:lqfm-symbol (Hilbert symbol)
Let $K$ be a local field of characteristic not $2$, or $K = \mathbb{R}$, or $K = \mathbb{C}$. For $a, b \in K^\times$ the **Hilbert symbol** is
$$ (a, b) = \begin{cases} 1 & \text{if } z^2 = ax^2 + by^2 \text{ has a solution } (x, y, z) \neq (0, 0, 0) \text{ in } K^3 , \\ -1 & \text{if not.} \end{cases} $$ {#eq:lqfm-symbol}
For a place $v$ of $\mathbb{Q}$ and $a, b \in \mathbb{Q}^\times$ we write $(a, b)_v$ for the symbol in $\mathbb{Q}_v$, where $\mathbb{Q}_\infty = \mathbb{R}$.
:::

::: lean def:lqfm-symbol
:::

So $(a, b) = 1$ says that the form $\langle a, b, -1 \rangle$ is isotropic. By @cor:lqfm-represents this is the same as: the form $\langle a, b \rangle$ represents $1$. Three rules are immediate. The symbol is symmetric, $(a, b) = (b, a)$. It depends only on the classes of $a$ and $b$ modulo squares. And $(1, b) = 1$ for all $b$. For rank $3$ we have the rule
$$ \langle a, b, c \rangle \text{ is isotropic if and only if } (-ac, -bc) = 1 . $$ {#eq:lqfm-ternary}

Over $\mathbb{C}$ the symbol is always $1$. Over $\mathbb{R}$ it is $-1$ if $a$ and $b$ are both negative, and $1$ otherwise (@exr:lqfm-real).

## The symbol and norms

If $a$ is not a square, then $z^2 - ax^2$ is the norm of $z + x\sqrt a$ from the field $K(\sqrt a)$.

::: proposition prop:lqfm-norm (The symbol as a norm condition) {lean="none: the proof is long and is left to a later pass"}
Let $K$ be a field of characteristic not $2$, and let $a, b \in K^\times$. The equation $z^2 = ax^2 + by^2$ has a nontrivial solution in $K$ if and only if $b$ is the norm of an element of $K(\sqrt a)^\times$. If $a$ is a square, then $K(\sqrt a) = K$, the norm is the identity, and both statements are true for each $b$.
:::

::: proof
If $a = c^2$, then $(1, 0, c)$ is a solution, and $b$ is the norm of $b$. Now let $a$ not be a square. If $b = N(z + x\sqrt a) = z^2 - ax^2$, then $(x, 1, z)$ is a solution. Let $(x, y, z)$ be a nontrivial solution. If $y = 0$, then $z^2 = ax^2$, and $x \neq 0$ makes $a$ a square, while $x = 0$ gives $z = 0$. So $y \neq 0$, and $b = (z/y)^2 - a(x/y)^2$ is the norm of $\frac zy + \frac xy\sqrt a$.
:::

The norms from $K(\sqrt a)^\times$ are a group. We write
$$ N_a = N\bigl( K(\sqrt a)^\times \bigr) = \{ b \in K^\times : z^2 = ax^2 + by^2 \text{ has a nontrivial solution} \} . $$ {#eq:lqfm-norm-group}
The norm of $\sqrt a$ is $-a$ if $a$ is not a square, so $-a \in N_a$ in all cases. Hence $b \in N_a$ if and only if $-ab \in N_a$. For the symbol this gives
$$ (a, -a) = 1 , \qquad (a, b) = (a, -ab) , \qquad (a, a) = (a, -1) . $$ {#eq:lqfm-rules}
The last rule is the second one with $b = a$, because $-a^2$ and $-1$ are in the same class.

The group $N_a$ contains all squares $c^2 = N(c)$. For a local field $K$ its size is known.

::: theorem thm:lqfm-symbol (The Hilbert symbol is bimultiplicative and nondegenerate) {lean="none: the proof needs the index of the squares and the norm groups of quadratic extensions, which this library has not stated yet"}
Let $K$ be a local field of characteristic not $2$. For all $a, a', b, b' \in K^\times$ we have
$$ (a, bb') = (a, b)(a, b') , \qquad (aa', b) = (a, b)(a', b) . $$ {#eq:lqfm-bimultiplicative}
If $a$ is not a square, then there is a $b \in K^\times$ with $(a, b) = -1$. In this case $N_a$ is a subgroup of index $2$ in $K^\times$.
:::

::: proof
If $a$ is a square, then $(a, b) = 1$ for all $b$, and the first rule holds. Let $a$ not be a square. Then $L = K(\sqrt a)$ is an extension of degree $2$. It is a Galois extension, since the characteristic is not $2$, and $L$ is a local field. By @thm:lrmg-norm-index with the prime degree $r = 2$ the group $N_a$ has index $2$ in $K^\times$. This theorem holds in each residue characteristic, also for $2$. So there is a $b \notin N_a$, and $(a, b) = -1$.

The map $K^\times \to K^\times/N_a \cong \{1, -1\}$ is a homomorphism. It has the value $1$ exactly on $N_a$, so by @prop:lqfm-norm it is the map $b \mapsto (a, b)$. This is the first rule. The second one follows by symmetry.
:::

::: pitfall pit:lqfm-any-field (Not true over each field)
If we define a sign by @eq:lqfm-symbol over $\mathbb{Q}$, then it is not multiplicative. For $a = -1$ the equation is $z^2 + x^2 = by^2$. None of the numbers $3$, $7$ and $21$ is a sum of two rational squares, so all three have the sign $-1$. But the product rule would give $(-1)(-1) = 1$ for $21 = 3 \cdot 7$. The set $N_a$ is a group over each field. The index $2$ is special for local fields.
:::

The group $K^\times/K^{\times 2}$ is a vector space over $\mathbb{F}_2$. Its dimension is $2$ if $q$ is odd, and $d + 2$ if $K$ is an extension of $\mathbb{Q}_2$ of degree $d$ (@cor:lcdv-square-classes, and @prop:padl-squares for $\mathbb{Q}_p$). If we write the values $1$ and $-1$ as $0$ and $1$ in $\mathbb{F}_2$, then the symbol is a symmetric bilinear form on this space, and the theorem says that it is nondegenerate. Linear algebra then gives two facts that we use later.

::: corollary cor:lqfm-duality (Prescribed symbols) {lean="none: the proof needs the nondegeneracy of the Hilbert symbol, which this library has not stated yet"}
Let $K$ be a local field of characteristic not $2$.

1. Let $a, a' \in K^\times$ be such that $a$, $a'$ and $aa'$ are not squares. Then for all signs $s, s' \in \{1, -1\}$ there is an $x \in K^\times$ with $(a, x) = s$ and $(a', x) = s'$.
2. If $N_a = N_{a'}$, then $aa'$ is a square. So two different quadratic extensions of $K$ in $\bar K$ have different norm groups. Each subgroup of index $2$ of $K^\times$ contains $K^{\times 2}$, and it is the norm group of exactly one quadratic extension.
:::

::: proof
1. The map $x \mapsto \bigl( (a, x), (a', x) \bigr)$ is a homomorphism to $\{1, -1\}^2$. If it is not onto, then its image lies in one of the three subgroups of order $2$ or is trivial. In each case $(a, x)$, $(a', x)$ or the product $(aa', x)$ is $1$ for all $x$. By @thm:lqfm-symbol then $a$, $a'$ or $aa'$ is a square.

2. If $N_a = N_{a'}$, then $(a, x) = (a', x)$ for all $x$. So $(aa', x) = 1$ for all $x$, and $aa'$ is a square. Now $\sqrt{a'} \in K(\sqrt a)$. Let the vector space $K^\times/K^{\times 2}$ have $N$ elements. It has $N - 1$ subspaces of index $2$, since each one is the kernel of exactly one nonzero linear form. There are also $N - 1$ quadratic extensions, one for each class $a \neq 1$. They have different norm groups, so each subgroup occurs.
:::

::: example ex:lqfm-norm-groups (The seven norm groups of $\mathbb{Q}_2$)
The classes of $\mathbb{Q}_2^\times$ modulo squares are $1, 3, 5, 7, 2, 6, 10, 14$. In @ex:lrmg-norms-three and @ex:lrmg-norms-two we found $N_3 = \{1, 5, 6, 14\}$ and $N_2 = \{1, 2, 7, 14\}$. The field $\mathbb{Q}_2(\sqrt5)$ is unramified, so by @prop:lunr-norm-units its norms are the numbers with even valuation, $N_5 = \{1, 3, 5, 7\}$. All three groups also follow from the formula @eq:lqfm-two in the next section. The rest follows from the bilinear form. For example $(6, b) = (2, b)(3, b)$. So $N_6$ contains the classes that are in both of $N_2$ and $N_3$ or in none of them, and this is $\{1, 14, 3, 10\}$.

@fig:lqfm-norms shows all seven groups. It is the plane with seven points and seven lines: a line is a subgroup of order $4$ without the class $1$.
:::

::: figure fig:lqfm-norms {fig=t5-lqfm-norms width=0.72}
The norm groups of the seven quadratic extensions of $\mathbb{Q}_2$. The seven points are the classes of $\mathbb{Q}_2^\times$ modulo squares other than $1$. Each of the six segments and the circle has three points. Together with $1$ they are the norm group of the field that is written at the line.
:::

On the line of $\mathbb{Q}_2(\sqrt a)$ is always the class $-a$. The class $a$ itself is there exactly if $(a, a) = (a, -1) = 1$, for example for $a = 2$ and not for $a = 3$.

::: check chk:lqfm-symbol
1. Show with the definition only that $(a, b) = 1$ if $a + b$ is a nonzero square. Find $(2, 7)$, $(-3, 7)$ and $(5, -1)$ over $\mathbb{Q}_2$ in this way.
2. Use the rules to find $(3, 3)$, $(3, 7)$ and $(6, 6)$ over $\mathbb{Q}_2$ from $N_3$ and $N_2$.
3. Let $K$ be a local field with odd $q$. How many pairs of classes $(a, b)$ in $K^\times/K^{\times 2}$ have $(a, b) = 1$? How many are there for $\mathbb{Q}_2$?
:::
