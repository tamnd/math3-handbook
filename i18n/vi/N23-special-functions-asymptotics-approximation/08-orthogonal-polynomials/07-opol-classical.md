---
title: "Các họ cổ điển"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/07-opol-classical.md
source_hash: "374ce074"
translator: agent
reviewed_by: ""
---

## Các định nghĩa

Ba hàm trọng xuất hiện nhiều lần: một tích các lũy thừa trên một khoảng bị chặn, một lũy thừa nhân với $e^{-x}$ trên một nửa đường thẳng, và $e^{-x^2}$ trên cả đường thẳng. Các đa thức của chúng có công thức tường minh. Theo truyền thống, các đa thức này không được chuẩn hóa để có chuẩn bằng 1. Một giá trị hoặc một hệ số cố định thừa số hằng.

Trong mục này, $\alpha, \beta > -1$ là các số thực, nên các hàm trọng khả tích. [[pochhammer-symbol|Ký hiệu Pochhammer]] $(a)_n = a(a+1) \cdots (a+n-1)$ là ký hiệu của @eq:gmfn-pochhammer.

::: definition def:opol-classical (Các họ cổ điển) {lean="none: Mathlib có các đa thức Hermite với một hàm trọng khác, các đa thức Legendre dịch chuyển và các đa thức Chebyshev, nhưng không có các họ này"}
Với $n \ge 0$, các đa thức của bảng có bậc $n$. Mỗi đa thức trực giao, đối với hàm trọng của mình, với mọi đa thức bậc nhỏ hơn $n$. Cột cuối cố định thừa số hằng.

| Tên | Ký hiệu | Hàm trọng | Chuẩn hóa |
|---|---|---|---|
| Jacobi | $P_n^{(\alpha,\beta)}$ | $(1 - x)^\alpha (1 + x)^\beta$ trên $(-1, 1)$ | $P_n^{(\alpha,\beta)}(1) = \frac{(\alpha + 1)_n}{n!}$ |
| Gegenbauer | $C_n^{(\lambda)}$, $\lambda > -\frac12$, $\lambda \ne 0$ | $(1 - x^2)^{\lambda - 1/2}$ trên $(-1, 1)$ | $C_n^{(\lambda)}(1) = \frac{(2\lambda)_n}{n!}$ |
| Laguerre | $L_n^{(\alpha)}$ | $x^\alpha e^{-x}$ trên $(0, \infty)$ | $L_n^{(\alpha)}(0) = \frac{(\alpha + 1)_n}{n!}$ |
| Hermite | $H_n$ | $e^{-x^2}$ trên $\mathbb{R}$ | hệ số của $x^n$ là $2^n$ |

Dòng đầu là một **đa thức Jacobi**, dòng thứ hai là một **đa thức Gegenbauer** và dòng thứ ba là một **đa thức Laguerre**.
:::

Định nghĩa này có nghĩa. Theo @thm:opol-recurrence, đa thức cần tìm là một bội của $p_n$. Theo @thm:opol-zeros, $p_n$ không có không điểm tại đầu nào của khoảng, nên có đúng một bội nhận giá trị đã cho. Các giá trị đã cho khác 0. Các đa thức Hermite cũng là các đa thức trong N8, vì công thức @eq:plch-rodrigues của N8 có cùng hệ số đầu.

@fig:opol-families cho thấy một đa thức của mỗi họ cùng với hàm trọng của họ đó. Các không điểm nằm ở nơi hàm trọng tập trung.

::: figure fig:opol-families {fig=n23-opol-families width=1}
(a) Đa thức $P_5$ với hàm trọng 1 trên $[-1, 1]$. (b) Đa thức $L_5 = L_5^{(0)}$ với hàm trọng $e^{-x}$. Các phần của đường cong ở trên 4 và ở dưới $-4$ bị cắt bỏ. (c) Đa thức $H_5$ chia cho 100, với hàm trọng $e^{-x^2}$. Các hàm trọng được vẽ bằng nét đứt. Các dấu chấm là các không điểm.
:::

Trong các họ này có nhiều người quen cũ.

- Với $\alpha = \beta = 0$, hàm trọng là 1 và giá trị tại 1 là 1. Vậy $P_n^{(0,0)} = P_n$ là [[legendre-polynomial-ode|đa thức Legendre]] của N4, theo @thm:frob-legendre-orthogonal.
- Các đa thức Gegenbauer là các đa thức Jacobi với $\alpha = \beta = \lambda - \frac12$ và một thừa số khác:
$$ C_n^{(\lambda)} = \frac{(2\lambda)_n}{(\lambda + \frac12)_n} \, P_n^{(\lambda - 1/2, \, \lambda - 1/2)} . $$ {#eq:opol-gegenbauer-jacobi}
- Ta có $C_n^{(1/2)} = P_n$, còn $C_n^{(1)} = U_n$ là đa thức Chebyshev loại hai với hàm trọng $\sqrt{1 - x^2}$ và giá trị $n + 1$ tại 1.
- Với $\alpha = \beta = -\frac12$, hàm trọng là $(1 - x^2)^{-1/2}$, nên $P_n^{(-1/2,-1/2)} = \frac{(1/2)_n}{n!} \, T_n$ theo @ex:opol-chebyshev.

::: pitfall pit:opol-normalization (Cùng tên, khác thừa số)
Trước khi dùng một công thức lấy từ một bảng, bạn hãy xem cách chuẩn hóa. Nhiều cuốn sách và Mathlib lấy hàm trọng $e^{-x^2/2}$ cho các đa thức Hermite và lấy hệ số đầu bằng 1. Các đa thức đó là $2^{-n/2} H_n(x/\sqrt2)$. Một số sách nhân $L_n^{(\alpha)}$ với $n!$. Khi $\lambda = 0$, cách chuẩn hóa của ta sẽ cho $C_n^{(0)} = 0$ với $n \ge 1$, nên ta loại trường hợp này. Giới hạn $\lim_{\lambda \to 0} \frac1\lambda C_n^{(\lambda)} = \frac2n T_n$ thay cho trường hợp đó.
:::

## Các công thức Rodrigues

::: theorem thm:opol-rodrigues (Các công thức Rodrigues) {lean="none: Mathlib có trường hợp Hermite với một hàm trọng khác; mối liên kết sẽ có cùng với tệp Lean của tập này"}
Với $n \ge 0$, và $x$ thuộc khoảng mở của hàm trọng,
$$ P_n^{(\alpha,\beta)}(x) = \frac{(-1)^n}{2^n \, n!} \, (1 - x)^{-\alpha} (1 + x)^{-\beta} \, \frac{d^n}{dx^n} \Big( (1 - x)^{\alpha + n} (1 + x)^{\beta + n} \Big) , $$ {#eq:opol-rodrigues-jacobi}
$$ L_n^{(\alpha)}(x) = \frac{x^{-\alpha} e^x}{n!} \, \frac{d^n}{dx^n} \Big( x^{n + \alpha} e^{-x} \Big) , \qquad H_n(x) = (-1)^n \, e^{x^2} \, \frac{d^n}{dx^n} e^{-x^2} . $$ {#eq:opol-rodrigues}
:::

::: proof
Gọi $w$ là hàm trọng, và đặt $\varphi(x) = 1 - x^2$, $x$ và $1$ trong ba trường hợp. Khi đó
$$ \frac{w'}{w} = \frac{\psi}{\varphi} \qquad \text{với} \quad \psi(x) = \beta - \alpha - (\alpha + \beta) x , \quad \alpha - x , \quad -2x . $$ {#eq:opol-pearson}
Ta nghiên cứu hàm $R_n = \frac1w \, (w \varphi^n)^{(n)}$.

*Hàm này là một đa thức.* Cho $r$ là một đa thức bậc không vượt quá $k$ và cho $m \ge 1$. Khi đó
$$ (w \varphi^m r)' = w \varphi^{m-1} \big( \psi \, r + m \, \varphi' \, r + \varphi \, r' \big) , $$ {#eq:opol-rodrigues-step}
và biểu thức trong ngoặc là một đa thức bậc không vượt quá $k + 1$. Ta bắt đầu với $w \varphi^n$ và dùng công thức này $j$ lần. Vậy $(w \varphi^n)^{(j)} = w \varphi^{n-j} r_j$ với một đa thức $r_j$ bậc không vượt quá $j$, trong đó $j \le n$. Nói riêng, $R_n = r_n$ có bậc không vượt quá $n$.

*Đa thức này trực giao với mọi đa thức bậc thấp hơn.* Cho $q$ là một đa thức bậc nhỏ hơn $n$. Ta lấy tích phân từng phần $n$ lần đối với $\int q \, R_n \, w \, dx = \int q \, (w \varphi^n)^{(n)} \, dx$. Các số hạng biên chứa $(w \varphi^n)^{(j)} = w \varphi^{n-j} r_j$ với $j \le n - 1$. Hàm $w \varphi$ nhân với một đa thức tiến tới 0 tại cả hai đầu của khoảng, vì $\alpha + 1 > 0$ và $\beta + 1 > 0$, hoặc nhờ hàm mũ. Vậy các số hạng biên bằng 0, và tích phân là $(-1)^n \int q^{(n)} w \varphi^n \, dx = 0$. Do đó $R_n$ là một bội của $p_n$.

*Thừa số.* Đối với hàm trọng Jacobi, quy tắc đạo hàm của tích cho
$$ R_n(x) = (1 - x)^{-\alpha} (1 + x)^{-\beta} \sum_{k=0}^n \binom nk \, \Big( (1 - x)^{\alpha + n} \Big)^{(k)} \Big( (1 + x)^{\beta + n} \Big)^{(n-k)} . $$
Số hạng có chỉ số $k$ chứa thừa số $(1 - x)^{n-k}$. Vậy tại $x = 1$ chỉ còn lại số hạng $k = n$, và $R_n(1) = (-1)^n (\alpha + 1)_n \, 2^n$. Nhân với thừa số $\frac{(-1)^n}{2^n n!}$, ta được giá trị trong định nghĩa. Đối với hàm trọng Laguerre, tương tự, tại $x = 0$ chỉ còn lại số hạng mà mọi đạo hàm đều tác động lên $x^{n+\alpha}$, và $R_n(0) = (\alpha + 1)_n$. Đối với hàm trọng Hermite, @eq:opol-rodrigues-step cho $r_{j+1} = -2x \, r_j + r_j'$ với $r_0 = 1$. Vậy $r_n$ có hệ số đầu $(-2)^n$.
:::

Trong @eq:opol-rodrigues-jacobi, ta thay $x$ bằng $-x$ và được tính đối xứng
$$ P_n^{(\alpha,\beta)}(-x) = (-1)^n \, P_n^{(\beta,\alpha)}(x) , \qquad \text{nên} \quad P_n^{(\alpha,\beta)}(-1) = (-1)^n \, \frac{(\beta + 1)_n}{n!} . $$ {#eq:opol-jacobi-symmetry}
Đối với các đa thức Laguerre, quy tắc đạo hàm của tích cho ngay mọi hệ số:
$$ L_n^{(\alpha)}(x) = \sum_{k=0}^n \frac{(-x)^k}{k!} \cdot \frac{(\alpha + k + 1)_{n-k}}{(n - k)!} . $$ {#eq:opol-laguerre-sum}
Ví dụ, $L_1^{(\alpha)}(x) = \alpha + 1 - x$ và $L_2^{(0)}(x) = 1 - 2x + \frac{x^2}2$.

## Các phương trình vi phân

::: proposition prop:opol-classical-ode (Các phương trình cấp hai) {lean="none: Mathlib không có phương trình vi phân của các họ này"}
1. Các đa thức $y = P_n^{(\alpha,\beta)}$, $y = L_n^{(\alpha)}$ và $y = H_n$ lần lượt thỏa mãn
$$ (1 - x^2) \, y'' + \big( \beta - \alpha - (\alpha + \beta + 2) x \big) \, y' + n (n + \alpha + \beta + 1) \, y = 0 , $$ {#eq:opol-ode-jacobi}
$$ x \, y'' + (\alpha + 1 - x) \, y' + n \, y = 0 , \qquad y'' - 2x \, y' + 2n \, y = 0 . $$ {#eq:opol-ode}
2. Với [[hypergeometric-function|hàm siêu bội]] $F$ của @def:hygf-gauss
$$ P_n^{(\alpha,\beta)}(x) = \frac{(\alpha + 1)_n}{n!} \, F \Big( -n, \; n + \alpha + \beta + 1; \; \alpha + 1; \; \frac{1 - x}{2} \Big) . $$ {#eq:opol-hypergeometric}
:::

::: proof
*Phần 1.* Đặt $Dy = \frac1w (w \varphi \, y')'$. Theo @eq:opol-rodrigues-step với $m = 1$, ta có $Dy = \varphi \, y'' + (\psi + \varphi') \, y'$. Trong ba trường hợp, $\psi + \varphi'$ là $\beta - \alpha - (\alpha + \beta + 2) x$, $\alpha + 1 - x$ và $-2x$. Vậy $D$ đưa một đa thức đến một đa thức có bậc bằng hoặc thấp hơn. Với các đa thức $y$ và $q$, ta lấy tích phân từng phần, và các số hạng biên bằng 0 như trước:
$$ \int (Dy) \, q \, w \, dx = -\int w \varphi \, y' q' \, dx = \int y \, (Dq) \, w \, dx . $$
Cho $y$ là đa thức bậc $n$ của họ, và cho $q$ có bậc nhỏ hơn $n$. Khi đó $Dq$ có bậc nhỏ hơn $n$, nên vế phải bằng 0. Vậy $Dy$ trực giao với mọi đa thức bậc nhỏ hơn $n$, và có bậc không vượt quá $n$. Do đó $Dy = \nu \, y$ với một số $\nu$. Các hệ số của $x^n$ cho $\nu = -n(n - 1) - n(\alpha + \beta + 2)$, $-n$ và $-2n$.

*Phần 2.* Đặt $x = 1 - 2t$ và $u(t) = y(x)$ với $y = P_n^{(\alpha,\beta)}$. Khi đó $u' = -2y'$, $u'' = 4y''$ và $1 - x^2 = 4t(1 - t)$. Phương trình @eq:opol-ode-jacobi trở thành
$$ t (1 - t) \, u'' + \big( \alpha + 1 - (\alpha + \beta + 2) t \big) \, u' + n (n + \alpha + \beta + 1) \, u = 0 . $$
Đây là phương trình siêu bội với $a = -n$, $b = n + \alpha + \beta + 1$ và $c = \alpha + 1 > 0$. Theo @prop:hygf-ode, một nghiệm chỉnh hình ở gần 0 là một bội của $F(a, b; c; t)$. Giá trị tại $t = 0$ là $y(1) = \frac{(\alpha + 1)_n}{n!}$.
:::

Hai công thức cho giá trị tại $-1$ kiểm tra lẫn nhau. Trong @eq:opol-hypergeometric, tổng Vandermonde (@cor:hygf-vandermonde) cho $F(-n, n + \alpha + \beta + 1; \alpha + 1; 1) = \frac{(-n - \beta)_n}{(\alpha + 1)_n} = (-1)^n \frac{(\beta + 1)_n}{(\alpha + 1)_n}$, và kết quả này phù hợp với @eq:opol-jacobi-symmetry.

## Chuẩn và hệ thức truy hồi

::: proposition prop:opol-norms (Chuẩn) {lean="none: Mathlib có trường hợp Chebyshev; mối liên kết sẽ có cùng với tệp Lean của tập này"}
Với $n \ge 1$
$$ \int_{-1}^1 P_n^{(\alpha,\beta)}(x)^2 \, (1 - x)^\alpha (1 + x)^\beta \, dx = \frac{2^{\alpha+\beta+1}}{2n + \alpha + \beta + 1} \cdot \frac{\Gamma(n + \alpha + 1) \, \Gamma(n + \beta + 1)}{n! \; \Gamma(n + \alpha + \beta + 1)} . $$ {#eq:opol-norm-jacobi}
Với $n = 0$, tích phân là $2^{\alpha+\beta+1} \frac{\Gamma(\alpha + 1) \, \Gamma(\beta + 1)}{\Gamma(\alpha + \beta + 2)}$. Với $n \ge 0$
$$ \int_0^\infty L_n^{(\alpha)}(x)^2 \, x^\alpha e^{-x} \, dx = \frac{\Gamma(n + \alpha + 1)}{n!} , \qquad \int_{-\infty}^\infty H_n(x)^2 \, e^{-x^2} \, dx = 2^n \, n! \, \sqrt\pi . $$ {#eq:opol-norm}
:::

::: proof
Gọi $y = \frac{c}{w} (w \varphi^n)^{(n)}$ là công thức Rodrigues, và gọi $k_n$ là hệ số của $x^n$ trong $y$. Ta lấy tích phân từng phần $n$ lần như trong chứng minh của @thm:opol-rodrigues:
$$ \int y^2 \, w \, dx = c \int y \, (w \varphi^n)^{(n)} \, dx = (-1)^n \, c \; n! \, k_n \int w \, \varphi^n \, dx . $$ {#eq:opol-norm-general}

*Jacobi.* Ở đây $c = \frac{(-1)^n}{2^n n!}$. Từ @eq:opol-hypergeometric, với $(-n)_n = (-1)^n n!$, ta được
$$ k_n = \frac{(\alpha + 1)_n}{n!} \cdot \frac{(-n)_n \, (n + \alpha + \beta + 1)_n}{(\alpha + 1)_n \, n!} \Big( -\frac12 \Big)^n = \frac{(n + \alpha + \beta + 1)_n}{2^n \, n!} . $$ {#eq:opol-jacobi-leading}
Với $x = 1 - 2t$, tích phân cuối là một tích phân Beta (@prop:gz-beta-gamma):
$$ \int_{-1}^1 (1 - x)^{\alpha+n} (1 + x)^{\beta+n} \, dx = 2^{2n+\alpha+\beta+1} \, \frac{\Gamma(n + \alpha + 1) \, \Gamma(n + \beta + 1)}{\Gamma(2n + \alpha + \beta + 2)} . $$
Với $n = 0$, đây là khẳng định cần chứng minh. Với $n \ge 1$, số $n + \alpha + \beta + 1$ dương, nên $(n + \alpha + \beta + 1)_n = \frac{\Gamma(2n + \alpha + \beta + 1)}{\Gamma(n + \alpha + \beta + 1)}$. Vì $\Gamma(2n + \alpha + \beta + 2) = (2n + \alpha + \beta + 1) \, \Gamma(2n + \alpha + \beta + 1)$ nên tích là @eq:opol-norm-jacobi.

*Laguerre.* Ở đây $c = \frac{1}{n!}$, $k_n = \frac{(-1)^n}{n!}$ theo @eq:opol-laguerre-sum, và $\int_0^\infty x^{n+\alpha} e^{-x} \, dx = \Gamma(n + \alpha + 1)$.

*Hermite.* Ở đây $c = (-1)^n$, $k_n = 2^n$, và $\int e^{-x^2} \, dx = \sqrt\pi$.
:::

Các chuẩn và các hệ số đầu cho các số của hệ thức truy hồi.

| Hàm trọng | $a_n$ với $n \ge 1$ | $b_n$ với $n \ge 0$ |
|---|---|---|
| $1$ trên $(-1, 1)$ | $\frac{n}{\sqrt{4n^2 - 1}}$ | $0$ |
| $(1 - x^2)^{\lambda - 1/2}$ | $\frac12 \sqrt{\frac{n (n + 2\lambda - 1)}{(n + \lambda)(n + \lambda - 1)}}$ | $0$ |
| $x^\alpha e^{-x}$ trên $(0, \infty)$ | $\sqrt{n (n + \alpha)}$ | $2n + \alpha + 1$ |
| $e^{-x^2}$ trên $\mathbb{R}$ | $\sqrt{n/2}$ | $0$ |

Đối với hàm trọng Jacobi tổng quát, với $s = \alpha + \beta$, ta có
$$ a_n^2 = \frac{4n (n + \alpha)(n + \beta)(n + s)}{(2n + s)^2 (2n + s + 1)(2n + s - 1)} , \qquad b_n = \frac{\beta^2 - \alpha^2}{(2n + s)(2n + s + 2)} . $$ {#eq:opol-jacobi-ab}
Nếu một thừa số xuất hiện cả ở tử và ở mẫu thì ta giản ước thừa số đó trước khi thay số. Điều này cần thiết đối với $a_1$ khi $s = -1$ và đối với $b_0$ khi $s = 0$. Trong bảng, điều này cần thiết đối với $a_1$ khi $\lambda = 0$.

Để thấy các công thức này, đặt $h_n = \int y^2 \, w \, dx$. Khi đó $\kappa_n = |k_n| / \sqrt{h_n}$, và $a_n = \kappa_{n-1}/\kappa_n$. Đối với hàm trọng Laguerre, $\kappa_n^2 = \frac{1}{n! \, \Gamma(n + \alpha + 1)}$, nên $a_n^2 = n(n + \alpha)$. Các thương còn lại được tính theo cùng một cách, và dòng của $(1 - x^2)^{\lambda - 1/2}$ là trường hợp $\alpha = \beta = \lambda - \frac12$. Để tìm $b_n$, gọi $x^n + d_n x^{n-1} + \cdots$ là đa thức $\pi_n = p_n/\kappa_n$. Các hệ số của $x^n$ trong @eq:opol-monic cho $b_n = d_n - d_{n+1}$. Theo @eq:opol-laguerre-sum, $d_n = -n(n + \alpha)$ đối với hàm trọng Laguerre. Theo @eq:opol-hypergeometric, ta có
$$ d_n = \frac{n (\alpha - \beta)}{2n + \alpha + \beta} $$ {#eq:opol-jacobi-second}
đối với hàm trọng Jacobi, và $b_n = d_n - d_{n+1}$ là công thức ở trên.

::: check chk:opol-classical
1. Độ đo nào và các số $a_n$ nào ứng với $U_n = C_n^{(1)}$?
2. Tính $P_1^{(\alpha,\beta)}$ từ @eq:opol-hypergeometric, và tìm không điểm của đa thức này. So sánh không điểm đó với $b_0$.
3. Vì sao chứng minh của @thm:opol-rodrigues không còn đúng khi $\alpha = -1$?
:::
