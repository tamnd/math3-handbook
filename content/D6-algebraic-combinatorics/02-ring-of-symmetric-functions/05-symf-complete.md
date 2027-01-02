---
title: Complete functions and an involution
---

The functions $e_k$ add products of different variables. If we allow repeated variables, we get a second family. The two families satisfy one identity, and this identity gives a symmetry of $\Lambda$ that exchanges them.

::: definition def:symf-complete (Complete homogeneous symmetric function) {lean="none: Mathlib has hsymm only in finitely many variables"}
For $k \ge 1$ the **complete homogeneous symmetric function** $h_k$ is the sum of all monomials of degree $k$, so $h_k = \sum_{\lambda \vdash k} m_\lambda$. We set $h_0 = 1$, and $h_\lambda = h_{\lambda_1} h_{\lambda_2} \cdots h_{\lambda_\ell}$.
:::

So $h_1 = e_1$ and $h_2 = m_2 + m_{11}$. In contrast to $e_k$, the polynomial $h_k(x_1, \dots, x_n)$ is not $0$ for $k > n$: it contains $x_1^k$. We collect the two families in the series $E(t) = \sum_{k \ge 0} e_k t^k$ and $H(t) = \sum_{k \ge 0} h_k t^k$, with coefficients in $\Lambda$.

## One identity, two proofs

::: theorem thm:symf-omega (The involution omega) {lean="none: no ring of symmetric functions in Mathlib"}
For every $n \ge 1$,

$$ \sum_{i=0}^{n} (-1)^i e_i h_{n-i} = 0 , $$ {#eq:symf-eh}

that is, $E(-t) H(t) = 1$. There is exactly one ring homomorphism $\omega \colon \Lambda \to \Lambda$ with $\omega(e_k) = h_k$ for all $k \ge 1$. It satisfies $\omega(h_k) = e_k$ and $\omega^2 = 1$, and it maps each $\Lambda^n$ onto itself.
:::

We prove @eq:symf-eh twice. The first proof counts. Expand $e_i h_{n-i}$: each term is a pair $(S, \beta)$, where $S$ is a set of $i$ indices and $x^\beta$ is a monomial of degree $n - i$. The pair has the weight $x^\beta \prod_{j \in S} x_j$ and the sign $(-1)^{\lvert S \rvert}$. @fig:symf-involution shows the eight pairs of the weight $x_1 x_2^2 x_3$.

::: figure fig:symf-involution {fig=d6-symf-involution width=0.7}
The eight pairs $(S, \beta)$ of the weight $x_1 x_2^2 x_3$. The letter $x_3$ is the largest. The involution moves it between the part from $e$ (left of the bar) and the part from $h$ (right of the bar). Each row is one pair of terms with opposite signs.
:::

::: proof
First proof. Fix a pair $(S, \beta)$ with $\lvert S \rvert + \lvert \beta \rvert = n \ge 1$. Its weight has at least one variable, so there is a largest index $j$ that occurs in it. If $j \in S$, move $x_j$ from the set to the monomial: the new pair is $(S \setminus \{j\}, \beta + \epsilon_j)$, where $\epsilon_j$ is the exponent of $x_j$. If $j \notin S$, then $x_j$ divides $x^\beta$, and we move it into the set. The weight does not change, so $j$ is still the largest index, and doing the move twice gives the original pair. So this is an involution. It changes $\lvert S \rvert$ by $1$, so it reverses the sign. It has no fixed points. The pairs of one weight form a finite set: $S$ is a set of indices that occur in the weight, and the weight and $S$ determine $\beta$. So @thm:invol-signed-sum applies, and the signed sum of all pairs of each weight is $0$.

Second proof. Take $m \ge 1$ variables. Then $(1 - x_i t)(1 + x_i t + x_i^2 t^2 + \cdots) = 1$ for each $i$. Take the product over $i = 1, \dots, m$ in $\mathbb{Z}[x_1, \dots, x_m][\![t]\!]$. The product of the first factors is $\sum_k (-1)^k e_k t^k$, since a term of degree $k$ in $t$ chooses $k$ different factors $-x_i t$. The product of the second factors has at $t^j$ the sum of all monomials of degree $j$, which is $h_j(x_1, \dots, x_m)$. So @eq:symf-eh holds in $\Lambda_m$ for every $n \ge 1$. Its left side has the degree $n$. Take $m = n$, and @prop:symf-truncation carries the identity to $\Lambda$.

Now the map. By @thm:symf-fundamental, each $f \in \Lambda$ is $F(e_1, e_2, \dots)$ for one integer polynomial $F$. Put $\omega(f) = F(h_1, h_2, \dots)$. This is a ring homomorphism, and it is the only one with $\omega(e_k) = h_k$. It maps $e_\lambda$ to $h_\lambda$, so it maps $\Lambda^n$ into itself.

We show $\omega(h_n) = e_n$ by induction on $n$. Solve @eq:symf-eh for $h_n$, and also for $e_n$ after the change $i \mapsto n - i$ and multiplication by $(-1)^n$:

$$ h_n = \sum_{i=1}^{n} (-1)^{i-1} e_i h_{n-i} , \qquad e_n = \sum_{i=1}^{n} (-1)^{i-1} h_i e_{n-i} . $$

Apply $\omega$ to the first formula. By induction $\omega(h_{n-i}) = e_{n-i}$ for $i \ge 1$, so $\omega(h_n) = \sum_{i \ge 1} (-1)^{i-1} h_i e_{n-i} = e_n$ by the second formula. Then $\omega^2(e_k) = \omega(h_k) = e_k$. The ring homomorphism $\omega^2$ fixes the generators, so $\omega^2 = 1$. Hence $\omega$ is bijective on each $\Lambda^n$.
:::

We call $\omega$ the **omega involution**. Since each element of $\Lambda_{\mathbb{Q}}$ is a rational multiple of an element of $\Lambda$, the map $\omega$ extends to $\Lambda_{\mathbb{Q}}$ with the same properties.

::: example ex:symf-omega-m (Omega on the monomial functions of degree 2) {lean="none: a worked example"}
From $e_1^2 = m_2 + 2 m_{11}$ we get $m_2 = e_1^2 - 2 e_2$. So $\omega(m_2) = h_1^2 - 2 h_2 = (m_2 + 2 m_{11}) - 2(m_2 + m_{11}) = -m_2$. On the other side, $\omega(m_{11}) = \omega(e_2) = h_2 = m_2 + m_{11}$. So $\omega$ does not map the basis $m_\lambda$ to itself, even up to signs.
:::

The map $\omega$ lives on $\Lambda$, not on the rings $\Lambda_n$. There is no ring homomorphism $\omega_1$ of $\Lambda_1$ with $\omega_1 \circ \pi_1 = \pi_1 \circ \omega$: we have $\pi_1(e_2) = 0$, but $\pi_1(\omega(e_2)) = \pi_1(h_2) = x_1^2 \neq 0$.

## The complete functions as generators

::: corollary cor:symf-complete-generators (Complete functions generate) {lean="none: no ring of symmetric functions in Mathlib"}
For each $d \ge 0$, the $h_\lambda$ with $\lambda \vdash d$ form a basis of $\Lambda^d$. So $\Lambda = \mathbb{Z}[h_1, h_2, \dots]$, and the $h_k$ are algebraically independent. In $n$ variables, $h_1, \dots, h_n$ generate $\Lambda_n$, and they are algebraically independent there.
:::

::: proof
The bijection $\omega$ of $\Lambda^d$ maps the basis $e_\lambda$ to $h_\lambda$, so the $h_\lambda$ are a basis. The rest of the first claim follows as in Step 3 of the proof of @thm:symf-fundamental.

For $n$ variables, $\omega$ does not help, and we argue directly. Write $\bar{f}$ for $\pi_n(f)$. Apply $\pi_n$ to the formula for $e_k$ in the proof of @thm:symf-omega. By induction on $k$, each $\bar{e}_k$ with $k \le n$ is a polynomial in $\bar{h}_1, \dots, \bar{h}_k$. By @thm:symf-fundamental, $\bar{h}_1, \dots, \bar{h}_n$ generate $\Lambda_n$.

Each $\bar{h}_k$ is homogeneous of degree $k$. So the part of degree $d$ of a polynomial in $\bar{h}_1, \dots, \bar{h}_n$ is a combination of the products $\bar{h}_\nu$ with $\nu \vdash d$ and $\nu_1 \le n$. These products therefore span $\Lambda_n^d$. By conjugation, the number of such $\nu$ is the number of $\lambda \vdash d$ with $\ell(\lambda) \le n$. This is the rank $r$ of $\Lambda_n^d$, by @prop:symf-monomial-basis. Now $\Lambda_n^d$ lies in the vector space over $\mathbb{Q}$ with the basis $m_\lambda(x_1, \dots, x_n)$, of dimension $r$. Our $r$ products span it, so they are linearly independent over $\mathbb{Q}$, and so over $\mathbb{Z}$. Different monomials in $\bar{h}_1, \dots, \bar{h}_n$ are different $\bar{h}_\nu$, so a polynomial relation among them has only zero coefficients.
:::

The proof cannot use the polynomials $\bar{h}_k$ with $k > n$ as generators. They are not $0$, but they are polynomials in $\bar{h}_1, \dots, \bar{h}_n$. For example, in one variable $\bar{h}_2 = x_1^2 = \bar{h}_1^2$, while in $\Lambda$ the element $h_2 - h_1^2 = -m_{11}$ is not $0$.

::: check chk:symf-complete
1. Check @eq:symf-eh for $n = 2$ in the basis $m_\lambda$.
2. Write $h_3(x_1, x_2)$ as a polynomial in $e_1(x_1, x_2)$ and $e_2(x_1, x_2)$, and test your answer at $x_1 = x_2 = 1$.
3. Compute $\omega(m_{21})$ in the basis $m_\mu$.
:::
