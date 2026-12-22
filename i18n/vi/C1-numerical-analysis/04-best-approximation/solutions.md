---
title: "Lời giải"
source: content/C1-numerical-analysis/04-best-approximation/solutions.md
source_hash: "607fe600"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bap-normed
1. $\lVert x \rVert_1 = 1$, $\lVert x \rVert_2 = \sqrt{2/3} \approx 0.816$ và $\lVert x \rVert_\infty = 1$. Chuỗi bất đẳng thức trở thành $1 \le \sqrt{2} \cdot 0.816 \approx 1.155 \le 2$.
2. Chứng minh cần tập đóng và bị chặn $\{ w \in W : \lVert w \rVert \le 2 \lVert f \rVert \}$ là compact. Trong không gian vô hạn chiều, một tập đóng và bị chặn không nhất thiết compact, và một dãy cực tiểu hóa có thể không có dãy con hội tụ.
3. Hằng số tốt nhất theo chuẩn 2 là giá trị trung bình $\frac{1}{2} \int_{-1}^{1} x^2 \, dx = \frac{1}{3}$.
:::

::: answer chk:bap-least-squares
1. Các phương trình là $c_0 + \frac{1}{2} c_1 = \frac{1}{3}$ và $\frac{1}{2} c_0 + \frac{1}{3} c_1 = \frac{1}{4}$. Nghiệm của chúng là $c_1 = 1$, $c_0 = -\frac{1}{6}$, nên đường thẳng là $x - \frac{1}{6}$.
2. $p_0 = 1$, $p_1 = x - \frac{1}{2}$ và $p_2 = x^2 - x + \frac{1}{6}$.
3. $\int_{-1}^{1} \frac{1}{2}(3x^2 - 1) \, dx = \frac{1}{2}(2 - 2) = 0$.
:::

::: answer chk:bap-chebyshev
1. $T_5 = 16 x^5 - 20 x^3 + 5x$, và $T_5(\cos \frac{\pi}{5}) = \cos \pi = -1$.
2. Đặt $x = 1 + t$. Một đa thức bậc ba monic theo $x$ là một đa thức bậc ba monic theo $t \in [-1, 1]$, nên chuẩn nhỏ nhất là $2^{-2} \lVert T_3 \rVert_\infty = \frac{1}{4}$, đạt được bởi $\frac{1}{4} T_3(x - 1)$.
3. Với $n = 5$ và $\lVert \sin^{(6)} \rVert_\infty \le 1$, cận là $1/(2^5 \cdot 6!) = 1/23040 \approx 4.3 \cdot 10^{-5}$.
:::

::: answer chk:bap-minimax
1. Sai số $f - c$ nhận mọi giá trị giữa $\min f - c$ và $\max f - c$, nên chuẩn max của nó nhỏ nhất khi hai giá trị này có cùng độ lớn và trái dấu. Khi đó sai số đạt $\pm (\max f - \min f)/2$ với dấu ngược nhau tại hai điểm, tức là $n + 2$ điểm với $n = 0$.
2. Các dấu xen kẽ tại $n + 2 = 3$ điểm, nên @prop:bap-de-la-vallee-poussin cho $0.09 \le E_1(f)$, và chuẩn max của sai số này, ít nhất là $0.12$, là một cận trên.
3. Các ẩn là $n + 1$ hệ số của $p$ và mức $E$, nên hệ tuyến tính cần $n + 2$ phương trình. Ngoài ra, @thm:bap-equioscillation đòi hỏi sự xen kẽ tại $n + 2$ điểm.
:::

::: answer chk:bap-series
1. $x^3 = \frac{3}{4} T_1 + \frac{1}{4} T_3$, nên $a_1 = \frac{3}{4}$, $a_3 = \frac{1}{4}$ và các hệ số khác bằng $0$.
2. Cực nằm tại $2 = \frac{1}{2}(\rho + \rho^{-1})$, nên $\rho = 2 + \sqrt{3} \approx 3.73$. Mỗi bậc cho $\log_{10} \rho \approx 0.57$ chữ số.
3. $\operatorname{sign} x$ có một bước nhảy độ lớn $2$, nên $V = 2$ và $\lvert a_k \rvert \le 4/(\pi k)$. Các hệ số lẻ thật là $\frac{4}{\pi} (-1)^{(k - 1)/2}/k$, nên cận là chặt. Các hệ số của $\lvert x \rvert$, tích phân của nó, giảm nhanh hơn một lũy thừa của $k$.
:::

::: answer chk:bap-near-best
1. $b_3 = b_4 = 0$, $b_2 = 3$, $b_1 = 2 + 2 \cdot \frac{1}{2} \cdot 3 = 5$, nên $p(\frac{1}{2}) = 1 + \frac{1}{2} \cdot 5 - 3 = \frac{1}{2}$. Tính trực tiếp, $1 + 2 \cdot \frac{1}{2} + 3 (2 \cdot \frac{1}{4} - 1) = \frac{1}{2}$.
2. Theo @eq:bap-degree, $n \approx 12 \log 10/\log 2 \approx 40$.
3. Công thức cho $2/(1 - 4) = -\frac{2}{3}$, và $\int_{-1}^{1} (2x^2 - 1) \, dx = \frac{4}{3} - 2 = -\frac{2}{3}$.
:::

## Bài tập

::: hint exr:bap-t4-t5
Dùng $T_{n + 1} = 2x T_n - T_{n - 1}$ hai lần, bắt đầu từ $T_2 = 2x^2 - 1$ và $T_3 = 4x^3 - 3x$.
:::

::: solution exr:bap-t4-t5
1. $T_4 = 2x(4x^3 - 3x) - (2x^2 - 1) = 8x^4 - 8x^2 + 1$ và $T_5 = 2x T_4 - T_3 = 16 x^5 - 20 x^3 + 5x$.
2. $T_4(\frac{1}{2}) = \frac{1}{2} - 2 + 1 = -\frac{1}{2}$, và $\cos \frac{4\pi}{3} = -\frac{1}{2}$.
3. Từ $T_4 = 8x^4 - 8x^2 + 1$ và $x^2 = \frac{1}{2}(T_0 + T_2)$, ta được $x^4 = \frac{1}{8}(3 T_0 + 4 T_2 + T_4)$.
:::

::: hint exr:bap-zeros-t3
Các không điểm là $\cos \frac{(2j - 1)\pi}{6}$ và các điểm cực trị là $\cos \frac{j \pi}{3}$.
:::

::: solution exr:bap-zeros-t3
1. Các không điểm là $\frac{\sqrt{3}}{2}$, $0$ và $-\frac{\sqrt{3}}{2}$. Các điểm cực trị là $1, \frac{1}{2}, -\frac{1}{2}, -1$, tại đó $T_3 = 1, -1, 1, -1$.
2. $\frac{1}{4} T_3 = x^3 - \frac{3}{4} x$ là monic, và chuẩn max của nó là $\frac{1}{4} \lVert T_3 \rVert_\infty = \frac{1}{4}$.
3. $x(x^2 - 1)$ đạt các giá trị cực trị tại $\pm 1/\sqrt{3}$, có độ lớn $2/(3\sqrt{3}) \approx 0.385$. Giá trị đó lớn hơn khoảng $1.54$ lần.
:::

::: hint exr:bap-ls-line
Ma trận Gram là $H_2$, và vế phải là $(\int_0^1 e^{x} \, dx, \int_0^1 x e^{x} \, dx) = (e - 1, 1)$. Với phần 3, sai số của đường thẳng minimax có một điểm cực trị bên trong, nơi đạo hàm của nó triệt tiêu.
:::

::: solution exr:bap-ls-line
1. $c_1 = 12 \bigl( 1 - \frac{1}{2}(e - 1) \bigr) = 1.6903$ và $c_0 = e - 1 - \frac{1}{2} c_1 = 0.8731$.
2. Sai số lớn nhất tại $x = 1$, ở đó nó bằng $e - 0.8731 - 1.6903 = 0.1548$.
3. Sai số $e^{x} - c - (e - 1)x$ bằng $1 - c$ ở cả hai đầu, và nhỏ nhất tại $x^* = \log(e - 1) = 0.5413$. Độ lớn bằng nhau với dấu xen kẽ cho $c = 0.8941$ và $E_1 = 0.1059$. Đường bình phương tối thiểu có sai số lớn nhất lớn hơn $1.46$ lần.
:::

::: hint exr:bap-check-alternation
Tìm các giá trị cực trị của mỗi sai số và đếm số điểm tại đó chúng xen kẽ. Với một đường thẳng bạn cần 3 điểm, với bậc 2 bạn cần 4 điểm.
:::

::: solution exr:bap-check-alternation
1. Đúng. Sai số $x^2 - \frac{1}{2}$ bằng $\frac{1}{2}, -\frac{1}{2}, \frac{1}{2}$ tại $-1, 0, 1$, tức là ba điểm.
2. Đúng. Sai số $x^3 - \frac{3}{4} x = \frac{1}{4} T_3$ xen kẽ tại bốn điểm cực trị của $T_3$.
3. Sai. Sai số $x^2 - x$ đạt giá trị cực trị $-\frac{1}{4}$ chỉ tại $\frac{1}{2}$. Đường thẳng tốt nhất là $x - \frac{1}{8}$, như trong @sec:bap-minimax.
:::

::: hint exr:bap-strict-convex
Giả sử $p \ne q$ đều tốt nhất, ở khoảng cách $d > 0$, và áp dụng định nghĩa cho $(f - p)/d$ và $(f - q)/d$.
:::

::: solution exr:bap-strict-convex
1. Nếu $d = 0$ thì $f \in W$ và $f$ là xấp xỉ tốt nhất duy nhất của chính nó. Ngược lại, $u = (f - p)/d$ và $v = (f - q)/d$ có chuẩn $1$ và $u \ne v$. Khi đó $\lVert f - \frac{1}{2}(p + q) \rVert = d \lVert \frac{1}{2}(u + v) \rVert < d$, và $\frac{1}{2}(p + q) \in W$ gần hơn xấp xỉ tốt nhất, điều này không thể xảy ra.
2. Theo đẳng thức hình bình hành, $\lVert \frac{1}{2}(u + v) \rVert_2^2 = 1 - \lVert \frac{1}{2}(u - v) \rVert_2^2 < 1$ với $u \ne v$ có chuẩn $1$.
3. $\lVert 1 \rVert_\infty = \lVert x \rVert_\infty = 1$, và $\frac{1}{2}(1 + x)$ cũng đạt $1$ tại $x = 1$.
:::

::: hint exr:bap-nonhaar
Xét sai số tại $x = 0$ và tại $x = \pm 1$.
:::

::: solution exr:bap-nonhaar
1. Sai số $1 - \lvert x \rvert - cx$ bằng $1$ tại $x = 0$, bằng $-c$ tại $x = 1$ và bằng $c$ tại $x = -1$. Nó tuyến tính trên $[-1, 0]$ và trên $[0, 1]$, nên chuẩn max của nó là $\max(1, \lvert c \rvert)$.
2. Mọi $cx$ với $\lvert c \rvert \le 1$ có sai số $1$, và không phần tử nào của $W$ làm tốt hơn vì mọi phần tử đều bằng $0$ tại $0$.
3. Chứng minh tính duy nhất lấy hiệu $q$ của hai xấp xỉ tốt nhất và chỉ ra rằng nó có quá nhiều không điểm. Với $\mathcal{P}_n$, một $q$ khác không có nhiều nhất $n$ không điểm. Trong $W$, phần tử khác không $x$ triệt tiêu tại $0$, đó là điểm cực trị duy nhất của sai số, nên không có mâu thuẫn nào. Điều kiện Haar [@haar1918] loại trừ trường hợp này.
:::

::: hint exr:bap-legendre-rec
$\alpha_k = \langle x p_k, p_k \rangle / \langle p_k, p_k \rangle$ và $\beta_k = \langle p_k, p_k \rangle / \langle p_{k - 1}, p_{k - 1} \rangle$.
:::

::: solution exr:bap-legendre-rec
1. Bằng quy nạp, $p_k$ là hàm chẵn hoặc lẻ, giống như $x^{k}$, nên $x p_k^2$ là hàm lẻ và tích phân của nó trên $[-1, 1]$ bằng $0$.
2. $\langle 1, 1 \rangle = 2$ và $\langle x, x \rangle = \frac{2}{3}$, nên $\beta_1 = \frac{1}{3}$ và $p_2 = x^2 - \frac{1}{3}$. Khi đó $\langle p_2, p_2 \rangle = \frac{2}{5} - \frac{4}{9} + \frac{2}{9} = \frac{8}{45}$, nên $\beta_2 = \frac{4}{15}$ và $p_3 = x p_2 - \frac{4}{15} x = x^3 - \frac{3}{5} x$.
3. $P_2 = \frac{1}{2}(3x^2 - 1) = \frac{3}{2} p_2$ và $P_3 = \frac{1}{2}(5x^3 - 3x) = \frac{5}{2} p_3$.
:::

::: hint exr:bap-best-constant
Theo chuẩn 1, xét $\int \lvert f - c \rvert$ thay đổi thế nào khi $c$ dịch đi một lượng nhỏ.
:::

::: solution exr:bap-best-constant
1. Theo chuẩn max, hằng số tốt nhất là $\frac{1}{2}(e + e^{-1}) = \cosh 1 \approx 1.543$, như trong @sec:bap-minimax. Theo chuẩn 2, nó là giá trị trung bình $\frac{1}{2}(e - e^{-1}) = \sinh 1 \approx 1.175$. Theo chuẩn 1, nó là $1 = e^{0}$, theo phần 2.
2. Đạo hàm của $\int_{-1}^{1} \lvert f - c \rvert \, dx$ theo $c$ là độ dài của $\{ f < c \}$ trừ độ dài của $\{ f > c \}$. Nó triệt tiêu khi hai độ dài bằng nhau, và $e^{x} > 1$ khi và chỉ khi $x > 0$.
3. $1 < 1.175 < 1.543$. Hàm này lồi và tăng nhanh gần $x = 1$; chuẩn max phản ứng mạnh nhất với các giá trị lớn ở đó, chuẩn 1 phản ứng yếu nhất.
:::

::: hint exr:bap-sqrt-line
Sai số là hàm lõm, nên các điểm xen kẽ của nó là $0$, một điểm bên trong và $1$.
:::

::: solution exr:bap-sqrt-line
1. Cho sai số là $\sqrt{x} - a - bx$. Các giá trị bằng nhau tại $0$ và $1$ cho $b = 1$; cực trị bên trong nằm tại nơi $1/(2\sqrt{x}) = 1$, tức là tại $x = \frac{1}{4}$. Khi đó $-a = -E$ và $\frac{1}{4} - a = E$ cho $a = E = \frac{1}{8}$.
2. Hệ phương trình chuẩn $c_0 + \frac{1}{2} c_1 = \frac{2}{3}$, $\frac{1}{2} c_0 + \frac{1}{3} c_1 = \frac{2}{5}$ cho $\frac{4}{15} + \frac{4}{5} x$. Sai số lớn nhất của nó là $\frac{4}{15}$, tại $x = 0$, lớn hơn hai lần $\frac{1}{8}$.
3. Với $x = t^2$, sai số là $t - \frac{1}{8} - t^2$, với các giá trị $-\frac{1}{8}, \frac{1}{8}, -\frac{1}{8}$ tại $t = 0, \frac{1}{2}, 1$. Không gian $\operatorname{span}\{1, t^2\}$ thỏa mãn điều kiện Haar trên $[0, 1]$, nên ba điểm xen kẽ lại chứng minh rằng câu trả lời là tốt nhất.
:::

::: hint exr:bap-abs-coeffs
Theo tính đối xứng, các hệ số lẻ triệt tiêu. Với $k = 2m$, dùng $2 \cos \theta \cos 2m\theta = \cos(2m + 1)\theta + \cos(2m - 1)\theta$ trên $[0, \frac{\pi}{2}]$.
:::

::: solution exr:bap-abs-coeffs
1. $a_{2m} = \frac{2}{\pi} \int_0^{\pi/2} \bigl( \cos(2m + 1)\theta + \cos(2m - 1)\theta \bigr) d\theta = \frac{2}{\pi} \Bigl( \frac{(-1)^{m}}{2m + 1} + \frac{(-1)^{m + 1}}{2m - 1} \Bigr) = \frac{4}{\pi} \cdot \frac{(-1)^{m + 1}}{4m^2 - 1}$, và $a_0 = \frac{1}{2} \cdot \frac{4}{\pi}$.
2. Vì $\lvert T_k \rvert \le 1$, sai số không vượt quá $\frac{4}{\pi} \sum_{m > M} \frac{1}{4m^2 - 1} = \frac{2}{\pi} \sum_{m > M} \Bigl( \frac{1}{2m - 1} - \frac{1}{2m + 1} \Bigr) = \frac{2}{\pi (2M + 1)}$ với $n = 2M$ hoặc $2M + 1$. Tại $x = 0$, mọi số hạng bị bỏ đi có cùng dấu, nên cận đạt được.
3. Sai số cắt cụt vào khoảng $2/(\pi n) \approx 0.64/n$, và $E_n(\lvert x \rvert) \approx 0.28/n$, nên phép cắt cụt mất một thừa số khoảng $2.3$.
:::

::: hint exr:bap-remez-exp
Sai số $e^{x} - f_n$ gần với $a_{n + 1} T_{n + 1}$, và $I_k(1) \approx 2^{-k}/k!$ khi $k$ lớn.
:::

::: solution exr:bap-remez-exp
1. Chương trình in ra $E_n \cdot 2^{n} (n + 1)!$ giảm từ khoảng $1.12$ tại $n = 1$ đến $1.0496$ tại $n = 4$ và $1.0278$ tại $n = 8$.
2. Sai số cắt cụt $e^{x} - f_n$ là $a_{n + 1} T_{n + 1}$ cộng với các số hạng nhỏ hơn nhiều, nên nó gần như dao động đều tại $n + 2$ điểm cực trị của $T_{n + 1}$ với độ lớn $a_{n + 1}$. Theo @prop:bap-de-la-vallee-poussin, $E_n$ gần với $a_{n + 1} = 2 I_{n + 1}(1) \approx 2^{-n}/(n + 1)!$, và tỉ số tiến đến $1$.
3. Tỉ số giữa sai số nội suy và $E_n$ tiến đến $2$, như kết quả in ra trong @sec:bap-near-best cho thấy.
:::

::: hint exr:bap-weak-alternation
Với phần 1, tổng là tỉ sai phân $q[x_0, \dots, x_n]$. Với phần 3, áp dụng kết quả cho $2^{1 - n} T_n - p$ tại $n + 1$ điểm cực trị của $T_n$.
:::

::: solution exr:bap-weak-alternation
1. Dạng Lagrange cho $q[x_0, \dots, x_n] = \sum_j q(x_j)/\ell'(x_j)$, hệ số cao nhất của đa thức nội suy bậc $n$. Đa thức nội suy đó chính là $q$, có bậc nhỏ hơn $n$, nên tổng bằng $0$.
2. $\ell'(x_j) = \prod_{i \ne j} (x_j - x_i)$ có $n - j$ thừa số âm, nên dấu của nó là $(-1)^{n - j}$. Khi đó mọi số hạng $q(x_j)/\ell'(x_j)$ có dấu của $(-1)^{n}$ hoặc bằng $0$. Tổng bằng $0$, nên mọi số hạng bằng $0$, và $q$ có $n + 1$ không điểm. Do đó $q = 0$.
3. Cho $p$ monic bậc $n$ với $\lVert p \rVert_\infty \le 2^{1 - n}$, và $q = 2^{1 - n} T_n - p \in \mathcal{P}_{n - 1}$. Tại các điểm cực trị $\cos(j\pi/n)$, xếp theo thứ tự tăng, $T_n$ nhận các giá trị $\pm 1$ với dấu xen kẽ, nên $\pm (-1)^{j} q(x_j) = 2^{1 - n} \mp (-1)^{j} p(x_j) \ge 0$ với một dấu cố định. Phần 2 cho $q = 0$.
4. Cho $p^*$ và $p$ là các xấp xỉ tốt nhất, và cho $f - p^*$ bằng $\sigma (-1)^{j} E_n(f)$ tại $x_0 < \dots < x_{n + 1}$. Khi đó $q = p - p^* \in \mathcal{P}_n$ thỏa mãn $\sigma (-1)^{j} q(x_j) = E_n(f) - \sigma (-1)^{j} (f - p)(x_j) \ge 0$. Phần 2 với $n + 1$ thay cho $n$ cho $q = 0$.
:::

::: hint exr:bap-gauss-nodes
Với phần 1, lấy $w_j = \int_a^b \ell_j \, w \, dx$ với cơ sở Lagrange trên các không điểm. Với phần 2, viết $q = s p_n + r$ với $s, r \in \mathcal{P}_{n - 1}$.
:::

::: solution exr:bap-gauss-nodes
1. Mọi $q \in \mathcal{P}_{n - 1}$ bằng đa thức nội suy của nó $\sum_j q(x_j) \ell_j$, nên $\int q w = \sum_j q(x_j) \int \ell_j w$.
2. Với $q = s p_n + r$, tích phân $\int s p_n w$ bằng $0$ vì $p_n$ trực giao với $\mathcal{P}_{n - 1}$. Ngoài ra $q(x_j) = r(x_j)$, vì $p_n(x_j) = 0$. Vậy $\int q w = \int r w = \sum_j w_j r(x_j) = \sum_j w_j q(x_j)$.
3. $\ell_j^2 \in \mathcal{P}_{2n - 2}$ và $\ell_j(x_i) = 0$ với $i \ne j$, nên $w_j = \sum_i w_i \ell_j(x_i)^2 = \int \ell_j^2 w \, dx > 0$.
:::

::: hint exr:bap-hilbert-cond
Với phần 2, đặt $x = \frac{1}{2}(1 + t)$ và dùng @thm:bap-chebyshev-minimal trên $[-1, 1]$.
:::

::: solution exr:bap-hilbert-cond
1. $\lambda_{\max} \ge e_0^{\mathsf T} H_n e_0 = 1$, và thương Rayleigh của mọi $c$ nằm giữa $\lambda_{\min}$ và $\lambda_{\max}$.
2. Một đa thức monic bậc $m$ theo $x$ bằng $2^{-m}$ lần một đa thức monic theo $t$, nên chuẩn nhỏ nhất là $2^{-m} \cdot 2^{1 - m} = 2 \cdot 4^{-m}$. Với $m = n - 1$, giá trị này là $2 \cdot 4^{1 - n}$.
3. Với các hệ số này, $c^{\mathsf T} H_n c = \int_0^1 p^2 \, dx \le 4 \cdot 16^{1 - n}$, và $c^{\mathsf T} c \ge 1$ vì hệ số cao nhất bằng $1$. Vậy $\lambda_{\min} \le 64/16^{n}$ và $\kappa_2(H_n) \ge 16^{n}/64$. Với $n = 10$, điều này cho $1.7 \cdot 10^{10}$, so với giá trị thật $1.6 \cdot 10^{13}$; tốc độ tăng thật cho mỗi hàng gần $33$ khi $n = 10$, không phải $16$.
:::

::: hint exr:bap-bv-one
Lấy tích phân từng số hạng của $f' = \sum b_k T_k$ bằng đồng nhất thức, hoặc lấy tích phân từng phần @eq:bap-cheb-coeff theo $\theta$.
:::

::: solution exr:bap-bv-one
1. Tích phân từng phần trong @eq:bap-cheb-coeff cho $a_k = \frac{2}{\pi k} \int_0^{\pi} f'(\cos \theta) \sin \theta \sin k\theta \, d\theta$, vì các số hạng biên triệt tiêu. Với $2 \sin \theta \sin k\theta = \cos(k - 1)\theta - \cos(k + 1)\theta$, biểu thức này bằng $(b_{k - 1} - b_{k + 1})/(2k)$ với $k \ge 2$.
2. Trường hợp $\nu = 0$ cho $\lvert b_j \rvert \le 2V/(\pi j)$, nên $\lvert a_k \rvert \le \frac{V}{\pi k} \Bigl( \frac{1}{k - 1} + \frac{1}{k + 1} \Bigr) = \frac{2V}{\pi (k^2 - 1)}$.
3. Với $\lvert x \rvert$, $f' = \operatorname{sign} x$ và $V = 2$, nên cận là $4/(\pi (k^2 - 1))$. Theo @exr:bap-abs-coeffs, đây chính là $\lvert a_k \rvert$ với $k$ chẵn.
:::
