---
title: Other fields
---

So far the scalars were real numbers. The definition of a vector space uses only a few facts about them: we can add and multiply them, the usual rules of algebra hold, and elimination also divides by pivots. Other number systems have these properties, and vector spaces over them work in the same way. This section names the properties and then uses the smallest such system, with the two numbers 0 and 1, to build a code that corrects errors.

::: definition def:field (Field)
A **field** is a set $F$ with an addition $a + b$ and a multiplication $ab$ of its elements, and two elements $0$ and $1$ with $0 \neq 1$, such that for all $a$, $b$, $c$ in $F$:

1. $a + b = b + a$ and $ab = ba$;
2. $(a + b) + c = a + (b + c)$ and $(ab)c = a(bc)$;
3. $a(b + c) = ab + ac$;
4. $a + 0 = a$ and $1a = a$;
5. each $a$ has a negative $-a$ in $F$ with $a + (-a) = 0$;
6. each $a \neq 0$ has an inverse $a^{-1}$ in $F$ with $aa^{-1} = 1$.
:::

In a field we can subtract, $a - b = a + (-b)$, and divide by each nonzero $b$, $a/b = ab^{-1}$. The real numbers $\mathbb{R}$ form a field, and so do the rational numbers $\mathbb{Q}$, the fractions $p/q$ of whole numbers with $q \neq 0$. The complex numbers $\mathbb{C}$ form a field too: the inverse of $a + bi \neq 0$ is $(a - bi)/(a^2 + b^2)$. The whole numbers $\mathbb{Z}$ do not form a field, because $2$ has no inverse among them: $2b = 1$ has no whole number solution.

The smallest field has two elements. Let $\mathbb{F}_2 = \{0, 1\}$, with the tables
$$ \begin{array}{c|cc} + & 0 & 1 \\ \hline 0 & 0 & 1 \\ 1 & 1 & 0 \end{array} \qquad\qquad \begin{array}{c|cc} \cdot & 0 & 1 \\ \hline 0 & 0 & 0 \\ 1 & 0 & 1 \end{array} $$
These are the sums and products of whole numbers with only the remainder after division by 2 kept: even numbers become 0 and odd numbers become 1. The rules of a field hold because they hold for whole numbers and the remainder of a sum or product depends only on the remainders of the terms. The new feature is $1 + 1 = 0$, so $-1 = 1$, and in $\mathbb{F}_2$ subtraction is the same as addition. The only nonzero element is 1, and its inverse is 1.

The remainders after division by 4 do not form a field. In that system $2 \cdot 2 = 4$ has remainder 0, and $2b$ is 0 or 2 for each $b$, so 2 has no inverse. In general the remainders after division by $n$ form a field exactly when $n$ is a prime number (@exr:f2-arithmetic looks at $n = 3$).

## Vector spaces over a field

Replace the real numbers by a field $F$ in @def:vector-space: the scalars $c$ and $d$ are now elements of $F$, and the eight rules are read in $F$. The result is a vector space over $F$. The examples of @sec:examples carry over. The set $F^n$ of lists of $n$ elements of $F$ is a vector space over $F$. So is the set $F^{m \times n}$ of $m \times n$ matrices with entries in $F$, and so is the set of functions from a set $S$ to $F$.

Everything in this chapter so far used only the rules of a field. The same holds for elimination, rank, the special solutions and the inverse of Chapters 2 and 3, which add, subtract, multiply and divide by nonzero pivots, and nothing else. So @alg:gauss-jordan, @thm:rank-nullity and @alg:column-space-test work over any field, with the arithmetic of that field. Lengths, angles and the dot product of Chapter 1 are a different matter. They use the order of the real numbers and square roots, and they are left behind when we change the field.

Over $\mathbb{F}_2$ the vector space $\mathbb{F}_2^n$ is finite: each of the $n$ entries is 0 or 1, so it has $2^n$ vectors. Its vectors are the words of $n$ bits that computers store and send. Each vector is its own negative, since $\mathbf{v} + \mathbf{v} = (1 + 1)\mathbf{v} = \mathbf{0}$. The only scalars are 0 and 1, so condition 3 of @thm:subspace-test holds whenever condition 1 does: a subset of $\mathbb{F}_2^n$ is a subspace exactly when it contains $\mathbf{0}$ and is closed under addition.

::: example ex:parity-code (The parity check)
The null space of the $1 \times 3$ matrix $\begin{bmatrix} 1 & 1 & 1 \end{bmatrix}$ over $\mathbb{F}_2$ is the set of words $x_1x_2x_3$ with $x_1 + x_2 + x_3 = 0$:
$$ N\left(\begin{bmatrix} 1 & 1 & 1 \end{bmatrix}\right) = \{000, 110, 101, 011\}. $$
These are the words with an even number of 1s. To send two bits $x_1x_2$, add the check bit $x_3 = x_1 + x_2$. If the line changes one bit, the received word has an odd number of 1s and fails the check. The receiver then knows that an error happened, but not where.
:::

## The Hamming code

Richard Hamming found a subspace of $\mathbb{F}_2^7$ that does more: it locates a single error, so the receiver can correct it [@hamming1950]. Take the $3 \times 7$ matrix over $\mathbb{F}_2$ whose column $j$ is the number $j$ written in base two, with the lowest digit on top:
$$ H = \begin{bmatrix} 1 & 0 & 1 & 0 & 1 & 0 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{bmatrix}. $$ {#eq:hamming-matrix}
Column 5, for instance, is $(1, 0, 1)$, since $5 = 1 + 0 \cdot 2 + 1 \cdot 4$. The seven columns are the seven nonzero vectors of $\mathbb{F}_2^3$, each once. The Hamming code is the null space $N(H)$, a subspace of $\mathbb{F}_2^7$ by @thm:null-space-subspace. Its vectors are the code words.

Columns 1, 2 and 4 of $H$ are the columns of the identity matrix, so $H$ is already in reduced echelon form up to the order of its columns. The pivot variables are $x_1$, $x_2$, $x_4$, and the free variables are $x_3$, $x_5$, $x_6$, $x_7$. Row 1 of $H\mathbf{x} = \mathbf{0}$ reads $x_1 + x_3 + x_5 + x_7 = 0$, that is $x_1 = x_3 + x_5 + x_7$, because minus is plus in $\mathbb{F}_2$. The free variables can take any of $2^4 = 16$ values, so the code has 16 code words, and each list of 4 data bits fills the free places of exactly one of them.

::: algorithm alg:hamming (Hamming code)
1. put the data bits $d_1, d_2, d_3, d_4$ at the places 3, 5, 6, 7 of $\mathbf{c}$
2. set $c_1 = c_3 + c_5 + c_7$, $c_2 = c_3 + c_6 + c_7$ and $c_4 = c_5 + c_6 + c_7$, with the sums in $\mathbb{F}_2$
3. send $\mathbf{c}$, and let $\mathbf{r}$ be the received word
4. compute the syndrome $\mathbf{s} = H\mathbf{r}$
5. if $\mathbf{s} \neq \mathbf{0}$
6. | read $\mathbf{s}$ as a number $j$ in base two, and change bit $j$ of $\mathbf{r}$
7. return the bits at the places 3, 5, 6, 7 of $\mathbf{r}$
:::

Steps 1 and 2 solve $H\mathbf{c} = \mathbf{0}$, so $\mathbf{c}$ is a code word. Suppose the line changes at most one bit. If it changes none, then $\mathbf{r} = \mathbf{c}$ and $H\mathbf{r} = \mathbf{0}$. If it changes bit $j$, then $\mathbf{r} = \mathbf{c} + \mathbf{e}_j$, where $\mathbf{e}_j$ has a single 1 at place $j$, and
$$ H\mathbf{r} = H\mathbf{c} + H\mathbf{e}_j = \mathbf{0} + (\text{column } j \text{ of } H). $$
Column $j$ is the number $j$ in base two, so step 6 finds the place of the error and changes the bit back. The proof uses one fact about the code: it is a null space, so $H$ sends a code word plus an error to the column of the error.

::: example ex:hamming-run (Sending 1011)
The data bits are $1011$. Step 1 puts them at places 3, 5, 6, 7, and step 2 gives $c_1 = 1 + 0 + 1 = 0$, $c_2 = 1 + 1 + 1 = 1$, $c_4 = 0 + 1 + 1 = 0$. The code word is $\mathbf{c} = 0110011$. Say the line changes bit 5, so that $\mathbf{r} = 0110111$. The 1s of $\mathbf{r}$ are at places 2, 3, 5, 6, 7, and $H\mathbf{r}$ is the sum of those columns of $H$:
$$ H\mathbf{r} = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} + \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} + \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}. $$
The syndrome is $1 + 0 \cdot 2 + 1 \cdot 4 = 5$, so step 6 changes bit 5 back and recovers $\mathbf{c}$. Step 7 returns $1011$.
:::

The Go listing keeps a word as an array of 7 bits, with place $i$ of the text at index $i - 1$. The function `Encode` does steps 1 and 2, with `% 2` for the remainder after division by 2.

```go file=examples/A1/codes/hamming.go region=encode
w[2], w[4], w[5], w[6] = d[0], d[1], d[2], d[3]
w[0] = (w[2] + w[4] + w[6]) % 2 // row 1 of H: places 1, 3, 5, 7
w[1] = (w[2] + w[5] + w[6]) % 2 // row 2 of H: places 2, 3, 6, 7
w[3] = (w[4] + w[5] + w[6]) % 2 // row 3 of H: places 4, 5, 6, 7
```

The function `Syndrome` adds the columns of $H$ at the places of the 1s. A column of $H$ is a number in base two, and the sum of two such columns in $\mathbb{F}_2^3$ adds the digits without carries. That is the operation `^` of Go, the exclusive or of the two numbers. The result is the number $j$ of step 6 directly. The test of the package encodes all 16 data words, changes each of the 7 bits in turn, and checks that `Correct` gives the data back.

```go file=examples/A1/codes/hamming.go region=syndrome
s := 0
for i := 0; i < 7; i++ {
    if w[i] == 1 {
        s ^= i + 1 // column i+1 of H is the number i+1 in base two
    }
}
return s
```

The code words have a shape. Besides $0000000$ and $1111111$, there are seven code words with three 1s and seven with four. A word with 1s at the places $a$, $b$, $c$ is a code word when columns $a$, $b$, $c$ of $H$ add to $\mathbf{0}$. This happens when the base two digits of $a$ and $b$, added without carries, give $c$. @fig:hamming-cube draws these seven triples as the seven lines of a figure with seven points, the Fano plane. Each two of the seven points lie on exactly one of the lines. So each two places are 1 together in exactly one code word with three 1s.

::: figure fig:hamming-cube {fig=a1-hamming-cube width=0.5}
The seven code words of the Hamming code with three 1s. The points are the places 1 to 7, and each line, the circle included, holds the three places of one code word. The coloured side is the code word $1110000$, with 1s at the places 1, 2 and 3.
:::

Two different code words differ in at least three places (@exr:hamming-distance). One error moves a code word to a word that differs from it in one place and from each other code word in at least two places. So the nearest code word is the right one, and the syndrome finds it. Two errors are too many for the code: the syndrome is then the sum of two different columns, which is not zero, and step 6 changes a third bit.

The Lean library of this book states the field rules as a definition and proves that each Mathlib `Field` obeys them. It writes $\mathbb{F}_2$ as `ZMod 2`, defines $H$ by the base two digits of the column numbers, and proves the facts behind @alg:hamming. The code is a subspace. A code word with an error at place $j$ has the syndrome column $j$. The seven columns are different and nonzero. Lean checks the last two facts by computing all the cases.

::: lean alg:hamming
:::

::: pitfall pit:division-by-two
Results that divide by 2 fail over $\mathbb{F}_2$, where $2 = 1 + 1 = 0$. The splittings $A = \tfrac12(A + A^{\mathsf T}) + \tfrac12(A - A^{\mathsf T})$ and $f(x) = \tfrac12(f(x) + f(-x)) + \tfrac12(f(x) - f(-x))$ of @sec:subspace-sums have no meaning there. Indeed, over $\mathbb{F}_2$ a skew-symmetric matrix has $A^{\mathsf T} = -A = A$, so it is symmetric, and the matrix $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ is both. The sum of the two subspaces is not direct. In the same way, the vector $(1, 1)$ of $\mathbb{F}_2^2$ has $(1, 1) \cdot (1, 1) = 1 + 1 = 0$, so a nonzero vector can be orthogonal to itself.
:::

::: check chk:fields
1. In $\mathbb{F}_2^3$, compute $(1, 1, 0) + (0, 1, 1)$ and $(1, 0, 1) + (1, 0, 1)$.
2. Is $\{000, 111\}$ a subspace of $\mathbb{F}_2^3$? Is $\{000, 100, 010\}$?
3. Encode the data bits $0001$ with @alg:hamming, and find the syndrome when bit 2 of the code word changes.
:::
