---
title: "Thương của hai định thức"
source: content/D6-algebraic-combinatorics/04-schur-functions/04-schf-bialternant.md
source_hash: "35c0e839"
translator: agent
reviewed_by: ""
---

Trong mục này, $n \ge 1$ cố định, và $R_n$ là vành các chuỗi lũy thừa hình thức theo $x_1, \dots, x_n, y_1, \dots, y_n$ với hệ số nguyên. Nó là ảnh của $\pi_n$ trên $\mathbb{Z}[\![x, y]\!]$ (@sec:hinn-kernel), với cùng phép nhân. Trong $R_n$, mỗi $1 - x_i y_j$ có nghịch đảo $\sum_{k \ge 0} x_i^k y_j^k$. Các quy tắc của định thức đúng trên mọi vành giao hoán, vì chúng suy ra từ công thức của @thm:det-formula bằng các đẳng thức đa thức theo các phần tử của ma trận. Bổ đề tiếp theo tính **định thức Cauchy** $\det \bigl( 1/(1 - x_i y_j) \bigr)$.

::: lemma lem:schf-cauchy-determinant (Định thức Cauchy) {lean="none: cần ma trận trên một vành chuỗi lũy thừa và phép quy nạp với các phép biến đổi hàng, dài"}
Trong $R_n$,

$$ \det \Bigl( \frac{1}{1 - x_i y_j} \Bigr)_{i, j = 1}^{n} = \frac{a_\delta(x) \, a_\delta(y)}{\prod_{i, j = 1}^{n} (1 - x_i y_j)} . $$ {#eq:schf-cauchy-determinant}
:::

::: proof
Viết $D_n$ cho định thức này. Với $n = 1$, cả hai vế đều bằng $1/(1 - x_1 y_1)$. Cho $n \ge 2$. Với $i < n$, lấy hàng $i$ trừ đi hàng $n$. Vì

$$ \frac{1}{1 - x_i y_j} - \frac{1}{1 - x_n y_j} = \frac{(x_i - x_n) \, y_j}{(1 - x_i y_j)(1 - x_n y_j)} , $$

ta có thể đưa nhân tử $x_i - x_n$ ra khỏi hàng $i$ với mỗi $i < n$, và đưa nhân tử $1/(1 - x_n y_j)$ ra khỏi cột $j$ với mỗi $j$. Bây giờ các phần tử ở hàng $i < n$ là $y_j/(1 - x_i y_j)$, và mọi phần tử của hàng $n$ bằng $1$. Với $j < n$, lấy cột $j$ trừ đi cột $n$. Vì

$$ \frac{y_j}{1 - x_i y_j} - \frac{y_n}{1 - x_i y_n} = \frac{y_j - y_n}{(1 - x_i y_j)(1 - x_i y_n)} , $$

hàng $n$ trở thành $(0, \dots, 0, 1)$. Khai triển theo hàng $n$. Trong khối còn lại cỡ $n - 1$, đưa $y_j - y_n$ ra khỏi cột $j$ và đưa $1/(1 - x_i y_n)$ ra khỏi hàng $i$. Phần còn lại là $D_{n-1}$ theo $x_1, \dots, x_{n-1}$ và $y_1, \dots, y_{n-1}$. Vậy

$$ \begin{aligned} D_n &= \frac{\prod_{i < n} (x_i - x_n) \prod_{j < n} (y_j - y_n)}{\prod_{j \le n} (1 - x_n y_j) \prod_{i < n} (1 - x_i y_n)} \, D_{n-1} . \end{aligned} $$

Mẫu số có một nhân tử $1 - x_i y_j$ cho mỗi cặp với $i = n$ hoặc $j = n$. Theo dạng tích $a_\delta = \prod_{i < j} (x_i - x_j)$ của @sec:schf-alternants, tử số là thương của $a_\delta(x) a_\delta(y)$ cho cùng tích đó theo $n - 1$ biến mỗi loại. Quy nạp theo $n$ cho @eq:schf-cauchy-determinant.
:::

Với $n = 2$, vế trái là $1/((1 - x_1 y_1)(1 - x_2 y_2)) - 1/((1 - x_1 y_2)(1 - x_2 y_1))$. Khi quy đồng mẫu số, tử số là $(1 - x_1 y_2)(1 - x_2 y_1) - (1 - x_1 y_1)(1 - x_2 y_2) = (x_1 - x_2)(y_1 - y_2)$, đúng như bổ đề nói.

Giờ ta khai triển vế trái theo một cách khác. Theo @thm:det-formula,

$$ \det \Bigl( \frac{1}{1 - x_i y_j} \Bigr) = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \prod_{j=1}^{n} \sum_{\beta_j \ge 0} x_{\sigma(j)}^{\beta_j} y_j^{\beta_j} = \sum_{\beta \in \mathbb{N}^n} a_\beta(x) \, y^\beta . $$

Mỗi hệ số của một đơn thức là một tổng hữu hạn, nên thứ tự của các tổng không quan trọng. Theo sự kiện 1 của @sec:schf-alternants, $a_\beta(x) = 0$ nếu hai thành phần của $\beta$ bằng nhau. Các $\beta$ còn lại là các vectơ $(\alpha_{\tau(1)}, \dots, \alpha_{\tau(n)})$ với $\alpha = \lambda + \delta$, $\ell(\lambda) \le n$ và $\tau \in S_n$. Với $\beta$ như vậy, ta có $a_\beta(x) = \operatorname{sgn}(\tau) a_\alpha(x)$, và $\sum_\tau \operatorname{sgn}(\tau) y^\beta = a_\alpha(y)$ theo @eq:schf-alternant. Vậy

$$ \det \Bigl( \frac{1}{1 - x_i y_j} \Bigr)_{i, j = 1}^{n} = \sum_{\ell(\lambda) \le n} a_{\lambda + \delta}(x) \, a_{\lambda + \delta}(y) . $$ {#eq:schf-cauchy-expansion}

Với một phân hoạch $\lambda$ sao cho $\ell(\lambda) \le n$, viết $\tilde{s}_\lambda = a_{\lambda + \delta}/a_\delta$. Theo @prop:schf-alternants, nó nằm trong $\Lambda_n$, và các $\tilde{s}_\lambda$ lập thành một $\mathbb{Z}$-cơ sở của $\Lambda_n$. **Công thức thương hai định thức luân phiên** nói rằng $\tilde{s}_\lambda$ là đa thức Schur.

::: theorem thm:schf-bialternant (Công thức thương hai định thức luân phiên) {lean="none: Mathlib có SemistandardYoungTableau và Matrix.det_vandermonde, nhưng không có đa thức Schur"}
Cho $n \ge 1$ và cho $\lambda$ là một phân hoạch. Nếu $\ell(\lambda) \le n$, thì

$$ s_\lambda(x_1, \dots, x_n) = \frac{a_{\lambda + \delta}}{a_\delta} = \frac{\det \bigl( x_i^{\lambda_j + n - j} \bigr)_{i, j = 1}^{n}}{\det \bigl( x_i^{n - j} \bigr)_{i, j = 1}^{n}} . $$ {#eq:schf-bialternant}

Nếu $\ell(\lambda) > n$, thì $s_\lambda(x_1, \dots, x_n) = 0$. Các $s_\lambda(x_1, \dots, x_n)$ với $\ell(\lambda) \le n$ lập thành một $\mathbb{Z}$-cơ sở của $\Lambda_n$.
:::

::: proof
Trường hợp $\ell(\lambda) > n$ là @lem:schf-first-column. Khẳng định cuối suy ra từ khẳng định đầu và @prop:schf-alternants. Với khẳng định đầu, ta tính nhân Cauchy $\prod_{i, j \le n} 1/(1 - x_i y_j)$ theo hai cách.

Kế hoạch của chứng minh gồm bốn bước:

1. Quy tắc Pieri cho định thức luân phiên viết $h_\mu(x_1, \dots, x_n)$ theo các $\tilde{s}_\lambda$.
2. Với bước 1, nhân Cauchy trở thành $\sum_\lambda \tilde{s}_\lambda(x) s_\lambda(y)$.
3. Với định thức Cauchy, nhân Cauchy trở thành $\sum_\lambda \tilde{s}_\lambda(x) \tilde{s}_\lambda(y)$.
4. Các $\tilde{s}_\lambda(x)$ độc lập tuyến tính, nên ta so sánh các hệ số của chúng.

Bước 1. Cho $\mu = (\mu_1, \dots, \mu_r)$ là một phân hoạch. Ta khẳng định rằng theo $n$ biến

$$ h_\mu = \sum_{\ell(\lambda) \le n} K_{\lambda\mu} \, \tilde{s}_\lambda . $$ {#eq:schf-h-in-tilde}

Áp dụng @lem:schf-alternant-pieri $r$ lần, với $k = \mu_1, \dots, \mu_r$. Ta được $a_\delta h_{\mu_1} \cdots h_{\mu_r} = \sum a_{\lambda + \delta}$, trong đó tổng chạy qua các xích $\varnothing = \lambda^{(0)} \subseteq \dots \subseteq \lambda^{(r)} = \lambda$ sao cho $\lambda^{(t)}/\lambda^{(t-1)}$ là một dải ngang gồm $\mu_t$ ô và $\ell(\lambda^{(t)}) \le n$. Trong một xích, $\ell(\lambda^{(t)}) \le \ell(\lambda)$, nên điều kiện cuối nói rằng $\ell(\lambda) \le n$. Theo @lem:ptab-strips, các xích kết thúc tại $\lambda$ tương ứng với các bảng Young có hình dạng $\lambda$ và trọng số $\mu$. Có $K_{\lambda\mu}$ bảng Young như vậy. Chia cho $a_\delta$.

Bước 2. Áp dụng $\pi_n$ cho @eq:hinn-kernel-hm. Khi đó $m_\mu(y_1, \dots, y_n) = 0$ với $\ell(\mu) > n$, và cùng với @eq:schf-h-in-tilde

$$ \begin{aligned} \prod_{i, j \le n} \frac{1}{1 - x_i y_j} &= \sum_\mu h_\mu(x) \, m_\mu(y) = \sum_{\ell(\lambda) \le n} \tilde{s}_\lambda(x) \sum_\mu K_{\lambda\mu} \, m_\mu(y) \\ &= \sum_{\ell(\lambda) \le n} \tilde{s}_\lambda(x) \, s_\lambda(y) . \end{aligned} $$

Bước cuối là @eq:schf-kostka theo các biến $y_1, \dots, y_n$. Mọi tổng chạy qua các phân hoạch của từng bậc riêng rẽ, nên mỗi hệ số là một tổng hữu hạn.

Bước 3. Theo @eq:schf-cauchy-determinant và @eq:schf-cauchy-expansion,

$$ \begin{aligned} a_\delta(x) \, a_\delta(y) \prod_{i, j \le n} \frac{1}{1 - x_i y_j} &= \sum_{\ell(\lambda) \le n} a_{\lambda+\delta}(x) \, a_{\lambda+\delta}(y) \\ &= a_\delta(x) \, a_\delta(y) \sum_{\ell(\lambda) \le n} \tilde{s}_\lambda(x) \, \tilde{s}_\lambda(y) . \end{aligned} $$

Ta có thể giản ước $a_\delta(x) a_\delta(y)$, vì một đa thức khác 0 không phải là ước của 0 trong $R_n$. Thật vậy, nếu $P \ne 0$ và $F \ne 0$, gọi $P_a$ và $F_b$ là các phần thuần nhất khác 0 có bậc thấp nhất của chúng. Khi đó phần bậc $a + b$ của $PF$ là $P_a F_b \ne 0$, vì $\mathbb{Z}[x_1, \dots, y_n]$ là một miền nguyên (@prop:pring-several-domain). Vậy nhân Cauchy bằng $\sum_\lambda \tilde{s}_\lambda(x) \tilde{s}_\lambda(y)$.

Bước 4. Các bước 2 và 3 cho $\sum_\lambda \tilde{s}_\lambda(x) \bigl( s_\lambda(y) - \tilde{s}_\lambda(y) \bigr) = 0$. Cố định $\beta \in \mathbb{N}^n$, và gọi $c_\lambda$ là hệ số của $y^\beta$ trong $s_\lambda(y) - \tilde{s}_\lambda(y)$. Nó bằng $0$ trừ khi $\lvert \lambda \rvert = \lvert \beta \rvert$. Hệ số của $y^\beta$ trong cả tổng là tổng hữu hạn $\sum_\lambda c_\lambda \tilde{s}_\lambda(x)$, và nó bằng $0$. Các $\tilde{s}_\lambda$ độc lập tuyến tính theo @prop:schf-alternants, nên mỗi $c_\lambda = 0$. Điều này đúng với mỗi $\beta$, nên $s_\lambda = \tilde{s}_\lambda$ theo $n$ biến.
:::

## Trở lại các giải đấu

Giờ ta chứng minh khẳng định của @sec:schf-opening. Bậc thang $\delta = (n - 1, \dots, 1, 0)$ là một phân hoạch với $\ell(\delta) \le n$, và $\delta + \delta = 2\delta$. Định thức luân phiên $a_{2\delta}$ có các phần tử $x_i^{2(n-j)} = (x_i^2)^{n-j}$. Vậy nó là $a_\delta$ khi thay $x_i$ bằng $x_i^2$, và

$$ s_\delta(x_1, \dots, x_n) = \frac{a_{2\delta}}{a_\delta} = \prod_{1 \le i < j \le n} \frac{x_i^2 - x_j^2}{x_i - x_j} = \prod_{1 \le i < j \le n} (x_i + x_j) . $$ {#eq:schf-staircase}

Vậy các bảng Young có hình dạng $(n - 1, \dots, 1)$ với các số không quá $n$ có cùng các tích như các giải đấu giữa $n$ người chơi. Tại $x_1 = \dots = x_n = 1$, có $2^{n(n-1)/2}$ bảng Young như vậy. Chứng minh không cho một song ánh giữa các bảng Young và các giải đấu, và @exr:schf-staircase yêu cầu đếm chúng theo một cách khác.

::: check chk:schf-bialternant
1. Tính $s_{(1,1)}(x_1, x_2, x_3)$ từ @eq:schf-bialternant. Nó là hàm nào của Chương 2?
2. Trong bước 4, vì sao tổng theo $\lambda$ là hữu hạn với mỗi $\beta$ cố định?
3. Đếm các bảng Young có hình dạng $(3, 2, 1)$ với các số không quá $4$ bằng @eq:schf-staircase.
:::
