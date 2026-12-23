---
title: "Tính duy nhất trên toàn không gian"
source: content/N9-partial-differential-equations/05-heat-equation/06-pht-growth.md
source_hash: "a1f7490f"
translator: agent
reviewed_by: ""
---

## Nguyên lý cực đại với một chặn tăng trưởng

Trên $\mathbb{R}^n$, biên duy nhất là thời điểm ban đầu, $t = 0$. Chứng minh ở mục trước cần một điểm lớn nhất, và trên một tập không bị chặn có thể không có điểm nào như vậy: nhiệt có thể đến từ vô cực. Vì vậy ta chặn $u$ khi $|x|$ lớn, bằng cùng loại chặn như cho dữ kiện trong @thm:pht-cauchy.

Ta dùng một hàm so sánh tăng nhanh hơn mức nghiệm được phép tăng. Với $S > 0$, đặt
$$ \Phi_S(x, t) = \frac{1}{(S - t)^{n/2}} \exp\Big( \frac{|x|^2}{4(S - t)} \Big) , \qquad x \in \mathbb{R}^n , \; t < S . $$ {#eq:pht-barrier}
Sai khác một thừa số hằng, đây là nhân với $t - S$ thay cho $t$, nên cùng phép tính đó cho thấy $\Phi_S$ giải phương trình truyền nhiệt. Hàm này trở thành vô hạn tại $t = S$. @fig:pht-growth so sánh nó với một chặn của $u$.

::: figure fig:pht-growth {fig=n9-pht-growth width=0.8}
Chặn $A e^{ax^2}$ với $A = 1$ và $a = \frac14$ (nét đứt), và hàm so sánh $\mu \Phi_S(x, 0)$ với $n = 1$, $S = \frac12$ và $\mu = 0.1$, $0.01$, $0.001$ (nét liền). Thang dọc là thang logarit. Mỗi đường nét liền cắt đường nét đứt, và từ đó trở đi nó lớn hơn, tại mọi thời điểm $t \ge 0$. Khi $\mu$ giảm, giao điểm dịch ra xa.
:::

::: theorem thm:pht-growth (Nguyên lý cực đại với một chặn tăng trưởng) {lean="none: needs the weak maximum principle for the heat equation and the Gaussian comparison functions, which Mathlib does not have"}
Cho $T > 0$, cho $u$ liên tục trên $\mathbb{R}^n \times [0, T]$, và cho $u_t$, $u_{x_i}$ và $u_{x_i x_j}$ liên tục trên $\mathbb{R}^n \times (0, T]$. Giả sử $u_t \le \Delta u$ trên tập đó và, với các hằng số $A, a > 0$,
$$ u(x, t) \le A e^{a|x|^2} \qquad \text{với mọi } x \in \mathbb{R}^n , \; 0 \le t \le T . $$ {#eq:pht-growth-solution}
Khi đó
$$ \sup_{\mathbb{R}^n \times [0, T]} u = \sup_{\mathbb{R}^n} u(\cdot, 0) . $$ {#eq:pht-growth-maximum}
:::

::: proof
Đặt $M = \sup u(\cdot, 0)$. Nếu $M = \infty$ thì không có gì phải chứng minh. Kế hoạch như sau. Bước 1 chứng minh $u \le M$ trên một khoảng thời gian ngắn, có độ dài chỉ phụ thuộc vào $a$. Bước 2 lặp lại điều này từ điểm cuối của mỗi khoảng.

Bước 1. Trước hết giả sử $T \le \frac{1}{8a}$, và đặt $S = \frac{3}{16a}$. Khi đó $S - t$ nằm giữa $\frac{1}{16a}$ và $\frac{3}{16a}$ với $0 \le t \le T$, và
$$ \frac{1}{4(S - t)} \ge \frac{1}{4S} = \frac{4a}{3} > a . $$
Cho $\mu > 0$ và $v = u - \mu \Phi_S$. Khi đó $v_t \le \Delta v$. Với $|x| = r$ và $0 \le t \le T$ ta có $v(x, t) \le A e^{ar^2} - \mu S^{-n/2} e^{4ar^2/3}$. Vế phải dần tới $-\infty$ khi $r \to \infty$. Vậy nó không vượt quá $M$ với mọi $r \ge r_0$, trong đó $r_0$ phụ thuộc vào $\mu$.

Cho $r \ge r_0$, và cho $U$ là hình cầu mở $|x| < r$. Trên mặt đáy $v \le u \le M$, và trên các cạnh bên $v \le M$ theo cách chọn $r$. Theo @thm:pht-maximum, $v \le M$ trên $\overline{U_T}$. Vì mọi điểm $(x, t)$ đều nằm trong một hình trụ như vậy khi $r$ lớn, ta được $u(x, t) \le M + \mu \Phi_S(x, t)$ với mọi $x$ và $0 \le t \le T$. Với $(x, t)$ cố định, cho $\mu \to 0$. Vậy $u \le M$.

Bước 2. Với $T$ tổng quát, chia $[0, T]$ thành các khoảng $[t_{j-1}, t_j]$ có độ dài không quá $\frac{1}{8a}$. Hàm $u(x, t_{j-1} + t)$ thỏa mãn các giả thiết với cùng $A$ và $a$. Vậy theo Bước 1, $\sup_x u(x, t) \le \sup_x u(x, t_{j-1})$ với $t_{j-1} \le t \le t_j$. Bằng quy nạp, đại lượng này không vượt quá $M$.
:::

Định lý chỉ cần @eq:pht-growth-solution như một chặn trên. Để có tính duy nhất, ta áp dụng nó cho $u$ và $-u$, nên ta cần chặn cho $|u|$. Các hằng số $A$ và $a$ có thể lớn tùy ý, nhưng chúng phải như nhau với mọi $t \in [0, T]$.

::: example ex:pht-growth (Chặn này loại trừ điều gì, và cho phép điều gì)
Cho $u$ giải phương trình truyền nhiệt trên $\mathbb{R} \times [0, T]$ với $u(x, 0) = 0$. Nếu $|u| \le 10^6 e^{100 x^2}$ với mọi $x$ và $0 \le t \le T$ thì $u = 0$. Một chặn dạng $e^{|x|^3}$ không đủ cho chứng minh, vì không có $\Phi_S$ nào lớn hơn nó. Mục tiếp theo cho thấy chặn đó cũng không đủ cho kết quả.
:::

## Bài toán Cauchy đặt chỉnh

Ta phải nói rõ với những dữ kiện nào và trong lớp nghiệm nào. Cho $0 < T < T_a = \frac{1}{4a}$, với $T_a = \infty$ khi $a = 0$.

*Dữ kiện.* Hàm $g$ liên tục trên $\mathbb{R}^n$ với $|g(x)| \le A e^{a|x|^2}$ với một $A$ nào đó.

*Nghiệm.* Gọi $\mathcal{E}_T$ là tập mọi hàm $u$ liên tục trên $\mathbb{R}^n \times [0, T]$, có các đạo hàm liên tục $u_t$, $u_{x_i}$, $u_{x_i x_j}$ trên $\mathbb{R}^n \times (0, T]$, và thỏa mãn một chặn $|u(x, t)| \le B e^{b|x|^2}$ trên $\mathbb{R}^n \times [0, T]$. Các hằng số $B$ và $b$ có thể phụ thuộc vào $u$.

::: corollary cor:pht-well-posed (Bài toán Cauchy cho phương trình truyền nhiệt) {lean="none: needs the solution formula and the maximum principle for the heat equation, which Mathlib does not have"}
Với $g$ và $T$ như trên, bài toán
$$ u_t = \Delta u \ \text{ trên } \mathbb{R}^n \times (0, T] , \qquad u(x, 0) = g(x) $$
có đúng một nghiệm trong lớp $\mathcal{E}_T$, và @eq:pht-solution cho nghiệm đó khi $t > 0$. Nghiệm phụ thuộc liên tục vào dữ kiện: cho $u_1, u_2$ là các nghiệm ứng với $g_1$ và $g_2$.

1. Nếu $\sup |g_1 - g_2|$ hữu hạn thì trên $\mathbb{R}^n \times [0, T]$
$$ |u_1 - u_2| \le \sup |g_1 - g_2| . $$ {#eq:pht-stability}
2. Nếu $|g_1(x) - g_2(x)| \le \delta e^{a|x|^2}$ với mọi $x$ thì
$$ |u_1(x, t) - u_2(x, t)| \le \delta \, (1 - 4at)^{-n/2} \exp\Big( \frac{a|x|^2}{1 - 4at} \Big) , \qquad 0 \le t \le T . $$ {#eq:pht-stability-weight}
:::

::: proof
Sự tồn tại. Cho $u$ xác định bởi @eq:pht-solution khi $t > 0$, và cho $u(x, 0) = g(x)$. Theo @thm:pht-cauchy, hàm này liên tục trên $\mathbb{R}^n \times [0, T]$, trơn khi $t > 0$, và giải phương trình. Theo @eq:pht-solution-growth, $|u|$ không vượt quá $B e^{b|x|^2}$, với $b = \frac{a}{1 - 4aT}$ và $B = A(1 - 4aT)^{-n/2}$. Vậy $u \in \mathcal{E}_T$.

Tính duy nhất. Cho $u$ và $\tilde u$ là hai nghiệm trong $\mathcal{E}_T$, và đặt $w = u - \tilde u$. Khi đó $w_t = \Delta w$ và $w(\cdot, 0) = 0$. Nếu $|u| \le B e^{b|x|^2}$ và $|\tilde u| \le \tilde B e^{\tilde b|x|^2}$ thì $|w| \le (B + \tilde B) e^{c|x|^2}$ với $c = \max(b, \tilde b, 1)$. Vậy @thm:pht-growth áp dụng được cho $w$ và cho $-w$, và cho $w \le 0$ và $-w \le 0$.

Sự phụ thuộc. Theo tính duy nhất, $u_1 - u_2$ được cho bởi @eq:pht-solution với dữ kiện $g_1 - g_2$. Phần 4 của @thm:pht-cauchy cho @eq:pht-stability, còn phần 2 chính là @eq:pht-solution-growth cho dữ kiện $g_1 - g_2$.
:::

Gọi $X$ là tập các hàm liên tục bị chặn trên $\mathbb{R}^n$, và $Y$ là tập các hàm bị chặn trong $\mathcal{E}_T$, cả hai với khoảng cách $\sup |u_1 - u_2|$. Khi đó bài toán Cauchy đặt chỉnh theo nghĩa của @def:pcl-well-posed với mọi $T$, và hằng số trong ước lượng bằng $1$. Với dữ kiện tăng như $e^{a|x|^2}$, cần có điều kiện $T < T_a$ (@pit:pht-blow-up). Không có chặn nào cho sự tăng trưởng của $u$ thì tính duy nhất sai, như mục tiếp theo cho thấy.

::: check chk:pht-growth
1. Hãy kiểm tra với $n = 1$ rằng $\Phi_S$ giải $u_t = u_{xx}$.
2. Cho $u$ là một nghiệm bị chặn trên $\mathbb{R}^n \times [0, T]$ với $u(x, 0) \ge 0$. Để có $u \ge 0$, bạn cần chặn nào của @thm:pht-growth? Chặn đó có đúng không?
3. Hàm $u(x, t) = x$ là một nghiệm trên $\mathbb{R}$ với giá trị ban đầu không bị chặn. Nó có phải là nghiệm duy nhất trong $\mathcal{E}_T$ với $g(x) = x$ không?
:::
