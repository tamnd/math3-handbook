---
title: "Lời giải"
source: content/P7-mathematical-statistics/10-contiguity/solutions.md
source_hash: "76d7a0de"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cgla-opening
1. Giới hạn là $\Phi(1 - 1.6449) = \Phi(-0.6449) = 0.2595$.
2. Với $2h = z_{0.05}$, tức là $h = 0.8224$.
3. Trong trường hợp thứ nhất, $h = n^{1/4} \to \infty$, và lực tiến tới $1$. Trong trường hợp thứ hai, $h = 1/\sqrt n \to 0$, và lực tiến tới kích thước $0.05$ của kiểm định.
:::

::: answer chk:cgla-experiments
1. Bản thân hai phân phối không thay đổi theo $n$ và có cùng các tập không đáng kể, nên chúng liền kề lẫn nhau. Với các mẫu, độ tương hợp là $\rho^n$ với một số $\rho < 1$ cố định. Vậy $d_{TV}(P_n^n, Q_n^n) \to 1$. Khi đó có các tập $A_n$ với $P_n^n(A_n) \to 0$ và $Q_n^n(A_n) \to 1$, và không chiều nào có tính liền kề.
2. Ta có $\frac{dQ}{dP} = \frac12$ trên $(0, 1)$, nên $E_P \frac{dQ}{dP} = \frac12$. Tỉ số kia là $\frac{dP}{dQ} = 2$ trên $(0, 1)$ và $0$ trên $(1, 2)$, nên $E_Q \frac{dP}{dQ} = 1$.
3. “Có”. Nếu $P_n(A_n) \to 0$ thì $Q_n(A_n) \to 0$, và do đó $R_n(A_n) \to 0$.
:::

::: answer chk:cgla-first-lemma
1. Ta có $E V = 1$, nên $Q_n$ liền kề với $P_n$. Nhưng $P(V > 0) = \frac12$, nên $P_n$ không liền kề với $Q_n$.
2. Ta có $E V = e^{-1 + 1/2} = 0.6065$. Khối lượng bị mất là $1 - 0.6065 = 0.3935$.
3. Ở đẳng thức $P(U = 0) = 0$. Đẳng thức này cho tính khả tích đều của các $L_n$ và giới hạn $E_{P_n} L_n \to 1$.
:::

::: answer chk:cgla-third-lemma
1. Hiệp phương sai là $\tau = \frac12 \cdot 1 \cdot 2 = 1$. Kỳ vọng $-2$ bằng $-\frac12 \cdot 4$, nên @cor:cgla-shift áp dụng được, và phân phối giới hạn là $N(1, 1)$.
2. Giới hạn là $P(N(0.3989 \, h, \frac14) > 0) = \Phi(0.7979 \, h)$.
3. Khi đó $E V < 1$, và $R$ không phải là một phân phối xác suất. Một phần khối lượng của $Q_n$ nằm ở nơi mà xác suất dưới $P_n$ tiến tới $0$. Phân phối giới hạn dưới $P_n$ không cho biết $X_n$ làm gì ở đó.
:::

::: answer chk:cgla-dqm
1. Ta có $H^2 = 2 - (2 + t) e^{-t/2} = 2 - (2 + t) \big( 1 - \frac t2 + \frac{t^2}{8} \big) + O(t^3) = \frac{t^2}{4} + O(t^3)$ với $t > 0$. Đây là @eq:cgla-hellinger với $I = 1$.
2. “Không”. Tại $\theta_0 = 0$, mặt ngửa có xác suất $0$, còn tại $h$, mặt ngửa có xác suất $h^2$. Số này không phải là $o(h^2)$, nên @eq:cgla-new-mass không đúng.
3. Hàm điểm là $2 s_{\theta_0}$, vì trong @eq:cgla-dqm, $2 \eta \, s_{\theta_0}$ thay cho $h \, s_{\theta_0}$.
:::

::: answer chk:cgla-lan
1. Lôgarit của tỉ số là $h \Delta_n - \frac12 h^2$ với $\Delta_n = \sqrt n \, (\bar X - \theta_0)$ và $I = 1$. Với $h_n = h$, sai số là $0$.
2. Khi đó $h^{\mathsf T} \Delta_n$ có phương sai $0$, và tỉ số tiến tới $1$ theo xác suất. Ta cũng có $n H^2 \to 0$ theo @eq:cgla-hellinger. Vậy khoảng cách biến phân toàn phần giữa hai mẫu tiến tới $0$ theo @prop:cgla-products.
3. Ở bước 2. Kỳ vọng của $W_{n1}$ là $-H^2$, và $H^2$ chứa khối lượng của $q_n$ ở ngoài $\{p > 0\}$.
:::

::: answer chk:cgla-power
1. Gấp $1/(\frac12)^2 = 4$ lần.
2. Với phân phối Laplace, hiệu quả là $1.5/2 = 0.75$, và với phân phối đều, hiệu quả là $1/\frac13 = 3$.
3. Điều kiện 2 của @lem:cgla-sample-sizes nói về các tham số $\theta_n$ thay đổi theo $n$. Một cận riêng cho mỗi $\theta$ cố định không nói gì về $R_n$ dưới $\theta_n$.
:::

::: answer chk:cgla-representation
1. Trung bình của $\frac n2$ dữ liệu có phân phối $N(\frac{h}{\sqrt n}, \frac2n)$. Vậy $L_h = N(h, 2)$, và một hạch là $\kappa(x, \cdot) = N(x, 1)$.
2. Hạch $\kappa(x, \cdot) = N(0, 1)$ với mọi $x$. Trong giới hạn, $T_n$ chỉ là nhiễu và không nói gì về $h$.
3. Ở $X = I^{-1} \Delta$. Nếu $I$ suy biến thì không có phân phối $N(h, I^{-1})$.
:::

::: answer chk:cgla-test-bounds
1. Phần tử thứ nhất trên đường chéo của $I^{-1}$ là $1/(1 - \rho^2)$. Vậy cận là $\Phi(h_1 \sqrt{1 - \rho^2} - z_\alpha)$. Nếu đã biết $\theta_2$, cận là $\Phi(h_1 - z_\alpha)$. Việc không biết $\theta_2$ làm số dữ liệu cần thiết tăng gấp $1/(1 - \rho^2)$ lần.
2. Bây giờ trong chứng minh ta chỉ biết $\pi(0) \le \alpha$. Bổ đề Neyman-Pearson cho $0$ với giả thuyết đối $h$ cho ta $\Phi(\sqrt{h^{\mathsf T} I h} - z_\alpha) = \Phi(\sqrt{2 + 2 \rho} - z_\alpha)$.
3. Khoảng cách là $1 - (1 - \frac{h}{\sqrt n \, \theta_0})^n$, và nó tiến tới $1$.
:::

::: answer chk:cgla-computing
1. Với $X \sim N(0, 1)$, ta có $E e^{tX} = e^{t^2/2}$. Vậy kỳ vọng là $1$, và mômen bậc hai là $E e^{2hX - h^2} = e^{2h^2 - h^2} = e^{h^2}$.
2. Tăng $5^2 = 25$ lần.
3. “Không”. Một mẫu dưới $\theta_0$ không có giá trị nào lớn hơn $\theta_0$. Khối lượng của $P_\theta^n$ ở đó bị mất, và nó không xuất hiện trong trọng số nào.
:::

## Bài tập

::: solution exr:cgla-bounded-shift
Cho $\lvert a_n \rvert \le C$. Tỉ số là $e^{a_n x - a_n^2/2} \le e^{C \lvert x \rvert}$, và $G = e^{C \lvert X \rvert}$ có kỳ vọng hữu hạn với $X \sim N(0, 1)$. Vậy $Q_n(A_n) \le M P_n(A_n) + E[G \, \mathbf{1} \{G > M\}]$ với mọi $M > 0$. Nếu $P_n(A_n) \to 0$, trước hết cho $n \to \infty$, sau đó cho $M \to \infty$. Ta được $Q_n(A_n) \to 0$.

Cho $a_n$ không bị chặn. Khi đó $\lvert a_n \rvert \to \infty$ dọc theo một dãy con. Với các $n$ này, đặt $A_n = \{ \lvert x \rvert > \frac12 \lvert a_n \rvert \}$, và đặt $A_n = \emptyset$ với các $n$ còn lại. Khi đó $P_n(A_n) \to 0$. Nhưng $Q_n(A_n) \ge \Phi(\frac12 \lvert a_n \rvert) \to 1$ dọc theo dãy con.
:::

::: solution exr:cgla-total-variation
Ta có $\lvert P_n(A_n) - Q_n(A_n) \rvert \le d_{TV}(P_n, Q_n) \to 0$. Vậy nếu một trong hai xác suất tiến tới $0$ thì xác suất kia cũng thế.

Điều ngược lại sai. Các dãy hằng $P_n = N(0, 1)$ và $Q_n = N(1, 1)$ có cùng các tập không đáng kể, nên chúng liền kề lẫn nhau. Khoảng cách giữa chúng là một hằng số dương.
:::

::: solution exr:cgla-mean-limit
Cho $P_n = N(0, 1)$, và cho $Q_n$ có mật độ $(1 - c) \varphi_0(x) + c \, \varphi_0(x - n)$. Tỉ số là $1 - c + c \, e^{nx - n^2/2}$. Tỉ số này tiến tới $1 - c$ với mọi $x$, nên $V = 1 - c$.

Đặt $L_n = dQ_n/dP_n$. Theo @eq:cgla-split, xác suất dưới $Q_n$ để $p_n > 0$ và $L_n \le K$ là $E_{P_n}[L_n \, \mathbf{1} \{L_n \le K\}]$. Hàm $x \, \mathbf{1} \{x \le K\}$ bị chặn trên $[0, \infty)$ và liên tục trừ tại $K$. Vậy theo @thm:wconv-mapping, kỳ vọng này tiến tới $E[V \, \mathbf{1} \{V \le K\}]$.
:::

::: solution exr:cgla-poisson-zeros
Hàm điểm là $s(x) = \frac{x - \lambda_0}{\lambda_0}$, và thông tin là $\frac{1}{\lambda_0}$. Các điều kiện thông tin được thỏa mãn, nên theo @prop:cgla-dqm-sufficient và @thm:cgla-lan, ta có thể dùng @thm:cgla-slope.

*Trung bình.* Ở đây $\psi(x) = x - \lambda_0$, $\tau^2 = \lambda_0$ và $E \psi s = 1$. Hệ số góc là $1/\sqrt{\lambda_0}$, giá trị lớn nhất có thể có.

*Tỉ lệ các giá trị $0$.* Kiểm định bác bỏ khi có ít giá trị $0$. Vậy cho $T_n$ là số đối của tỉ lệ các giá trị $0$, với $\psi(x) = e^{-\lambda_0} - \mathbf{1} \{x = 0\}$. Khi đó $\tau^2 = e^{-\lambda_0} (1 - e^{-\lambda_0})$ và $E \psi s = - P(X_1 = 0) \cdot (-1) = e^{-\lambda_0}$, vì $E s = 0$ và $s(0) = -1$. Hệ số góc là
$$ \frac{e^{-\lambda_0}}{\sqrt{e^{-\lambda_0} (1 - e^{-\lambda_0})}} = \frac{1}{\sqrt{e^{\lambda_0} - 1}} . $$
Thương của các bình phương là $\lambda_0/(e^{\lambda_0} - 1)$. Với $\lambda_0 = 1$, thương này là $0.582$.
:::

::: solution exr:cgla-rare-heads
Gọi $S$ là số mặt ngửa. Trước hết cho $a > 0$. Với $0^0 = 1$, tỉ số là
$$ \Big( \frac ba \Big)^S \Big( \frac{1 - b/n}{1 - a/n} \Big)^{n - S} . $$
Dưới $P_n$, số $S$ hội tụ theo phân phối tới một biến Poisson $N_a$ với kỳ vọng $a$, và $\frac Sn \to 0$ theo xác suất. Vậy tỉ số hội tụ theo phân phối tới $V = (\frac ba)^{N_a} e^{a - b}$. Ta có $E \, t^{N_a} = e^{a(t - 1)}$, nên $E V = e^{a - b} e^{b - a} = 1$. Do đó $Q_n$ liền kề với $P_n$ với mọi $b \ge 0$. Nếu $b > 0$ thì $V > 0$ và $P_n$ liền kề với $Q_n$. Nếu $b = 0$ thì $P(V = 0) = P(N_a \ge 1) > 0$, và $P_n$ không liền kề với $Q_n$.

Cho $a = 0$. Khi đó $S = 0$ dưới $P_n$, và tỉ số là $(1 - \frac bn)^n \to e^{-b}$. Vậy $P_n$ liền kề với $Q_n$, còn $Q_n$ chỉ liền kề với $P_n$ khi $b = 0$.

Tóm lại, $Q_n$ liền kề với $P_n$ khi và chỉ khi $a > 0$ hoặc $b = 0$. Chiều ngược lại đúng khi và chỉ khi $b > 0$ hoặc $a = 0$.
:::

::: solution exr:cgla-independent
Đặt $L_n = dQ_n/dP_n$. Theo @eq:cgla-tight và @thm:wconv-prokhorov, mỗi dãy con có một dãy con nữa mà dọc theo đó $L_n \Rightarrow V$ dưới $P_n$. Vì $X_n$ và $L_n$ độc lập nên $(X_n, L_n) \Rightarrow (X, V)$ với $X$ và $V$ độc lập. Theo @thm:cgla-third-lemma, dọc theo dãy con này, phân phối giới hạn của $X_n$ dưới $Q_n$ là
$$ R(B) = E [ \mathbf{1}_B(X) V ] = P(X \in B) \, E V = P(X \in B) . $$
Giới hạn này là như nhau với mọi dãy con, nên $X_n \Rightarrow X$ dưới $Q_n$.

Trong @ex:cgla-normal-shift, tỉ số là một hàm của $\bar X$, và với dữ liệu chuẩn, phương sai mẫu $S^2$ độc lập với $\bar X$. Vậy $\sqrt n \, (S^2 - 1)$ có cùng một phân phối giới hạn dưới cả hai dãy. Thật ra, phân phối của nó dưới hai dãy là như nhau với mọi $n$. Một kiểm định chỉ dùng $S^2$ có hệ số góc $0$ đối với kỳ vọng.
:::

::: solution exr:cgla-location
*Hàm $g = \sqrt f$.* Tại một điểm mà $f = 0$ và $f'$ tồn tại, ta có $f' = 0$, vì $f \ge 0$ đạt cực tiểu ở đó. Đặt $w = f'/(2 \sqrt f)$ trên $\{f > 0\}$ và $w = 0$ ở ngoài tập này. Khi đó $\int w^2 = \frac14 I$, nên $w$ khả tích trên các khoảng bị chặn. Với $\varepsilon > 0$, hàm $\sqrt{f + \varepsilon}$ liên tục tuyệt đối trên các khoảng bị chặn, vì căn bậc hai có đạo hàm bị chặn trên $[\varepsilon, \infty)$. Vậy
$$ \sqrt{f(y) + \varepsilon} - \sqrt{f(x) + \varepsilon} = \int_x^y \frac{f'}{2 \sqrt{f + \varepsilon}} \, du . $$
Hàm dưới dấu tích phân có giá trị tuyệt đối không vượt quá $\lvert w \rvert$ và tiến tới $w$ hầu khắp nơi khi $\varepsilon \to 0$. Theo định lý hội tụ trội, $g(y) - g(x) = \int_x^y w$.

*Đạo hàm trong $L^2$.* Với $t \ne 0$, ta có $g(x - t) - g(x) = - t \int_0^1 w(x - ut) \, du$. Theo bất đẳng thức Minkowski cho tích phân,
$$ \lVert g(\cdot - t) - g + t w \rVert \le \lvert t \rvert \int_0^1 \lVert w(\cdot - ut) - w \rVert \, du \le \lvert t \rvert \sup_{\lvert u \rvert \le \lvert t \rvert} \lVert w(\cdot - u) - w \rVert . $$
Các phép tịnh tiến liên tục trong $L^2(\mathbb{R})$, nên thừa số cuối tiến tới $0$. Đây là @eq:cgla-dqm tại $\theta = 0$ với $\frac12 s \sqrt f = - w$, tức là $s = - f'/f$. Tại một $\theta$ khác, mọi hàm được dịch chuyển một đoạn $\theta$.
:::

::: solution exr:cgla-triangle
*Phần 1.* Giả sử mô hình khả vi theo trung bình bình phương tại $0$ với hàm điểm $s$. Khi đó $(\sqrt{f(x - t)} - \sqrt{f(x)})/t \to \frac12 s(x) \sqrt{f(x)}$ trong $L^2$ khi $t \to 0$, và hầu khắp nơi dọc theo một dãy con. Với $0 < \lvert x \rvert < 1$, giới hạn là $- f'(x)/(2 \sqrt{f(x)})$. Vậy $s = - f'/f$ hầu khắp nơi trên $(-1, 1)$, và
$$ E s^2 = \int_{-1}^1 \frac{f'(x)^2}{f(x)} \, dx = 2 \int_0^1 \frac{dx}{1 - x} = \infty . $$
Điều này mâu thuẫn với @prop:cgla-dqm-score.

*Phần 2.* Với $t < x < 1$, đặt $u = 1 - x$. Khi đó $f(x) = u$ và $f(x - t) = u + t$, với $0 < u < 1 - t$. Hiệu của các căn là $t/(\sqrt{u + t} + \sqrt u) \ge t/(2 \sqrt{u + t})$. Do đó
$$ H^2(P_t, P_0) \ge \int_0^{1 - t} \frac{t^2}{4 (u + t)} \, du = \frac{t^2}{4} \ln \frac1t . $$
Với $t = h/\sqrt n$ và $h > 0$, ta được $n H^2 \ge \frac{h^2}{4} \ln \frac{\sqrt n}{h} \to \infty$. Theo @prop:cgla-products, khoảng cách giữa hai mẫu tiến tới $1$. Vậy ở đây dữ liệu phân biệt được các tham số có khoảng cách nhỏ hơn $1/\sqrt n$ một chút.
:::

::: solution exr:cgla-logistic-median
Gọi $T_n$ là trung vị mẫu. Phân phối của $T_n - \theta$ không phụ thuộc vào $\theta$, nên $\mu(\theta) = \theta$. Theo @prop:sdist-quantile-asymptotic, $\tau = 1/(2 f(0))$. Với phân phối logistic, $f(0) = \frac14$, nên $\tau = 2$ và $\mu'(0)/\tau(0) = \frac12$. Đây là hệ số góc của kiểm định dấu. Điều kiện 1 của bổ đề được thỏa mãn, với cùng lập luận như trong chứng minh của @thm:cgla-wilcoxon.

Kiểm định hạng có dấu Wilcoxon có hệ số góc $1/\sqrt3$ theo @ex:cgla-logistic. Theo @eq:cgla-efficiency, trung vị cần số dữ liệu gấp $\frac{1/3}{1/4} = \frac43$ lần.
:::

::: solution exr:cgla-four-cells
Gọi $\theta$ là vectơ ba xác suất đầu tiên, với $\theta_0 = (\frac14, \frac14, \frac14)$ và tham số địa phương $(d_1, d_2, d_3)$. Các điều kiện thông tin được thỏa mãn ở gần $\theta_0$. Với một quan sát rơi vào ô $x$, ta có $h^{\mathsf T} s(x) = 4 d_x$.

Gọi $N_i$ là các số đếm, và cho $Y_n$ có các tọa độ $(N_i - \frac n4)/\sqrt{n/4}$. Vậy $Y_n = n^{-1/2} \sum_j \psi(X_j)$ với $\psi_i(x) = 2 (\mathbf{1} \{x = i\} - \frac14)$, và thống kê Pearson là $\lvert Y_n \rvert^2$. Ma trận hiệp phương sai của $\psi$ là $\Pi = \mathbf{1}_4 - u u^{\mathsf T}$ với $u = \frac12 (1, 1, 1, 1)$. Đây là phép chiếu lên không gian các vectơ có tổng $0$. Kỳ vọng của $\psi_i \cdot h^{\mathsf T} s$ là $\frac14 \sum_x \psi_i(x) \, 4 d_x = 2 d_i$, vì $\sum_x d_x = 0$. Theo @cor:cgla-linear, $Y_n \Rightarrow N(2d, \Pi)$ dưới các giả thuyết đối.

Vectơ $2d$ thuộc ảnh của $\Pi$, và ảnh này có số chiều $3$. Vậy $\lvert Y_n \rvert^2$ hội tụ tới $\chi^2(3, \lambda)$ với $\lambda = 4 \lvert d \rvert^2$. Lực tiến tới xác suất để biến này lớn hơn $7.815$, phân vị $0.95$ của $\chi^2_3$. Với $d = \frac12 (1, 1, -1, -1)$, ta có $\lambda = 4$. Nếu viết phân phối này thành hỗn hợp của các phân phối $\chi^2_{3 + 2j}$ với các trọng số Poisson có kỳ vọng $\frac\lambda2 = 2$, ta tính được xác suất là $0.359$.
:::

::: solution exr:cgla-regression
Mọi xác suất đều lấy dưới $P_n$. Đặt $t_i = h x_i/\sqrt n$. Khi đó $\sum_i t_i^2 \to h^2 v$ và $m_n = \max_i \lvert t_i \rvert \to 0$. Các sai số $e_i$ có mật độ $f$, và tỉ số là $\prod_i f(e_i - t_i)/f(e_i)$. Đặt $W_i = 2 \big( \sqrt{f(e_i - t_i)/f(e_i)} - 1 \big)$ và $s_i = s(e_i)$. Các số $x_i$ đóng vai trò của các hằng số trong chứng minh của @thm:cgla-lan.

*Bậc nhất.* Theo @eq:cgla-dqm, có một hàm $\omega$ thỏa mãn $\omega(t) \to 0$ khi $t \to 0$ và $E(W_i - t_i s_i)^2 \le t_i^2 \, \omega(t_i)$. Vậy
$$ e_n = \sum_i E (W_i - t_i s_i)^2 \le \sup_{\lvert t \rvert \le m_n} \omega(t) \, \sum_i t_i^2 \to 0 . $$
Theo @eq:cgla-hellinger, $E W_i = - H^2 = - t_i^2 (\frac14 I + o(1))$ đều theo $i$, nên $\sum_i E W_i \to - \frac14 h^2 v I$. Phương sai của $\sum_i (W_i - t_i s_i)$ không vượt quá $e_n$. Do đó $\sum_i W_i = \sum_i t_i s_i - \frac14 h^2 v I + o_P(1)$.

*Các bình phương.* Theo bất đẳng thức Cauchy-Schwarz, $\sum_i E \lvert W_i^2 - t_i^2 s_i^2 \rvert \to 0$. Ta chỉ ra rằng $\sum_i t_i^2 s_i^2 \to h^2 v I$ theo xác suất. Với $K > 0$, tách $s_i^2$ thành $s_i^2 \, \mathbf{1} \{s_i^2 \le K\}$ và phần còn lại. Tổng ứng với phần thứ nhất có phương sai không vượt quá $K^2 \sum_i t_i^4 \le K^2 m_n^2 \sum_i t_i^2 \to 0$. Kỳ vọng của tổng ứng với phần còn lại là $\sum_i t_i^2 \, E [ s_1^2 \, \mathbf{1} \{s_1^2 > K\} ]$. Với $K$ lớn, số này nhỏ với mọi $n$. Vậy $\sum_i t_i^2 (s_i^2 - I) \to 0$ theo xác suất.

*Số hạng lớn nhất.* Với $\varepsilon > 0$,
$$ P \big( \max_i \lvert W_i \rvert > \varepsilon \big) \le \frac{4}{\varepsilon^2} \Big( \sum_i t_i^2 \, E \big[ s_1^2 \, \mathbf{1} \{ m_n \lvert s_1 \rvert > \tfrac \varepsilon2 \} \big] + e_n \Big) \to 0 . $$

*Lôgarit.* Bước 4 trong chứng minh của @thm:cgla-lan vẫn đúng mà không cần thay đổi gì. Bước này cho
$$ \ln \frac{dQ_n}{dP_n} = \sum_i W_i - \tfrac14 \sum_i W_i^2 + o_P(1) = h \Delta_n - \tfrac12 h^2 v I + o_P(1) . $$

*Phân phối giới hạn.* Các số hạng $n^{-1/2} x_i s_i$ độc lập và có kỳ vọng $0$, và tổng các phương sai của chúng tiến tới $v I$. Nếu $I = 0$ thì $\Delta_n = 0$ hầu chắc chắn. Nếu $I > 0$ thì điều kiện Lindeberg được thỏa mãn, vì với $c_n = \max_i \lvert x_i \rvert/\sqrt n \to 0$,
$$ \sum_i \frac{x_i^2}{n} \, E \big[ s_1^2 \, \mathbf{1} \{ c_n \lvert s_1 \rvert > \varepsilon \} \big] \to 0 . $$
Vậy @thm:lind-lindeberg-feller cho ta $\Delta_n \Rightarrow N(0, v I)$.
:::

::: solution exr:cgla-jump
*Rút gọn.* Nếu ta trừ $h_0/n$ khỏi mọi dữ liệu, phân phối ứng với $h$ trở thành phân phối ứng với $h - h_0$. Điều tương tự đúng với quan sát $h + Z$. Vậy chỉ cần lấy $h_0 = 0$ và các số thực $h_1, \ldots, h_J$ bất kỳ.

*Số mũ.* Dưới $P_0^n$, mọi $X_i$ đều dương. Đặt $Z_n = n \min_i X_i$. Với xác suất $1$, tỉ số ứng với $h$ là
$$ \mathbf{1} \{ Z_n > h \} \, \exp \Big( \sum_{i=1}^n \big( g(X_i - \tfrac hn) - g(X_i) \big) \Big) . $$
Trên $\{Z_n > h\}$, số mũ là $- \frac hn \sum_i g'(X_i) + r_n$ theo định lý giá trị trung bình. Ở đây $\lvert r_n \rvert \le \frac{\lvert h \rvert}{n} \sum_i \omega_n(X_i)$, trong đó $\omega_n(x)$ là giá trị lớn nhất của $\lvert g'(y) - g'(x) \rvert$ với $y \ge 0$ và $\lvert y - x \rvert \le \lvert h \rvert/n$. Các hàm $\omega_n$ bị chặn và tiến tới $0$ tại mỗi điểm. Vậy $E \omega_n(X_1) \to 0$ và $r_n = o_P(1)$.

Đạo hàm $f' = g' f$ khả tích, nên $f(x)$ có giới hạn khi $x \to \infty$. Giới hạn đó là $0$, vì $f$ khả tích. Theo luật số lớn, $\frac1n \sum_i g'(X_i)$ tiến tới $\int_0^\infty g' f \, dx = \int_0^\infty f' \, dx = -a$. Vậy số mũ tiến tới $a h$ theo xác suất.

*Giá trị nhỏ nhất.* Với $x \ge 0$, ta có $P(Z_n > x) = \big( 1 - \int_0^{x/n} f \big)^n \to e^{-ax}$. Vậy $Z_n \Rightarrow Z$. Theo @thm:wconv-slutsky và @thm:wconv-mapping, các tỉ số ứng với $h_1, \ldots, h_J$ hội tụ đồng thời theo phân phối tới $e^{a h_j} \, \mathbf{1} \{ Z > h_j \}$. Hàm $\mathbf{1} \{z > h_j\}$ liên tục trừ tại một điểm; điểm này có xác suất $0$ nếu $h_j > 0$ và không có vai trò gì nếu $h_j \le 0$.

*Giới hạn.* Biến $h + Z$ có mật độ $a e^{-a(x - h)}$ với $x > h$. Tỉ số của mật độ này đối với mật độ của $Z$, tính tại $Z$, là $e^{ah} \, \mathbf{1} \{Z > h\}$. Đó chính là các giới hạn trên.
:::

::: solution exr:cgla-best-scores
Cho $F$ là hàm phân phối của $f$, và đặt $\varphi_f(u) = - \frac{f'}{f} (F^{-1}(u))$. Với $h = 0$, mọi $F(X_i)$ và $F(Y_j)$ có phân phối đều. Hàm điểm của mô hình vị trí là $s(y) = \varphi_f(F(y))$, nên $\int_0^1 \varphi_f = 0$ và $\int_0^1 \varphi_f^2 = I$.

*Tỉ số.* Chỉ có $n$ dữ liệu $Y_j$ thay đổi, và $\frac{h}{\sqrt N} = \frac{h_n}{\sqrt n}$ với $h_n \to h \sqrt{1 - \nu}$. Theo @exr:cgla-location và @thm:cgla-lan, lôgarit của tỉ số là
$$ \frac{h}{\sqrt N} \sum_{j=1}^n \varphi_f(F(Y_j)) - \tfrac12 h^2 (1 - \nu) I + o_P(1) . $$

*Thống kê.* Gọi $T_N$ là tổng các điểm số. Trong @thm:dlth-rank, các hằng số $c$ là $1$ với mẫu thứ hai và $0$ với mẫu thứ nhất, và $C_N^2 = \frac{mn}{N}$. Với $h = 0$, định lý cho
$$ \frac{T_N - E T_N}{C_N} = \frac{1}{C_N} \Big( \frac mN \sum_{j=1}^n \varphi(F(Y_j)) - \frac nN \sum_{i=1}^m \varphi(F(X_i)) \Big) + o_P(1) . $$
Theo @thm:lind-multivariate áp dụng cho mỗi mẫu, hai biểu thức này có một phân phối giới hạn chuẩn đồng thời. Hiệp phương sai của nó chỉ đến từ các $Y_j$:
$$ \tau = \lim \frac{1}{C_N} \cdot \frac mN \cdot \frac{h}{\sqrt N} \cdot n \int_0^1 \varphi \varphi_f \, du = h \sqrt{\nu (1 - \nu)} \int_0^1 \varphi \varphi_f \, du . $$

*Lực.* Theo @cor:cgla-shift, $(T_N - E T_N)/C_N \Rightarrow N(\tau, \sigma_\varphi^2)$ dưới các giả thuyết đối. Các giá trị tới hạn, sau khi biến đổi theo cùng cách đó, tiến tới $\sigma_\varphi z_\alpha$. Vậy lực tiến tới
$$ \Phi \Big( h \sqrt{\nu (1 - \nu)} \; \frac{1}{\sigma_\varphi} \int_0^1 \varphi \varphi_f \, du - z_\alpha \Big) . $$
Vì $\int \varphi_f = 0$, ta có thể thay $\varphi$ bằng $\varphi - \bar\varphi$. Theo bất đẳng thức Cauchy-Schwarz, thương này không vượt quá $\sqrt I$, và dấu bằng xảy ra khi và chỉ khi $\varphi = c_0 + c_1 \varphi_f$ hầu khắp nơi với $c_1 > 0$. Vậy trong các kiểm định này, $\varphi_f$ cho lực giới hạn lớn nhất với $h > 0$.

*Ba phân phối.* Với phân phối chuẩn, $-f'/f = x$ và $\varphi_f(u) = \Phi^{-1}(u)$. Với phân phối logistic, $-f'/f = 2F - 1$ và $\varphi_f(u) = 2u - 1$: đây là kiểm định Wilcoxon. Với phân phối Laplace, $\varphi_f(u) = \operatorname{sgn}(u - \frac12)$. Với các điểm số $\varphi_f \big( \frac{i}{N + 1} \big)$, kiểm định này đếm xem có bao nhiêu $Y_j$ lớn hơn trung vị của mọi dữ liệu. Giới hạn vẫn như vậy (@thm:dlth-rank). Với $N$ lẻ, nếu một $Y_j$ là trung vị thì nó được đếm là một nửa.
:::

::: solution exr:cgla-exponential-kernel
*Phần 1.* Dưới $\theta_0$, các thống kê $T_n$ và $Z_n$ hội tụ theo phân phối, nên các cặp là chặt. Theo @thm:wconv-prokhorov, dọc theo một dãy con ta có $(T_n, Z_n) \Rightarrow (S, Z)$ dưới $\theta_0$. Với $h \ge 0$, tỉ số trong @eq:cgla-uniform-ratio là một hàm của $Z_n$ và hội tụ tới $e^{h/\theta_0} \, \mathbf{1} \{Z > h\}$, đồng thời với $T_n$. Theo @prop:cgla-uniform, các phân phối ứng với $h$ liền kề với các phân phối ứng với $0$. Vậy @thm:cgla-third-lemma cho
$$ L_h(B) = E \big[ \mathbf{1}_B(S) \, e^{h/\theta_0} \, \mathbf{1} \{ Z > h \} \big] . $$
Cho $\kappa$ là một phân phối có điều kiện chính quy của $S$ khi biết $Z$ (@lem:smod-regular-vector). Khi đó
$$ L_h(B) = \int_h^\infty \kappa(z, B) \, \frac{1}{\theta_0} e^{-(z - h)/\theta_0} \, dz = E \kappa(h + Z, B) . $$ {#eq:cgla-exponential-kernel}
Dãy con và $\kappa$ không phụ thuộc vào $h$.

*Phần 2, một gốc mới.* Cho $b \in \{0, 1, 2, \ldots\}$ và $\theta'_n = \theta_0 + \frac bn$. Dưới $\theta'_n$, ta có $n (\theta'_n - M_n) \Rightarrow Z$, theo phép tính trong phần 1 của @prop:cgla-uniform. Với $h \ge -b$ và $u = h + b \ge 0$, ta có $\theta_0 - \frac hn = \theta'_n - \frac un$. Tỉ số của các phân phối này là $(1 - \frac{u}{n \theta'_n})^{-n} \, \mathbf{1} \{ n(\theta'_n - M_n) > u \}$, và nó hội tụ tới $e^{u/\theta_0} \, \mathbf{1} \{Z > u\}$. Giới hạn này có kỳ vọng $1$, nên các phân phối đó liền kề với các phân phối ứng với $\theta'_n$. Như trong phần 1, có một hạch $\kappa'_b$ sao cho $L_h(B) = E \kappa'_b(h + b + Z, B)$ với mọi $h \ge -b$. Đặt $\kappa_b(x, B) = \kappa'_b(x + b, B)$ với $x > -b$. Khi đó với mọi $h \ge -b$,
$$ \int_h^\infty \kappa_b(x, B) \, e^{-x/\theta_0} \, dx = \theta_0 \, e^{-h/\theta_0} L_h(B) . $$

*Các hạch trùng nhau.* Vế phải không phụ thuộc vào $b$. Cho $b < c$. Các tích phân của $\kappa_b(x, B) e^{-x/\theta_0}$ và $\kappa_c(x, B) e^{-x/\theta_0}$ trên mỗi khoảng trong $(-b, \infty)$ bằng nhau. Vậy $\kappa_b(x, B) = \kappa_c(x, B)$ với hầu hết mọi $x > -b$. Ta dùng điều này cho mọi $b < c$ và cho các tập $B = (-\infty, q]$ với $q$ hữu tỉ; có đếm được các tập như vậy. Các tập này xác định một phân phối trên $\mathbb{R}$. Vậy có một tập không đáng kể chung $\mathcal{N}$ sao cho với $x \notin \mathcal{N}$, mọi phân phối $\kappa_b(x, \cdot)$ với $b > -x$ đều bằng nhau.

Với $x \notin \mathcal{N}$, cho $\kappa(x, \cdot)$ là phân phối chung này, và với $x \in \mathcal{N}$, cho nó là khối lượng $1$ tại $0$. Đây là một hạch xác suất. Với mỗi $h$, chọn một số nguyên $b \ge 0$ thỏa mãn $h \ge -b$. Khi đó $L_h(B) = E \kappa_b(h + Z, B) = E \kappa(h + Z, B)$, vì $h + Z$ có mật độ.
:::

::: solution exr:cgla-weights
Phân phối chính xác của thống kê dưới giả thuyết được suy ra từ $\prod_{i=1}^n \frac12 (1 + x^i)$. Trọng số của một mẫu là $e^{h Z_n - h^2/2}$ với $Z_n = \sqrt n \, \bar X$. Các hàm `SignedRankCritical` và `Weighted` trong `examples/P7/local/`, với một hạt giống cố định, cho các giá trị sau. Số đứng sau $\pm$ là một sai số chuẩn ước lượng.

| $n$ | bác bỏ từ | kích thước | lực với $h = 1$ | lực với $h = 2$ |
| --- | --- | --- | --- | --- |
| $10$ | $45$ | $0.0420$ | $0.206 \pm 0.004$ | $0.545 \pm 0.028$ |
| $20$ | $150$ | $0.0487$ | $0.238 \pm 0.004$ | $0.593 \pm 0.018$ |
| $40$ | $534$ | $0.0486$ | $0.243 \pm 0.004$ | $0.593 \pm 0.020$ |
| giới hạn | | $0.05$ | $0.2522$ | $0.6216$ |

Giới hạn là $\Phi(h \sqrt{3/\pi} - z_{0.05})$. Với $n = 10$, kích thước nhỏ hơn của kiểm định giải thích một phần độ chênh lệch so với giới hạn. Với $h = 2$, tỉ số hợp lý có phương sai $e^4 - 1 = 53.6$. Kỳ vọng của bình phương của tích giữa trọng số và kiểm định bằng $e^{h^2}$ nhân với lực tại $2h$. Từ đó, sai số chuẩn thật với $h = 2$ là khoảng $0.023$. Các sai số này lớn gấp khoảng $6$ lần so với khi $h = 1$, và các ước lượng của chúng dao động nhiều. Trong trường hợp đó, mô phỏng ngay dưới giả thuyết đối thì tốt hơn.
:::

::: solution exr:cgla-lean
Theo chiều từ trái sang phải, ta dùng các tập mà trên đó $\lvert T_n \rvert > \varepsilon$. Theo chiều từ phải sang trái, ta dùng các hàm chỉ thị của các tập $A_n$.

```lean
open MeasureTheory Filter Topology

example {Ω : ℕ → Type*} [∀ n, MeasurableSpace (Ω n)] (P Q : ∀ n, Measure (Ω n)) :
    (∀ A : ∀ n, Set (Ω n), (∀ n, MeasurableSet (A n)) →
      Tendsto (fun n => P n (A n)) atTop (𝓝 0) →
      Tendsto (fun n => Q n (A n)) atTop (𝓝 0)) ↔
    (∀ T : ∀ n, Ω n → ℝ, (∀ n, Measurable (T n)) →
      (∀ ε > 0, Tendsto (fun n => P n {ω | ε < |T n ω|}) atTop (𝓝 0)) →
      ∀ ε > 0, Tendsto (fun n => Q n {ω | ε < |T n ω|}) atTop (𝓝 0)) := by
  constructor
  · intro hc T hT h ε hε
    exact hc _ (fun n => measurableSet_lt measurable_const (hT n).abs) (h ε hε)
  · intro hT A hA h
    -- the indicator of `A n` is larger than 1/2 on `A n` and nowhere else
    have key : ∀ n, {ω | (1 / 2 : ℝ) < |(A n).indicator (fun _ => (1 : ℝ)) ω|} = A n := by
      intro n
      ext ω
      by_cases hω : ω ∈ A n <;> norm_num [hω]
    have := hT (fun n => (A n).indicator fun _ => 1)
      (fun n => measurable_const.indicator (hA n)) ?_ (1 / 2) (by norm_num)
    · simpa only [key] using this
    · intro ε hε
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds h
        (fun _ => zero_le) (fun n => measure_mono fun ω hω => ?_)
      by_contra hn
      simp [hn, hε.not_gt] at hω
```
:::
