---
title: The end of the proof
---

After $J_1$ steps the functions $\varphi_m$ have more zeros than there are coefficients. Does it follow that all coefficients are zero? For sums of exponentials a determinant gives the answer.

::: lemma lem:dbak-exponential (Exponential polynomials with many zeros) {lean="none: not in the pinned Mathlib in this form"}
Let $a_1, \dots, a_s$ be distinct nonzero complex numbers, let $D_1, \dots, D_s \geq 1$ be integers, and let $P_i$ be a complex polynomial of degree at most $D_i - 1$. Suppose that
$$ u(l) = \sum_{i=1}^sP_i(l)a_i^l = 0 \qquad\text{for } l = 1, 2, \dots, D_1 + \dots + D_s . $$ {#eq:dbak-exponential}
Then all $P_i$ are zero.
:::

Read @eq:dbak-exponential as a linear system for the coefficients of the $P_i$. It has as many equations as unknowns, and the lemma says that its determinant is not zero. For $D_1 = \dots = D_s = 1$ this determinant has the rows $(a_1^l, \dots, a_s^l)$, and it is
$$ \det(a_i^l) = a_1\cdots a_s\prod_{i<j}(a_j - a_i) . $$ {#eq:dbak-vandermonde}

::: proof
Suppose that not all $P_i$ are zero. Leave out the zero ones, and let $D_i = \deg P_i + 1$ for the others. The sum $E = D_1 + \dots + D_s$ becomes smaller or stays the same, so @eq:dbak-exponential still holds for $1 \leq l \leq E$. We get a contradiction by induction on $E$. If $E = 1$, then $u(1) = P_1a_1$ with a constant $P_1 \neq 0$, and this is not $0$.

Let $E \geq 2$ and $v(l) = u(l + 1) - a_1u(l)$. Then $v(l) = 0$ for $1 \leq l \leq E - 1$, and $v(l) = \sum_iQ_i(l)a_i^l$ with $Q_i(x) = a_iP_i(x + 1) - a_1P_i(x)$. For $i \geq 2$ the leading coefficient of $Q_i$ is $a_i - a_1 \neq 0$ times the one of $P_i$, so $Q_i \neq 0$ has the same degree as $P_i$. The polynomial $Q_1 = a_1(P_1(x + 1) - P_1(x))$ is zero if $P_1$ is constant, and otherwise it has the degree $\deg P_1 - 1$. As $E \geq 2$, not all $Q_i$ are zero. The sum of the numbers $\deg Q_i + 1$ over the nonzero $Q_i$ is $E - 1$. This contradicts the induction hypothesis for $E - 1$.
:::

## The theorem without the number 1

::: proof (Proof of @thm:dbak-homogeneous)
*Part 1: the logarithms only.* Suppose that @eq:dbak-relation holds. Let $J_1 = 16n^2 + 8n$, and let $N$ be large. By @prop:dbak-extrapolation we have $\varphi_m(l) = 0$ for $1 \leq l \leq S_{J_1} = N^{2n+2}$ and $\lvert m\rvert \leq T_{J_1} = N^2/2^{J_1}$. For large $N$ also
$$ L + 1 \leq N^2, \qquad (L + 1)^{n+1} \leq S_{J_1}, \qquad L \leq T_{J_1} . $$ {#eq:dbak-end-sizes}
The last inequality needs $N^{1/(4n)} \geq 2^{J_1}$.

*Classes.* Put two vectors $\lambda, \lambda'$ in one class if $\alpha_1^{\lambda_1}\cdots\alpha_n^{\lambda_n} = \alpha_1^{\lambda'_1}\cdots\alpha_n^{\lambda'_n}$. For a class $C$ let $a_C$ be this number. For $\lambda \in C$ we have $e^{\ell(\lambda)l} = a_C^l$, so
$$ \varphi_m(l) = \sum_C\Bigl(\sum_{\lambda \in C}p(\lambda)\gamma(\lambda)^m\Bigr)a_C^l . $$
The numbers $a_C$ are distinct and not $0$, and there are at most $(L + 1)^n$ classes. @Lem:dbak-exponential with constant polynomials gives
$$ \sum_{\lambda \in C}p(\lambda)\gamma(\lambda)^m = 0 \qquad\text{for each class } C \text{ and all } \lvert m\rvert \leq T_{J_1} . $$ {#eq:dbak-class}

*One class.* How can $\lambda \neq \lambda'$ be in one class? Then $\ell(\lambda - \lambda')$ is a multiple of $2\pi i$. The map $\ell \colon \mathbb{Z}^n \to \mathbb{C}$ is injective, because the logarithms are independent. So the vectors $\mu \in \mathbb{Z}^n$ with $\ell(\mu) \in 2\pi i\mathbb{Z}$ form a group that is isomorphic to a subgroup of $\mathbb{Z}$. If this group is $0$, then $C$ has one element, and @eq:dbak-class for $m = 0$ gives $p(\lambda) = 0$.

Otherwise let $\tau \neq 0$ generate the group. Then $C$ consists of vectors $\lambda^0 + t\tau$ with integers $t$. Some coordinate of $\tau$ is not $0$, and the coordinates of the vectors are between $0$ and $L$, so there are at most $L + 1$ values of $t$. By @lem:dbak-exponents there is an index $r$ with $\gamma_r(\tau) \neq 0$. The numbers
$$ x_t = \gamma_r(\lambda^0 + t\tau) = \gamma_r(\lambda^0) + t\,\gamma_r(\tau) $$
are distinct. Take $m = ke_r$ with $k = 0, 1, \dots, L$ in @eq:dbak-class. These orders are allowed, because $L \leq T_{J_1}$. We get $\sum_tp(\lambda^0 + t\tau)x_t^k = 0$ for $0 \leq k \leq L$. This says that $\sum_tp(\lambda^0 + t\tau)G(x_t) = 0$ for each polynomial $G$ of degree at most $L$. For one $t_0$ choose $G$ with the value $1$ at $x_{t_0}$ and $0$ at the other $x_t$, which are at most $L$ numbers. So $p(\lambda^0 + t_0\tau) = 0$.

Thus all $p(\lambda)$ are $0$. This contradicts @prop:dbak-auxiliary. So $\log\alpha_1, \dots, \log\alpha_n$ are linearly independent over $\overline{\mathbb{Q}}$.

*Part 2: together with the number 1.* Suppose that $1, \log\alpha_1, \dots, \log\alpha_n$ are linearly dependent over $\overline{\mathbb{Q}}$. By part 1 the coefficient of $1$ is not $0$ in such a relation. The others are not all $0$. We number the $\alpha_i$ again and divide:
$$ \beta_0 + \beta_1\log\alpha_1 + \dots + \beta_{n-1}\log\alpha_{n-1} = \log\alpha_n, \qquad \beta_0 \neq 0 . $$ {#eq:dbak-relation-one}
Now $n = 1$ is allowed. The field $K$ and the integer $D$ also take care of $\beta_0$. We go through the proof again and say what changes. The parameter $L$ is the same, but there is one more index and one more variable: $\lambda = (\lambda_0, \lambda_1, \dots, \lambda_n)$ with $0 \leq \lambda_i \leq L$ and $m = (m_0, m_1, \dots, m_{n-1})$. The numbers $\ell(\lambda)$ and $\gamma_r(\lambda)$ are as in @eq:dbak-gamma, without $\lambda_0$, and
$$ \Phi(z_0, \dots, z_{n-1}) = \sum_\lambda p(\lambda)z_0^{\lambda_0}\exp\Bigl(\lambda_n\beta_0z_0 + \sum_{r=1}^{n-1}\gamma_r(\lambda)z_r\log\alpha_r\Bigr) . $$ {#eq:dbak-phi-one}
By @eq:dbak-relation-one, $\ell(\lambda) = \lambda_n\beta_0 + \sum_r\gamma_r(\lambda)\log\alpha_r$. So on the diagonal the term is $p(\lambda)z^{\lambda_0}e^{\ell(\lambda)z}$.

*The functions.* The $k$-th derivative of $z^{\lambda_0}e^{\lambda_n\beta_0z}$ is $q_k(\lambda, z)e^{\lambda_n\beta_0z}$ with the polynomial
$$ q_k(\lambda, z) = \sum_{j=0}^{\min(k, \lambda_0)}\binom kj\frac{\lambda_0!}{(\lambda_0 - j)!}z^{\lambda_0 - j}(\lambda_n\beta_0)^{k-j} . $$
The derivative of $\Phi$ of the order $m$ on the diagonal is $(\log\alpha_1)^{m_1}\cdots(\log\alpha_{n-1})^{m_{n-1}}\varphi_m(z)$ with
$$ \varphi_m(z) = \sum_\lambda p(\lambda)q_{m_0}(\lambda, z)\gamma_1(\lambda)^{m_1}\cdots\gamma_{n-1}(\lambda)^{m_{n-1}}e^{\ell(\lambda)z} , $$ {#eq:dbak-phi-m-one}
and the chain rule gives $\varphi_m' = \varphi_{m+e_0} + \sum_{r=1}^{n-1}\log\alpha_r \cdot \varphi_{m+e_r}$.

*The estimates.* We have $\lvert q_k(\lambda, z)\rvert \leq (cL)^k\max(1, \lvert z\rvert)^L$, and $\max(1, \lvert z\rvert)^L \leq e^{L\lvert z\rvert}$. For an integer $l \geq 0$ the number $D^kq_k(\lambda, l)$ is an algebraic integer of $K$, and its conjugates have the same bound. So @lem:dbak-values holds without change. In @prop:dbak-auxiliary there are now at most $(N^2 + 1)^nN \leq 2^nN^{2n+1}$ equations. The number of unknowns is $(L + 1)^{n+1} > N^{2n + 2 - (n+1)/(4n)} \geq N^{2n + 3/2}$, because $n + 1 \leq 2n$. This is large enough for Siegel's lemma, with an exponent at most $1$. The coefficients have the additional factor $N^L$ at most, and $N^L \leq e^{LN}$. So the proposition gives integers $p(\lambda)$, not all zero, as before. @Prop:dbak-extrapolation used only these two results and the formula for $\varphi_m'$, so it holds with the same $S_J$ and $T_J$.

*The end.* Take $m_0 = 0$ in @eq:dbak-phi-m-one, so $q_0(\lambda, z) = z^{\lambda_0}$. Classes are formed with $\lambda_1, \dots, \lambda_n$ as before. Then $\varphi_m(l)$ is a sum over the classes of a polynomial in $l$ of degree at most $L$, times $a_C^l$. This is an exponential polynomial with $\sum D_i \leq (L + 1)^{n+1} \leq S_{J_1}$. By @lem:dbak-exponential the coefficient of each power $l^{\lambda_0}$ is $0$. So @eq:dbak-class holds for each class and each fixed $\lambda_0$, with $\gamma^m$ for $m_0 = 0$ and $\lvert m\rvert \leq T_{J_1}$. The rest is as in part 1, with one exception. Let $\tau \in \mathbb{Z}^n$ generate the group of the vectors with $\ell \in 2\pi i\mathbb{Z}$. If $\tau = 0$, then each class has one element, and all $p(\lambda)$ are $0$. So let $\tau \neq 0$. We need $\gamma_r(\tau) \neq 0$ for some $r \geq 1$. Suppose that all $\gamma_r(\tau)$ are $0$, or that $n = 1$. Then $\ell(\tau) = \tau_n\beta_0 + \sum_r\gamma_r(\tau)\log\alpha_r = \tau_n\beta_0$. But $\ell(\tau) = 2\pi ik$ with an integer $k$, and $k \neq 0$, because $\ell$ is injective. So $\pi = \tau_n\beta_0/(2ik)$ is algebraic. This contradicts Lindemann's theorem (@thm:dliu-pi). So such an $r$ exists, all $p(\lambda)$ are $0$, and this is the contradiction.
:::

::: corollary cor:dbak-products (Forms with algebraic coefficients) {lean="none: rests on Baker's theorem"}
Let $\alpha_1, \dots, \alpha_n$ be nonzero algebraic numbers with fixed logarithms, and let $\beta_1, \dots, \beta_n$ be algebraic. Then $\beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n$ is $0$ or transcendental.
:::

::: proof
Let the number be $\Lambda \neq 0$. Choose among the $\log\alpha_i$ a basis of the $\mathbb{Q}$-vector space that they span, and write $\Lambda$ as a combination of this basis with algebraic coefficients. They are not all $0$. By @thm:dbak-homogeneous, $\Lambda$ is not equal to an algebraic number $\beta \cdot 1$.
:::

So $\pi + \sqrt2\log2$ is transcendental: take $\log1 = 2\pi i$ and $\log2$.

## From not zero to a lower bound

::: remark rem:dbak-first-bound (Baker's first bound)
Let now $\Lambda = \beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n$ with fixed $\alpha_i$ and changing $\beta_i$, and suppose that $\Lambda$ is not $0$ but tiny. In the proof we replace one $\log\alpha_n$ by the sum of the others. Then the value at $l$ is not an algebraic number, but it is near one. In each step "zero" becomes "tiny", and the maximum principle gets an error term. Now $N$ is a power of $\log B$, where $B \geq 2$ bounds the $\beta_i$. For the last contradiction $\lvert\Lambda\rvert$ must be smaller than $e^{-N^k}$ with an exponent $k$ that depends only on $n$. So the proof gives an explicit lower bound.

Baker's statement of 1966 is this [@baker1966]. Let $\log\alpha_1, \dots, \log\alpha_n$ and $2\pi i$ be linearly independent over $\mathbb{Q}$, and let $\kappa > n + 1$. Let the $\beta_i$ be algebraic, not all $0$, with degrees at most $d$, and let the coefficients of their primitive minimal polynomials be at most $B$ in absolute value. Then
$$ \lvert\beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n\rvert > C\,e^{-(\log B)^\kappa} , $$ {#eq:dbak-first-bound}
where $C > 0$ can be computed from $n$, $\kappa$, $d$ and the $\log\alpha_i$. In the second paper the condition on $2\pi i$ is not needed, but $\kappa > 2n + 1$ [@baker1967]. Masser's memoir also has the exact conditions [@masser2021, Section 4]. @Exr:dbak-two-logs does the case of two logarithms with a larger $\kappa$.
:::

This is weaker than each $B^{-C}$, because $\kappa > 1$. But a solution of an equation with an unknown exponent $B$ often gives $\lvert\Lambda\rvert < e^{-\delta B}$ with some $\delta > 0$. Then $\delta B < (\log B)^\kappa + \log\frac1C$, and $B$ is bounded.

::: check chk:dbak-proof
1. Let $n = 1$ and $\alpha = -1$ with $\log\alpha = i\pi$. Find the group of the vectors with $\ell \in 2\pi i\mathbb{Z}$ and its generator $\tau$.
2. Write the determinant @eq:dbak-vandermonde for $a_1 = 2$ and $a_2 = 3$, and check the formula.
3. In part 1 of the proof, where do we use the zeros at many points, and where the many derivatives?
:::
