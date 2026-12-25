---
title: The Jacobi triple product
---

The pentagonal number theorem has a parent with a second variable. C. G. J. Jacobi found it in 1829 in his work on elliptic functions, where the sums $\sum_k x^k q^{k^2}$ are theta functions. We prove it with a bijection of E. M. Wright [@wright1965], which cuts a Ferrers diagram with a rectangle instead of a square. Then we derive the pentagonal theorem and two identities of Gauss from it.

## The statement

The products in this section have the factors $1 + x q^j$ and $1 + x^{-1} q^j$. We work with formal power series in $q$ whose coefficients are Laurent polynomials in $x$, that is, finite sums $\sum_k c_k x^k$ with $k \in \mathbb{Z}$. Such series can be added and multiplied as usual, since each coefficient of a product is a finite sum.

::: theorem thm:ptid-triple-product (Jacobi triple product) {lean="none: rests on Wright's bijection"}
As formal power series in $q$ with coefficients that are Laurent polynomials in $x$,
$$ \prod_{n \ge 1} (1 - q^n)(1 + x q^n)(1 + x^{-1} q^{n-1}) = \sum_{k = -\infty}^{\infty} x^k q^{k(k+1)/2} , $$ {#eq:ptid-triple-wright}
and equivalently
$$ \prod_{n \ge 1} (1 - q^{2n})(1 + x q^{2n-1})(1 + x^{-1} q^{2n-1}) = \sum_{k = -\infty}^{\infty} x^k q^{k^2} . $$ {#eq:ptid-triple-product}
:::

The identity @eq:ptid-triple-product is the **Jacobi triple product**. On its right side the term $x^k q^{k^2}$ has $|k| \le \sqrt{m}$ when $q^m$ is fixed, so each coefficient of $q^m$ is a Laurent polynomial in $x$. On the left the same holds: the coefficient of $q^m$ involves only the factors with $2n - 1 \le m$. The first form @eq:ptid-triple-wright is the one that Wright's bijection proves. We derive the second from it at the end of the proof.

## Wright's bijection

Divide @eq:ptid-triple-wright by $(q; q)_\infty$. The claim becomes
$$ \prod_{n \ge 1} (1 + x q^n)(1 + x^{-1} q^{n-1}) = \frac{1}{(q; q)_\infty} \sum_{k = -\infty}^{\infty} x^k q^{k(k+1)/2} . $$ {#eq:ptid-triple-divided}
Expand the left side as in @eq:ptid-signed-distinct. A term picks a finite set $A$ of positive integers from the factors $1 + x q^n$, and a finite set $B$ of integers $\ge 0$ from the factors $1 + x^{-1} q^{n-1}$. It is $x^{|A| - |B|} q^{\Sigma A + \Sigma B}$, where $\Sigma A$ is the sum of the elements of $A$. So the coefficient of $x^k$ on the left is the sum of $q^{\Sigma A + \Sigma B}$ over the pairs $(A, B)$ with $|A| - |B| = k$. On the right it is $q^{k(k+1)/2}$ times the generating function of all partitions. A bijection proves the equality for each $k$.

Let $|A| = a$ and $|B| = b$, so $k = a - b$, and list the elements in decreasing order, $A_1 > \dots > A_a \ge 1$ and $B_1 > \dots > B_b \ge 0$. Subtract a staircase from each set:
$$ \alpha_i = A_i - (a - i + 1) , \qquad \beta_i = B_i - (b - i) . $$ {#eq:ptid-wright-staircases}
Since the $A_i$ decrease by at least 1 at each step, $\alpha_1 \ge \dots \ge \alpha_a \ge 0$, so $\alpha$ is a partition with at most $a$ parts, and $\beta$ is a partition with at most $b$ parts. Now build $\lambda$ from three pieces, as in @fig:ptid-triple-product:

- a rectangle of $b$ rows and $a$ columns in the upper left corner;
- the parts of $\beta$ to the right of the rectangle, so that the row $i \le b$ has $a + \beta_i$ cells;
- the conjugate $\alpha'$ below the rectangle. It has parts at most $a$, since $\alpha$ has at most $a$ parts.

::: figure fig:ptid-triple-product {fig=d2-ptid-triple-product width=0.95}
Wright's map on the pair $A = \{7, 5, 4, 1\}$, $B = \{3, 0\}$, with $k = 4 - 2 = 2$. The staircases $4, 3, 2, 1$ and $1, 0$ leave $\alpha = 3 + 2 + 2$ and $\beta = 2$. The partition $\lambda = 6 + 4 + 3 + 3 + 1$ is a rectangle of 2 rows and 4 columns, coloured, with $\beta$ to its right and the conjugate $3 + 3 + 1$ of $\alpha$ below. Its size is $20 - 3 = 17$.
:::

The staircases have $a(a + 1)/2$ and $b(b - 1)/2$ cells. So $\Sigma A + \Sigma B = |\alpha| + |\beta| + a(a + 1)/2 + b(b - 1)/2$, while $|\lambda| = ab + |\alpha| + |\beta|$. The difference is
$$ \frac{a(a + 1)}{2} + \frac{b(b - 1)}{2} - ab = \frac{(a - b)^2 + (a - b)}{2} = \frac{k(k + 1)}{2} . $$ {#eq:ptid-wright-weight}

::: lemma lem:ptid-wright (Wright's bijection) {lean="none: a long bijection"}
For each integer $k$, the map $(A, B) \mapsto \lambda$ is a bijection from the pairs with $|A| - |B| = k$ to all partitions, and $\Sigma A + \Sigma B = |\lambda| + k(k + 1)/2$.
:::

::: proof
The weight is @eq:ptid-wright-weight. We find the inverse. Let $\lambda$ be a partition, with $\lambda_r = 0$ for $r$ beyond its number of parts. The numbers $f(r) = \lambda_r - r$ decrease strictly with $r$, and $f(r) \to -\infty$. Let $b$ be the least $r \ge 0$ with $f(r + 1) < k$. If the pair $(A, B)$ exists, this is its $b$: the row $b$ of the rectangle has $\lambda_b \ge a = b + k$ cells, and the row $b + 1$ has $\lambda_{b+1} = \alpha'_1 \le a$ cells, so $f(b) \ge k > f(b + 1)$.

Conversely, put $a = b + k$. If $k < 0$, then $f(r + 1) \ge -r - 1 \ge k$ for $r < -k$, so $b \ge -k$ and $a \ge 0$. By the choice of $b$, $\lambda_b \ge b + k = a$ when $b \ge 1$, and $\lambda_{b+1} \le a$. So the first $b$ rows contain the rectangle, and the rows below have at most $a$ cells. Put $\beta_i = \lambda_i - a$ for $i \le b$, and let $\alpha$ be the conjugate of $(\lambda_{b+1}, \lambda_{b+2}, \dots)$, which has at most $a$ parts. Then @eq:ptid-wright-staircases gives back $A$ and $B$, and the two maps undo each other.
:::

::: proof (Proof of the triple product)
By @lem:ptid-wright and @eq:ptid-euler-product, the pairs with $|A| - |B| = k$ have the generating function $q^{k(k+1)/2} / (q; q)_\infty$. Multiply by $x^k$ and add over $k$. This proves @eq:ptid-triple-divided, and @eq:ptid-triple-wright follows on multiplication by $(q; q)_\infty$.

For @eq:ptid-triple-product, replace $q$ by $q^2$ and $x$ by $x q^{-1}$ in @eq:ptid-triple-wright. The factors become $1 - q^{2n}$, $1 + x q^{2n-1}$ and $1 + x^{-1} q^{2n-1}$, and $x^k q^{k(k+1)}$ becomes $x^k q^{k^2}$. The substitution sends a term $x^k q^m$ to $x^k q^{2m - k}$. A term of the left side has $k \le |A| \le \Sigma A \le m$, so $2m - k \ge m$. Hence each coefficient of the result is a finite sum, and the substitution respects sums and products.
:::

The proof gives more than the theorem. For a fixed $k \ge 0$, the size of the rectangle sorts the partitions, and the pieces have the series of @prop:ptid-at-most-k-parts. So
$$ \sum_{b \ge 0} \frac{q^{b(b + k)}}{(q)_b \, (q)_{b+k}} = \frac{1}{(q; q)_\infty} , $$ {#eq:ptid-durfee-rectangle}
which is @eq:ptid-durfee for $k = 0$. @exr:ptid-durfee-rectangle proves it directly with the largest rectangle of $b \times (b + k)$ cells.

## Special cases

Each value of $x$ for which both sides make sense gives an identity. The pentagonal theorem comes back first.

::: proof (Second proof of the pentagonal number theorem)
Replace $q$ by $q^3$ and $x$ by $-q^{-1}$ in @eq:ptid-triple-wright. The factors become $1 - q^{3n}$, $1 - q^{3n-1}$ and $1 - q^{3n-2}$, and together they give $(q; q)_\infty$. The term $x^k q^{3k(k+1)/2}$ becomes $(-1)^k q^{k(3k+1)/2}$. Replace $k$ by $-k$ to get @eq:ptid-pentagonal. As before, a term $x^k q^m$ goes to $\pm q^{3m - k}$ with $3m - k \ge 2m$, so the substitution is allowed.
:::

Two more identities come from $x = \pm 1$. They were known to C. F. Gauss.

::: corollary cor:ptid-gauss-identities (Gauss's identities) {lean="none: rests on the triple product"}
As formal power series in $q$,
$$ \sum_{k = -\infty}^{\infty} (-1)^k q^{k^2} = \frac{(q; q)_\infty}{(-q; q)_\infty} \qquad \text{and} \qquad \sum_{k \ge 0} q^{k(k+1)/2} = \frac{(q^2; q^2)_\infty}{(q; q^2)_\infty} . $$ {#eq:ptid-gauss}
:::

::: proof
Each coefficient of $q^m$ in @eq:ptid-triple-product and @eq:ptid-triple-wright is a Laurent polynomial in $x$, so we may put $x = \pm 1$. In @eq:ptid-triple-product with $x = -1$ the left side is $\prod (1 - q^{2n})(1 - q^{2n-1})^2 = (q; q)_\infty \, (q; q^2)_\infty$, and $(q; q^2)_\infty = 1/(-q; q)_\infty$ by @eq:ptid-odd-distinct. In @eq:ptid-triple-wright with $x = 1$ the left side is $2 (q; q)_\infty (-q; q)_\infty^2$, since the factor $1 + x^{-1} q^0$ is 2. On the right, $k$ and $-1 - k$ give the same exponent, so the sum is twice the sum over $k \ge 0$. Divide by 2, and use $(q; q)_\infty (-q; q)_\infty = (q^2; q^2)_\infty$ and @eq:ptid-odd-distinct once more.
:::

The first identity expands to $1 - 2q + 2q^4 - 2q^9 + 2q^{16} - \dots$, and the second sums $q^n$ over the triangular numbers $n = 0, 1, 3, 6, 10, \dots$. Each identity says that a product counts partitions with signs, and that the signed count vanishes except at squares or at triangular numbers. @exr:ptid-gauss reads them in this way. The value $x = -1$ in @eq:ptid-triple-wright gives $0 = 0$, since the factor $1 + x^{-1}$ vanishes and the terms $k$ and $-1 - k$ cancel.

::: check chk:ptid-triple-product
1. Apply Wright's map to $A = \{3, 1\}$ and $B = \{0\}$, and check the weight.
2. Find the pair $(A, B)$ with $k = -1$ that Wright's map sends to $\lambda = 3 + 1$.
3. Expand $(q; q)_\infty / (-q; q)_\infty$ up to $q^4$, and compare with @eq:ptid-gauss.
:::
