---
title: "Một độ đo và hệ thức truy hồi của độ đo"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/02-opol-recurrence.md
source_hash: "c52333a4"
translator: agent
reviewed_by: ""
---

## Các đa thức trực chuẩn

Trong chương này, $\mu$ là một độ đo Borel dương trên $\mathbb{R}$ có hai tính chất.

1. Mọi mômen $s_n = \int x^n \, d\mu(x)$, $n \ge 0$, đều hữu hạn. Điều này có nghĩa là $\int |x|^n \, d\mu < \infty$ với mọi $n$.
2. Giá của $\mu$ là một tập vô hạn.

*Giá* là tập các điểm $x$ sao cho $\mu((x - \delta, x + \delta)) > 0$ với mỗi $\delta > 0$. Đây là một tập đóng, và phần bù của giá có độ đo bằng 0, vì phần bù là hợp của đếm được khoảng có đầu mút hữu tỉ và có độ đo bằng 0. Ví dụ chính là một độ đo $w(x) \, dx$ với hàm trọng $w \ge 0$. Một tổng các khối lượng điểm tại vô hạn điểm cũng được phép.

Ta dùng tích trong $\langle f, g \rangle = \int \overline{f} \, g \, d\mu$ của $L^2(\mu)$. Mọi đa thức đều thuộc không gian này. Không đa thức nào khác 0 có chuẩn bằng 0. Thật vậy, giả sử $\int |p|^2 \, d\mu = 0$. Khi đó $p = 0$ hầu khắp nơi (@prop:lint-zero-ae). Nếu $p(x) \ne 0$ tại một điểm $x$ của giá thì $p \ne 0$ trên một khoảng nhỏ quanh $x$. Khoảng này có độ đo dương, và đó là một mâu thuẫn. Vậy $p$ triệt tiêu trên giá, và một đa thức có vô hạn không điểm thì bằng 0.

::: definition def:opol-orthonormal (Đa thức trực chuẩn) {lean="none: Mathlib không có đa thức trực giao của một độ đo"}
Các **đa thức trực chuẩn của một độ đo** $\mu$ là các đa thức $p_0, p_1, p_2, \dots$ sao cho $p_n$ có bậc $n$ với hệ số đầu $\kappa_n > 0$, và
$$ \int p_m \, p_n \, d\mu = \begin{cases} 1 & \text{nếu } m = n , \\ 0 & \text{nếu } m \ne n . \end{cases} $$ {#eq:opol-orthonormal}
Hệ số đầu là hệ số của $x^n$. Ta đặt $p_{-1} = 0$.
:::

Định lý tiếp theo nói rằng các đa thức này tồn tại và duy nhất. Nếu ta biết $p_0, \dots, p_{n}$ thì các đa thức này tạo thành một cơ sở của không gian các đa thức bậc không vượt quá $n$. Vậy @eq:opol-orthonormal nói rằng $p_n$ trực giao với mọi đa thức bậc nhỏ hơn $n$. Ta luôn dùng tính chất này.

::: theorem thm:opol-recurrence (Hệ thức truy hồi) {lean="none: Mathlib không có đa thức trực giao của một độ đo"}
Độ đo $\mu$ có đúng một dãy đa thức trực chuẩn, và các hệ số của các đa thức này là số thực. Với
$$ a_n = \frac{\kappa_{n-1}}{\kappa_n} > 0 \quad (n \ge 1) , \qquad b_n = \int x \, p_n(x)^2 \, d\mu(x) \in \mathbb{R} \quad (n \ge 0) $$ {#eq:opol-ab}
các đa thức này thỏa mãn, với mọi $n \ge 0$,
$$ x \, p_n(x) = a_{n+1} \, p_{n+1}(x) + b_n \, p_n(x) + a_n \, p_{n-1}(x) . $$ {#eq:opol-recurrence}
Với $n = 0$, số hạng cuối bằng 0, vì $p_{-1} = 0$. Số $a_0$ không được định nghĩa.
:::

::: proof
*Sự tồn tại.* Ta lấy $p_0 = \mu(\mathbb{R})^{-1/2}$. Giả sử đã tìm được $p_0, \dots, p_{n-1}$ với các hệ số thực. Ta lấy $x^n$ trừ đi hình chiếu của $x^n$:
$$ \pi_n = x^n - \sum_{j=0}^{n-1} \langle p_j, x^n \rangle \, p_j . $$
Các số $\langle p_j, x^n \rangle$ là số thực. Đa thức $\pi_n$ có hệ số đầu bằng 1, nên có chuẩn khác 0, và $\pi_n$ trực giao với $p_0, \dots, p_{n-1}$. Ta đặt $p_n = \pi_n / \|\pi_n\|$. Đây là quá trình của @thm:gram-schmidt.

*Tính duy nhất.* Gọi $r_n$ là một cách chọn thứ hai cho bậc $n$. Cả $p_n$ và $r_n$ đều trực giao với mọi đa thức bậc thấp hơn. Với một hằng số $c > 0$ thích hợp, hiệu $r_n - c \, p_n$ có bậc nhỏ hơn $n$. Hiệu này trực giao với chính nó, nên bằng 0. Cả hai chuẩn đều bằng 1, nên $c = 1$.

*Hệ thức truy hồi.* Đa thức $x p_n$ có bậc $n + 1$. Vậy $x p_n = \sum_{j=0}^{n+1} c_j p_j$ với
$$ c_j = \int x \, p_n \, p_j \, d\mu . $$
Với $j < n - 1$, đa thức $x p_j$ có bậc nhỏ hơn $n$, nên $c_j = 0$. Tiếp theo, $c_n = b_n$ theo định nghĩa. So sánh các hệ số đầu, ta được $\kappa_n = c_{n+1} \kappa_{n+1}$, nên $c_{n+1} = a_{n+1}$. Đẳng thức này nói rằng $\int x \, p_n \, p_{n+1} \, d\mu = a_{n+1}$ với mọi $n \ge 0$. Lấy $n - 1$ thay cho $n$, ta được $c_{n-1} = a_n$ với $n \ge 1$.
:::

Các đa thức $\pi_n = p_n/\kappa_n$ có hệ số đầu bằng 1. Đối với các đa thức này, hệ thức truy hồi có dạng
$$ \pi_{n+1}(x) = (x - b_n) \, \pi_n(x) - a_n^2 \, \pi_{n-1}(x) . $$ {#eq:opol-monic}
Ở đây $n \ge 0$, và với $n = 0$, số hạng cuối bằng 0. Từ @eq:opol-ab ta tìm lại được $\kappa_n$: $\kappa_n = \kappa_0/(a_1 a_2 \cdots a_n)$ với $\kappa_0 = \mu(\mathbb{R})^{-1/2}$.

::: example ex:opol-legendre-recurrence (Hàm trọng Legendre)
Cho $\mu$ là $dx$ trên $[-1, 1]$. Các đa thức Legendre $P_n$ trực giao, và $\int P_n^2 \, dx = \frac{2}{2n+1}$ (@eq:frob-legendre-norm). Vậy $p_n = \sqrt{n + \frac12} \; P_n$. Theo công thức Rodrigues (@prop:frob-rodrigues), hệ số đầu của $P_n$ là $\frac{(2n)!}{2^n n!^2}$. Tỉ số $\kappa_{n-1}/\kappa_n$ là
$$ a_n = \sqrt{\frac{2n-1}{2n+1}} \cdot \frac{n}{2n - 1} = \frac{n}{\sqrt{4n^2 - 1}} , \qquad b_n = 0 . $$ {#eq:opol-legendre-ab}
Ở đây $b_n = 0$ vì $x \, p_n(x)^2$ là hàm lẻ. Các số đầu tiên là $a_1 = \frac{1}{\sqrt3} = 0.5773502692$ và $a_2 = \frac{2}{\sqrt{15}} = 0.5163977795$, và $a_n \to \frac12$.
:::

::: example ex:opol-chebyshev (Hàm trọng Chebyshev)
Cho $d\mu = \frac{dx}{\pi \sqrt{1 - x^2}}$ trên $(-1, 1)$, do đó $\mu(\mathbb{R}) = 1$. Ta thay $x = \cos\theta$ và được $\int f \, d\mu = \frac1\pi \int_0^\pi f(\cos\theta) \, d\theta$. Đối với [[chebyshev-polynomial|các đa thức Chebyshev]], ta có $T_n(\cos\theta) = \cos n\theta$. Vậy $p_0 = 1$ và $p_n = \sqrt2 \, T_n$ với $n \ge 1$. Từ
$$ \cos\theta \cos n\theta = \tfrac12 \cos((n+1)\theta) + \tfrac12 \cos((n-1)\theta) $$
ta đọc ra hệ thức truy hồi: $x p_1 = \frac12 p_2 + \frac{1}{\sqrt2} p_0$, và $x p_n = \frac12 p_{n+1} + \frac12 p_{n-1}$ với $n \ge 2$. Vậy $a_1 = \frac{1}{\sqrt2}$, còn $a_n = \frac12$ với $n \ge 2$, và mọi $b_n$ đều bằng 0.
:::

## Công thức Christoffel-Darboux

Hệ thức truy hồi là một phương trình sai phân cấp hai theo $n$, với tham số $x$. Hai nghiệm ứng với hai tham số khác nhau cho một tổng rút gọn liên tiếp được.

::: theorem thm:opol-christoffel-darboux (Công thức Christoffel-Darboux) {lean="none: Mathlib không có đa thức trực giao của một độ đo"}
Cho $n \ge 0$. Với mọi số phức $x \ne y$,
$$ \sum_{j=0}^n p_j(x) \, p_j(y) = a_{n+1} \, \frac{p_{n+1}(x) \, p_n(y) - p_n(x) \, p_{n+1}(y)}{x - y} , $$ {#eq:opol-cd}
và với mọi số phức $x$,
$$ \sum_{j=0}^n p_j(x)^2 = a_{n+1} \, \big( p_{n+1}'(x) \, p_n(x) - p_n'(x) \, p_{n+1}(x) \big) . $$ {#eq:opol-cd-diagonal}
:::

::: proof
Đặt $W_0 = 0$ và $W_j = a_j \big( p_j(x) \, p_{j-1}(y) - p_{j-1}(x) \, p_j(y) \big)$ với $j \ge 1$. Ta nhân @eq:opol-recurrence của $p_j(x)$ với $p_j(y)$. Ta nhân cùng hệ thức đó của $p_j(y)$ với $p_j(x)$, rồi trừ. Các số hạng chứa $b_j$ triệt tiêu, và
$$ (x - y) \, p_j(x) \, p_j(y) = W_{j+1} - W_j \qquad (j \ge 0) . $$
Tổng theo $j = 0, \dots, n$ là $W_{n+1}$. Đây là @eq:opol-cd. Đối với công thức thứ hai, ta viết
$$ p_{n+1}(x) p_n(y) - p_n(x) p_{n+1}(y) = \big( p_{n+1}(x) - p_{n+1}(y) \big) p_n(y) - \big( p_n(x) - p_n(y) \big) p_{n+1}(y) , $$
chia cho $x - y$ rồi cho $y \to x$.
:::

Đây là **công thức Christoffel-Darboux**. Tổng này có một tên gọi và một ý nghĩa. Với $n \ge 1$, đặt
$$ K_n(x, y) = \sum_{j=0}^{n-1} p_j(x) \, p_j(y) . $$ {#eq:opol-kernel}
Nếu $p$ là một đa thức bậc nhỏ hơn $n$ thì $p = \sum_{j<n} \langle p_j, p \rangle \, p_j$. Vậy
$$ \int K_n(x, y) \, p(y) \, d\mu(y) = p(x) . $$ {#eq:opol-reproducing}
Hàm $K_n$ là nhân của phép chiếu trực giao từ $L^2(\mu)$ lên không gian các đa thức bậc nhỏ hơn $n$. Công thức nói rằng $p_{n-1}$, $p_n$ và $a_n$ xác định toàn bộ nhân này.

## Hàm Christoffel

Một đa thức có thể nhỏ đến mức nào trong $L^2(\mu)$ nếu đa thức đó có giá trị 1 tại một điểm $x$? Câu trả lời đo xem có bao nhiêu khối lượng của $\mu$ ở gần $x$, khi nhìn với độ phân giải của bậc $n$.

::: proposition prop:opol-christoffel-function (Hàm Christoffel) {lean="none: Mathlib không có đa thức trực giao của một độ đo"}
Cho $x \in \mathbb{R}$ và $n \ge 1$. Trong các đa thức $p$ có hệ số phức, có bậc nhỏ hơn $n$ và có $p(x) = 1$, giá trị nhỏ nhất của $\int |p|^2 \, d\mu$ là
$$ \lambda_n(x) = \frac{1}{\sum_{j=0}^{n-1} p_j(x)^2} = \frac{1}{K_n(x, x)} . $$ {#eq:opol-lambda}
Chỉ đa thức $p(t) = \lambda_n(x) \, K_n(x, t)$ đạt giá trị này.
:::

::: proof
Ta có $K_n(x, x) \ge p_0^2 > 0$. Đặt $\lambda = 1/K_n(x, x)$, và cho $p = \sum_{j<n} c_j \, p_j$ với $p(x) = \sum c_j \, p_j(x) = 1$. Khi đó $\int |p|^2 \, d\mu = \sum |c_j|^2$, và
$$ 0 \le \sum_{j=0}^{n-1} |c_j - \lambda \, p_j(x)|^2 = \sum_{j=0}^{n-1} |c_j|^2 - 2\lambda \operatorname{Re} \sum_{j=0}^{n-1} c_j \, p_j(x) + \lambda^2 K_n(x, x) = \sum_{j=0}^{n-1} |c_j|^2 - \lambda . $$
Vậy $\int |p|^2 \, d\mu \ge \lambda$, và đẳng thức xảy ra khi và chỉ khi $c_j = \lambda \, p_j(x)$ với mọi $j$. Các hệ số này cho $p(t) = \lambda \, K_n(x, t)$, và đa thức này có $p(x) = 1$.
:::

Hàm $\lambda_n$ là **hàm Christoffel** của $\mu$. Hàm này có hai tính chất đơn giản. Nếu $n$ tăng thì có thêm đa thức được phép dùng, nên $\lambda_{n+1}(x) \le \lambda_n(x)$. Ngoài ra $\int |p|^2 \, d\mu \ge \mu(\{x\}) \, |p(x)|^2$, nên $\lambda_n(x) \ge \mu(\{x\})$ với mọi $n$.

Đối với hàm trọng Legendre, @fig:opol-christoffel cho thấy $n \, \lambda_n(x)$. Tại $x = 0$, các giá trị ứng với $n = 5$, $10$ và $20$ là $2.844$, $3.302$ và $3.221$. Các giá trị này tiến dần tới $\pi$. Với $x$ thuộc $(-1, 1)$, giới hạn là $\pi \sqrt{1 - x^2}$, và ta tìm được giới hạn này trong @sec:opol-asymptotics. Tại đầu $x = 1$, hàm nhỏ hơn nhiều: $\lambda_n(1) = \frac{2}{n^2}$ (@exr:opol-lambda-end). Vậy một đa thức bậc $n$ có thể có ở đầu khoảng một đỉnh với bề rộng cỡ $\frac{1}{n^2}$, còn ở giữa khoảng chỉ có thể có một đỉnh với bề rộng cỡ $\frac1n$.

::: figure fig:opol-christoffel {fig=n23-opol-christoffel width=0.8}
Các hàm $n \, \lambda_n(x)$ đối với hàm trọng Legendre và $n = 5$, $10$ và $20$, cùng với nửa elip $\pi \sqrt{1 - x^2}$ (nét đứt).
:::

::: check chk:opol-recurrence
1. Viết $p_0$ và $b_0$ theo các mômen $s_0$ và $s_1$.
2. Cho $s > 0$ và $t \in \mathbb{R}$. Ta chuyển khối lượng của $\mu$ bằng ánh xạ $x \mapsto sx + t$. Các đại lượng $p_n$, $a_n$ và $b_n$ thay đổi như thế nào?
3. Điều gì không còn đúng trong định nghĩa của $p_n$ nếu giá của $\mu$ có đúng $N$ điểm?
:::
