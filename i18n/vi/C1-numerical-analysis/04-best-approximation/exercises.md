---
title: "Bài tập"
source: content/C1-numerical-analysis/04-best-approximation/exercises.md
source_hash: "a5d134e4"
translator: agent
reviewed_by: ""
---

::: exercise exr:bap-t4-t5 {level=1}
1. Tính $T_4$ và $T_5$ từ @eq:bap-chebyshev-rec.
2. Kiểm tra $T_4(\cos \theta) = \cos 4\theta$ tại $\theta = \frac{\pi}{3}$.
3. Viết $x^4$ dưới dạng một tổ hợp của $T_0$, $T_2$ và $T_4$.
:::

::: exercise exr:bap-zeros-t3 {level=1}
1. Tìm các không điểm và các điểm cực trị của $T_3$ trên $[-1, 1]$ từ @eq:bap-chebyshev-zeros.
2. Kiểm tra rằng $\frac{1}{4} T_3$ là monic và chuẩn max của nó bằng $\frac{1}{4}$.
3. So sánh với chuẩn max của đa thức bậc ba monic $x (x^2 - 1)$, có các không điểm cách đều.
:::

::: exercise exr:bap-ls-line {level=1}
Cho $f(x) = e^{x}$ trên $[0, 1]$.

1. Giải hệ phương trình chuẩn @eq:bap-normal để tìm đường thẳng tốt nhất theo chuẩn 2. Bạn sẽ tìm được $0.8731 + 1.6903 x$.
2. Tìm sai số lớn nhất của đường thẳng này trên $[0, 1]$.
3. Đường thẳng minimax có độ dốc $e - 1$. Tìm nó bằng @thm:bap-equioscillation và so sánh hai sai số lớn nhất.
:::

::: exercise exr:bap-check-alternation {level=1}
Dùng @thm:bap-equioscillation để xác định mỗi khẳng định có đúng hay không.

1. Trên $[-1, 1]$, đường thẳng tốt nhất cho $x^2$ là hằng số $\frac{1}{2}$.
2. Trên $[-1, 1]$, đa thức bậc 2 tốt nhất cho $x^3$ là $\frac{3}{4} x$.
3. Trên $[0, 1]$, đường thẳng tốt nhất cho $x^2$ là $x$.
:::

::: exercise exr:bap-strict-convex {level=2}
Một chuẩn là lồi chặt nếu $\lVert u \rVert = \lVert v \rVert = 1$ và $u \ne v$ kéo theo $\lVert \frac{1}{2}(u + v) \rVert < 1$.

1. Chứng minh rằng với một chuẩn lồi chặt, xấp xỉ tốt nhất từ một không gian con hữu hạn chiều là duy nhất.
2. Chứng minh rằng chuẩn 2 là lồi chặt.
3. Chứng minh rằng chuẩn max trên $C[0, 1]$ không lồi chặt, với $u = 1$ và $v = x$.
:::

::: exercise exr:bap-nonhaar {level=2}
Cho $f(x) = 1 - \lvert x \rvert$ trên $[-1, 1]$ và $W = \operatorname{span}\{x\}$.

1. Chứng minh rằng $\lVert f - c x \rVert_\infty = 1$ với mọi $c$ thỏa mãn $\lvert c \rvert \le 1$, và nó lớn hơn khi $\lvert c \rvert > 1$.
2. Kết luận rằng xấp xỉ đều tốt nhất từ $W$ không duy nhất.
3. Mọi phần tử khác không của $W$ triệt tiêu tại $0$. Giải thích vì sao điều này làm hỏng lập luận về tính duy nhất trong @thm:bap-equioscillation.
:::

::: exercise exr:bap-legendre-rec {level=2}
Dùng hệ thức truy hồi của @thm:bap-three-term với $w = 1$ trên $[-1, 1]$.

1. Chứng minh rằng mọi $\alpha_k$ bằng $0$, nhờ tính đối xứng.
2. Tính $\beta_1 = \frac{1}{3}$ và $\beta_2 = \frac{4}{15}$, và tìm các đa thức monic $p_2 = x^2 - \frac{1}{3}$ và $p_3 = x^3 - \frac{3}{5} x$.
3. Kiểm tra rằng $p_2$ và $p_3$ là bội của $P_2$ và $P_3$ từ @eq:bap-legendre.
:::

::: exercise exr:bap-best-constant {level=2}
1. Tìm xấp xỉ hằng số tốt nhất của $e^{x}$ trên $[-1, 1]$ theo chuẩn 1, chuẩn 2 và chuẩn max.
2. Chứng minh rằng theo chuẩn 1, hằng số tốt nhất cho $f$ là một giá trị trung vị: các tập nơi $f > c$ và nơi $f < c$ có độ dài bằng nhau.
3. Sắp xếp ba hằng số và giải thích thứ tự đó từ hình dạng của $e^{x}$.
:::

::: exercise exr:bap-sqrt-line {level=2}
1. Tìm đường thẳng minimax cho $\sqrt{x}$ trên $[0, 1]$, và chứng minh rằng nó là $x + \frac{1}{8}$ với $E_1 = \frac{1}{8}$.
2. Tìm đường thẳng tốt nhất cho $\sqrt{x}$ trên $[0, 1]$ theo chuẩn 2 và sai số lớn nhất của nó.
3. Chứng minh rằng phép thế $x = t^2$ biến phần 1 thành bài toán xấp xỉ tốt nhất của $t$ bởi $a + b t^2$ trên $[0, 1]$, và kiểm tra câu trả lời của bạn ở dạng này.
:::

::: exercise exr:bap-abs-coeffs {level=2}
1. Chứng minh từ @eq:bap-cheb-coeff rằng các hệ số Chebyshev của $\lvert x \rvert$ là $a_0 = \frac{2}{\pi}$, $a_{2m} = \frac{4}{\pi} \cdot \frac{(-1)^{m + 1}}{4m^2 - 1}$ với $m \ge 1$, và bằng $0$ với $k$ lẻ.
2. Chặn $\lVert \lvert x \rvert - f_n \rVert_\infty$ bằng tổng các hệ số bị bỏ đi, và chứng minh rằng nó là $O(1/n)$.
3. So sánh với $E_n(\lvert x \rvert)$ trong @fig:bap-equioscillation.
:::

::: exercise exr:bap-remez-exp {level=2 compute=true}
Dùng hàm Go `Remez` của gói `approx` để tính $E_n(e^{x})$ trên $[-1, 1]$ với $n = 1, \dots, 10$.

1. In ra $E_n \cdot 2^{n} (n + 1)!$ và kiểm tra rằng nó tiến đến $1$; bạn sẽ tìm được khoảng $1.0496$ tại $n = 4$ và $1.0278$ tại $n = 8$.
2. Giải thích giới hạn này bằng các hệ số $a_k = 2 I_k(1)$ của @sec:bap-series và @prop:bap-de-la-vallee-poussin.
3. So sánh $E_n$ với sai số của đa thức nội suy Chebyshev cùng bậc.
:::

::: exercise exr:bap-weak-alternation {level=3}
Cho $x_0 < x_1 < \dots < x_n$ và cho $q \in \mathcal{P}_{n - 1}$ thỏa mãn $(-1)^{j} q(x_j) \ge 0$ với mọi $j$.

1. Chứng minh rằng $\sum_j q(x_j)/\ell'(x_j) = 0$, với đa thức nút $\ell$ của @def:itp-node-polynomial.
2. Tìm dấu của $\ell'(x_j)$ và kết luận rằng $q = 0$.
3. Dùng điều này để chứng minh rằng $2^{1 - n} T_n$ là đa thức monic bậc $n$ duy nhất có chuẩn max bằng $2^{1 - n}$ trên $[-1, 1]$.
4. Cho một chứng minh thứ hai cho phần tính duy nhất của @thm:bap-equioscillation.
:::

::: exercise exr:bap-gauss-nodes {level=3}
Cho $p_n$ là đa thức trực giao bậc $n$ với một hàm trọng $w$ trên $[a, b]$, có các không điểm $x_1, \dots, x_n$ (@prop:bap-zeros-real).

1. Chứng minh rằng có các trọng số $w_1, \dots, w_n$ với $\sum_j w_j q(x_j) = \int_a^b q \, w \, dx$ với mọi $q \in \mathcal{P}_{n - 1}$.
2. Chia $q \in \mathcal{P}_{2n - 1}$ cho $p_n$ và chứng minh rằng cùng công thức đó đúng với $q$.
3. Áp dụng công thức cho $\ell_j^2$, với đa thức cơ sở Lagrange $\ell_j$, để chứng minh $w_j > 0$.
:::

::: exercise exr:bap-hilbert-cond {level=3}
1. Chứng minh rằng $\lambda_{\max}(H_n) \ge 1$ và $\lambda_{\min}(H_n) \le c^{\mathsf T} H_n c / c^{\mathsf T} c$ với mọi $c \ne 0$.
2. Lấy $c$ là các hệ số của đa thức monic bậc $n - 1$ có chuẩn max nhỏ nhất trên $[0, 1]$. Chứng minh rằng chuẩn này bằng $2 \cdot 4^{1 - n}$.
3. Kết luận $\kappa_2(H_n) \ge 16^{n}/64$, và so sánh với @fig:bap-hilbert.
:::

::: exercise exr:bap-bv-one {level=3}
Cho $f$ liên tục trên $[-1, 1]$ với các hệ số Chebyshev $a_k$, và cho $f'$ thuộc loại của @prop:bap-bv-decay với các hệ số $b_k$ và biến phân toàn phần $V$.

1. Dùng $T_{k + 1}'/(k + 1) - T_{k - 1}'/(k - 1) = 2T_k$ để chứng minh $a_k = (b_{k - 1} - b_{k + 1})/(2k)$ với $k \ge 2$.
2. Suy ra $\lvert a_k \rvert \le 2V/(\pi (k^2 - 1))$ từ trường hợp $\nu = 0$.
3. Chứng minh rằng cận này là chặt với $\lvert x \rvert$.
:::

::: exercise exr:bap-remez-convergence {level=4 source=remez1934}
Làm theo bài báo của Remez. Chứng minh rằng các sai số san bằng $\lvert E \rvert$ của thuật toán Remez tăng và hội tụ đến $E_n(f)$, và với $f$ trơn, sự hội tụ là bậc hai.
:::

::: exercise exr:bap-cheb-lebesgue {level=4 source=trefethen2019}
Chứng minh rằng hằng số Lebesgue của $n + 1$ điểm Chebyshev thỏa mãn $\Lambda_n \le \frac{2}{\pi} \log(n + 1) + 1$, và hằng số $\frac{2}{\pi}$ không thể làm nhỏ hơn.
:::

## Cùng trao đổi

- Chuẩn 2 cho xấp xỉ tốt nhất bằng cách giải một hệ tuyến tính, còn chuẩn max cần một phép lặp. Vì sao người ta vẫn ưa chuẩn max cho các hàm thư viện như $e^{x}$ và $\sin x$?
- Đa thức nội suy Chebyshev không bao giờ kém xấp xỉ tốt nhất quá vài lần. Khi nào thừa số đó đáng với chi phí của thuật toán Remez?
- Tốc độ giảm của các hệ số Chebyshev cho ta biết $f$ trơn đến mức nào. Một chương trình có thể dùng điều này như thế nào để quyết định khi nào dừng?
- Dự án nhỏ: viết một chương trình Go nhận một hàm, tính các hệ số Chebyshev của nó với $n$ tăng dần, và dừng khi các hệ số cuối cùng nhỏ hơn $10^{-15}$. Sau đó nó báo cáo bậc, tích phân và sai số lớn nhất trên một lưới mịn.
