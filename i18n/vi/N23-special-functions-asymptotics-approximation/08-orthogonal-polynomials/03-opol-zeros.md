---
title: "Các không điểm"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/03-opol-zeros.md
source_hash: "047fd3ff"
translator: agent
reviewed_by: ""
---

## Thực, đơn và xen kẽ

@fig:opol-interlacing cho thấy các không điểm của tám đa thức Legendre đầu tiên. Tất cả đều là số thực, phân biệt và nằm bên trong $(-1, 1)$. Các không điểm trong một hàng tách các không điểm trong hàng tiếp theo. Điều này đúng với mọi độ đo.

::: figure fig:opol-interlacing {fig=n23-opol-interlacing width=0.9}
Các không điểm của $p_1, \dots, p_8$ đối với hàm trọng Legendre, mỗi bậc một hàng. Giữa hai dấu chấm liền nhau của một hàng có đúng một dấu chấm của hàng trước.
:::

Gọi $I$ là khoảng đóng nhỏ nhất chứa giá của $\mu$. Khoảng này có thể bị chặn, là một nửa đường thẳng hoặc là $\mathbb{R}$. Giá là tập vô hạn, nên $I$ có điểm trong.

::: theorem thm:opol-zeros (Các không điểm của đa thức trực chuẩn) {lean="none: Mathlib không có đa thức trực giao của một độ đo"}
Cho $n \ge 1$.

1. Đa thức $p_n$ có $n$ không điểm thực phân biệt. Tất cả đều đơn và nằm ở phần trong của $I$.
2. Giữa hai không điểm liền nhau của $p_{n+1}$ có đúng một không điểm của $p_n$.
:::

::: proof
*Phần 1.* Gọi $y_1 < \dots < y_m$ là các điểm ở phần trong của $I$ mà tại đó $p_n$ đổi dấu. Giả sử $m < n$. Đặt $q(x) = (x - y_1) \cdots (x - y_m)$, với $q = 1$ khi $m = 0$. Khi đó $p_n q$ không đổi dấu ở phần trong của $I$, và theo tính liên tục cũng không đổi dấu trên $I$. Vì $q$ có bậc nhỏ hơn $n$ nên $\int p_n q \, d\mu = 0$. Vậy $p_n q = 0$ hầu khắp nơi đối với $\mu$ (@prop:lint-zero-ae), và như trong @sec:opol-recurrence, $p_n q$ triệt tiêu trên giá. Đây là một tập vô hạn, nên $p_n q = 0$, và điều này sai. Vậy $m \ge n$. Một đa thức bậc $n$ có không quá $n$ không điểm, nên $m = n$ và mọi không điểm đều đơn.

*Phần 2.* Theo @eq:opol-cd-diagonal và $p_0^2 > 0$, với mọi $x$ thực
$$ p_{n+1}'(x) \, p_n(x) - p_n'(x) \, p_{n+1}(x) > 0 . $$ {#eq:opol-wronskian}
Tại một không điểm của $p_{n+1}$, bất đẳng thức này cho $p_{n+1}' \, p_n > 0$. Gọi $x < x'$ là hai không điểm liền nhau của $p_{n+1}$. Các không điểm đều đơn, nên $p_{n+1}'(x)$ và $p_{n+1}'(x')$ trái dấu. Vậy $p_n(x)$ và $p_n(x')$ cũng trái dấu, và $p_n$ có một không điểm trong $(x, x')$. Có $n$ khoảng như vậy, và $p_n$ có $n$ không điểm. Vậy mỗi khoảng chứa đúng một không điểm.
:::

Nếu giá có một khe hở thì các không điểm gần như tránh khe hở đó.

::: example ex:opol-gap (Một độ đo có khe hở)
Giả sử $\mu((c, d)) = 0$. Khi đó $p_n$ có không quá một không điểm trong $(c, d)$. Thật vậy, giả sử $x_1 < x_2$ là hai không điểm trong $(c, d)$, và đặt $q = p_n/((x - x_1)(x - x_2))$. Đây là một đa thức bậc $n - 2$, nên
$$ 0 = \int p_n \, q \, d\mu = \int (x - x_1)(x - x_2) \, q(x)^2 \, d\mu(x) . $$
Nhưng $(x - x_1)(x - x_2) > 0$ với mọi $x$ ở ngoài $(c, d)$, nên tích phân dương. Đây là một mâu thuẫn.

Bây giờ cho $\mu$ là $dx$ trên $[-2, -1] \cup [1, 2]$. Độ đo này đối xứng. Vậy các không điểm của $p_n$ đối xứng (@exr:opol-symmetric), và $p_n$ có không điểm 0 khi $n$ lẻ và không có không điểm nào trong khe hở khi $n$ chẵn. Các không điểm của $p_4$ là $\pm 1.24815$ và $\pm 1.81870$, và các không điểm của $p_5$ là $0$, $\pm 1.31058$ và $\pm 1.84886$. Các số của hệ thức truy hồi là $b_n = 0$ và
$$ a_1, \dots, a_6 = 1.52753, \; 0.56904, \; 1.48607, \; 0.51995, \; 1.49503, \; 0.50846 . $$
Khác với trường hợp hàm trọng Legendre, các số này không tiến tới một giới hạn chung. Các số có $n$ lẻ tiến gần đến $\frac32$ và các số còn lại tiến gần đến $\frac12$. Chu kỳ 2 là dấu vết của khe hở.
:::

## Ma trận Jacobi

Hệ thức truy hồi với $n = 0, 1, 2, \dots$ là một hệ phương trình tuyến tính. Ma trận của hệ này đối xứng và có ba đường chéo. Với $n \ge 1$, **ma trận Jacobi ba đường chéo** cỡ $n \times n$ của $\mu$ là
$$ J_n = \begin{pmatrix} b_0 & a_1 & & & \\ a_1 & b_1 & a_2 & & \\ & a_2 & b_2 & \ddots & \\ & & \ddots & \ddots & a_{n-1} \\ & & & a_{n-1} & b_{n-1} \end{pmatrix} . $$ {#eq:opol-jacobi-matrix}
Đây không phải là ma trận các đạo hàm riêng, vốn cũng mang tên ma trận Jacobi. Mọi vị trí không ghi số đều bằng 0. @fig:opol-matrix cho thấy các ma trận nằm trong nhau như thế nào: $n$ hàng đầu và $n$ cột đầu của $J_{n+1}$ tạo thành $J_n$.

::: figure fig:opol-matrix {fig=n23-opol-matrix width=0.55}
Ma trận Jacobi $J_5$. Các khối $J_2$, $J_3$ và $J_4$ nằm ở góc trên bên trái của ma trận. Mọi vị trí ngoài ba đường chéo đều bằng 0.
:::

::: proposition prop:opol-jacobi-matrix (Không điểm là trị riêng) {lean="none: Mathlib không có đa thức trực giao của một độ đo"}
Cho $n \ge 1$ và $v(x) = (p_0(x), p_1(x), \dots, p_{n-1}(x))^T$. Gọi $e_n$ là vectơ cuối cùng của cơ sở chính tắc.

1. Với mọi $x$ phức, $J_n v(x) = x \, v(x) - a_n \, p_n(x) \, e_n$.
2. Các trị riêng của $J_n$ là $n$ không điểm của $p_n$. Không gian riêng ứng với không điểm $x_k$ có số chiều 1, và $v(x_k)$ sinh ra không gian này. Độ dài của vectơ đó thỏa mãn $|v(x_k)|^2 = K_n(x_k, x_k) = 1/\lambda_n(x_k)$.
3. Ta có $p_n(x) = \kappa_n \det(x I - J_n)$.
:::

::: proof
Hàng thứ $j + 1$ của vectơ $J_n v(x)$ là $a_j \, p_{j-1} + b_j \, p_j + a_{j+1} \, p_{j+1}$ với $j < n - 1$, và biểu thức này bằng $x \, p_j$. Trong hàng cuối thiếu số hạng $a_n \, p_n$. Đây là phần 1. Nếu $p_n(x_k) = 0$ thì $J_n v(x_k) = x_k \, v(x_k)$, và $v(x_k) \ne 0$ vì phần tử đầu tiên của vectơ này là $p_0 > 0$. Vậy $n$ không điểm phân biệt là các trị riêng. Một ma trận $n \times n$ có không quá $n$ trị riêng, nên đó là tất cả các trị riêng, và mỗi không gian riêng có số chiều 1 (@cor:distinct-eigenvalues). Công thức cho độ dài là định nghĩa của $K_n$. Trong phần 3, cả $p_n/\kappa_n$ và $\det(x I - J_n)$ đều là đa thức bậc $n$ có hệ số đầu bằng 1 và có cùng $n$ không điểm (@thm:eigenvalue-root).
:::

::: example ex:opol-three-nodes (Ba nút)
Với hàm trọng Legendre và $n = 3$, @eq:opol-legendre-ab cho
$$ J_3 = \begin{pmatrix} 0 & 0.5773502692 & 0 \\ 0.5773502692 & 0 & 0.5163977795 \\ 0 & 0.5163977795 & 0 \end{pmatrix} . $$
Đa thức đặc trưng của ma trận này là $x^3 - (a_1^2 + a_2^2) \, x = x^3 - \big( \frac13 + \frac{4}{15} \big) x = x^3 - \frac35 x$. Đây là đa thức $q$ của @sec:opol-opening, và các trị riêng là $0$ và $\pm 0.7745966692$. Một vectơ riêng ứng với trị riêng 0 là $(1, 0, -\frac{a_1}{a_2})^T$, có bình phương độ dài $1 + \frac{5}{4} = \frac94$. Ứng với $\pm 0.7745966692$, ta tìm được $(1, \pm\frac{3}{\sqrt5}, \frac{2}{\sqrt5})^T$, có bình phương độ dài $1 + \frac95 + \frac45 = \frac{18}{5}$. Ta sẽ gặp lại các bình phương độ dài này: hai lần nghịch đảo của chúng là các trọng số $\frac89$ và $\frac59$.
:::

Các số $a_n$ và $b_n$ nói nhiều hơn những gì các đa thức dường như cho biết. Các vectơ $p_0, p_1, p_2, \dots$ là một hệ trực chuẩn trong $L^2(\mu)$, và ma trận vô hạn có các khối $J_n$ là ma trận của ánh xạ $f \mapsto x f$. Trong @sec:opol-favard ta đi từ ma trận trở về độ đo.

## Các không điểm dày đến mức nào

Trong @fig:opol-interlacing, các không điểm dồn lại ở gần hai đầu. Theo góc $\theta$ với $x = \cos\theta$, chúng gần như cách đều nhau. Định lý so sánh Sturm chứng minh một nửa của nhận xét này.

::: proposition prop:opol-legendre-spacing (Khoảng cách giữa các không điểm của $P_n$) {lean="none: Mathlib không có định lý so sánh Sturm"}
Cho $n \ge 2$, và gọi $0 < \theta_1 < \dots < \theta_n < \pi$ là các góc có $P_n(\cos\theta_k) = 0$. Khi đó
$$ \theta_{k+1} - \theta_k < \frac{\pi}{n + \frac12} \qquad (1 \le k \le n - 1) . $$ {#eq:opol-spacing}
:::

::: proof
Đặt $y(\theta) = P_n(\cos\theta)$. Phương trình $((1 - x^2) P_n')' + n(n+1) P_n = 0$ của @eq:frob-legendre-selfadjoint trở thành $y'' + \cot\theta \; y' + n(n+1) \, y = 0$. Để khử đạo hàm cấp một, ta đặt $u(\theta) = \sqrt{\sin\theta} \; y(\theta)$. Tính toán cho
$$ u'' + \Big( \big( n + \tfrac12 \big)^2 + \frac{1}{4 \sin^2\theta} \Big) u = 0 \qquad (0 < \theta < \pi) . $$ {#eq:opol-legendre-angle}
Các không điểm của $u$ trong $(0, \pi)$ là các góc $\theta_k$. Đặt $N = n + \frac12$. Hàm $\sin(N(\theta - \theta_k))$ là nghiệm của $v'' + N^2 v = 0$, và hai không điểm $\theta_k$ và $\theta_k + \frac\pi N$ của hàm này là liên tiếp.

Giả sử $\theta_{k+1} - \theta_k \ge \frac\pi N$. Khi đó cả hai không điểm này nằm trong $(0, \pi)$. Hệ số trong @eq:opol-legendre-angle lớn hơn $N^2$ ở mọi nơi. Theo @thm:strm-comparison, hàm $u$ có một không điểm trong khoảng mở $(\theta_k, \theta_k + \frac\pi N)$. Khoảng này chứa trong $(\theta_k, \theta_{k+1})$, nơi $u$ không có không điểm nào. Đây là một mâu thuẫn.
:::

Với $n = 8$, cận này là $\frac{\pi}{8.5} = 0.369599$. Khoảng cách giữa các góc nằm giữa $0.366280$ ở hai đầu và $0.368958$ ở giữa, nên gần như đạt đến cận. Theo $x$, các khoảng cách khi đó xấp xỉ $\frac{\pi}{n} \sqrt{1 - x^2}$. Hàm $\pi \sqrt{1 - x^2}$ cũng là giới hạn của $n \, \lambda_n(x)$ trong @fig:opol-christoffel, và @sec:opol-quadrature giải thích vì sao.

::: check chk:opol-zeros
1. Số nào là không điểm của $p_1$? Các số nào là không điểm của $p_2$ nếu $b_0 = b_1 = 0$?
2. Hai đa thức $p_n$ và $p_{n+1}$ có thể có một không điểm chung hay không?
3. Giả sử giá của $\mu$ là tập $\{1, \frac12, \frac13, \dots\} \cup \{0\}$. Các không điểm của $p_n$ nằm ở đâu? Hai không điểm có thể cùng nằm giữa $\frac13$ và $\frac12$ hay không?
:::
