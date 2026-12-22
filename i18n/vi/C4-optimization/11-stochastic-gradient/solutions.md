---
title: "Lời giải"
source: content/C4-optimization/11-stochastic-gradient/solutions.md
source_hash: "142a437d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sgd-finite-sums
Trung bình là $\bar a = 2$ và $\sigma^2 = \frac13 (4 + 1 + 9) = \frac{14}{3}$. Tại $x = 1$ các gradient ngẫu nhiên $x - a_i$ là $1$, $0$ và $-4$. Trung bình của chúng là $-1 = x - \bar a = \nabla f(1)$, đúng như @prop:sgd-unbiased khẳng định. Trung bình các bình phương của chúng là $\frac{17}{3}$, và $\frac{17}{3} - (-1)^2 = \frac{14}{3}$, đúng như @eq:sgd-variance-shortcut khẳng định. Tại $x = \bar a = 2$ các gradient là $2$, $1$ và $-3$, với trung bình $0$. Số hạng với $a_i = 5$ kéo mạnh nhất, về phía $5$.
:::

::: answer chk:sgd-logistic
Lề là $m = y \langle a, x \rangle = -1$, và mất mát là $\log(1 + e) = 1.3133$. Theo @eq:sgd-logistic-gradient gradient là $-y\, a/(1 + e^{-1}) = 0.7311\, a = (0.7311, 1.4621)$. Một bước $-t \nabla f_1(x)$ làm thay đổi lề một lượng $-t y \langle a, \nabla f_1(x) \rangle = 0.7311\, t \lVert a \rVert^2 = 3.655\, t > 0$, nên nó làm tăng lề, về phía nhãn đúng.
:::

::: answer chk:sgd-method
Với $\alpha_k = 1/(k + 1)$: $x_1 = 5$, $x_2 = \frac12 (5 + 0) = 2.5$ và $x_3 = \frac13 (2 \cdot 2.5 + 5) = 3.3333$, là trung bình của $5, 0, 5$. Với $\alpha = \frac12$: $x_1 = 7.5$, $x_2 = 3.75$ và $x_3 = 4.375$. Các bước giảm dần kết thúc gần $\bar a$ hơn, ở khoảng cách $1.33$ so với $2.38$. Mức nền là $F = \frac12 \cdot \frac{14}{3} / \frac32 = \frac{14}{9} = 1.556$.
:::

::: answer chk:sgd-rates
Cận $RG/\sqrt{K} = 10/\sqrt{K}$ bằng $0.01$ với $K = 10^6$ bước, với bước $\alpha = R/(G\sqrt{K}) = 10^{-4}$. Với $k_0 = 1$, @eq:sgd-strong-rate cho $G^2/(\mu^2 k) = 100/k$, không vượt quá $0.01$ khi $k \ge 10^4$. Bước $\alpha = 1/(2\mu)$ làm cho $1 - 2\alpha\mu = 0$, nên @eq:sgd-constant-step cho $\mathbb{E} \lVert x_k - x^* \rVert^2 \le \alpha G^2/(2\mu) = G^2/(4\mu^2) = 25$ với mọi $k \ge 1$. Điểm xuất phát bị quên sau một bước, nhưng mức nền cao.
:::

::: answer chk:sgd-minibatch
Khi lấy mẫu có hoàn lại, phương sai là $\sigma^2/b = 1$. Khi lấy mẫu không hoàn lại, nó là $1 \cdot \frac{5 - 2}{5 - 1} = 0.75$, và với $b = 5$ nó bằng $0$, vì lô là toàn bộ tổng. Với $b = n = 1000$ chỉ có một bước, nên $q = (1 - 0.1)^2 = 0.81$. Phần nhiễu là $\frac{0.1 \sigma^2}{1000 \cdot 1.9} \cdot 0.19 = 10^{-5} \sigma^2$, nên sai số là sai số của một bước của phương pháp hạ gradient, $0.81 \cdot 9.2187 = 7.467$ trong @fig:sgd-minibatch.
:::

::: answer chk:sgd-svrg
Ở đây $\mu \eta (1 - 2L\eta) m = 0.01 \cdot 0.1 \cdot 0.8 \cdot 5000 = 4$ và $2L\eta/(1 - 2L\eta) = 0.2/0.8$, nên $\rho = \frac14 + \frac14 = \frac12$. Vì $2^{-20} = 9.5 \cdot 10^{-7}$, SVRG cần $20$ epoch, mỗi epoch $n + 2m = 1.1 \cdot 10^5$ gradient, tức là $2.2 \cdot 10^6$ gradient của các số hạng. Phương pháp hạ gradient cần $(0.99)^k \le 10^{-6}$, tức là $k \ge 1375$ bước, mỗi bước $10^5$ gradient, hay $1.4 \cdot 10^8$ gradient của các số hạng: nhiều hơn khoảng $60$ lần.
:::

::: answer chk:sgd-adaptive
Với AdaGrad, $G_{0,j} = g_{0,j}^2$, nên bước là $-\eta\, g_{0,j}/\lvert g_{0,j} \rvert = -\eta \operatorname{sign}(g_{0,j})$. Với Adam, $m_{1,j} = (1 - \beta_1) g_{1,j}$ và $v_{1,j} = (1 - \beta_2) g_{1,j}^2$, nên các số sau hiệu chỉnh là $g_{1,j}$ và $g_{1,j}^2$. Bước là $-\alpha\, g_{1,j}/\lvert g_{1,j} \rvert = -\alpha \operatorname{sign}(g_{1,j})$. Trong cả hai phương pháp, bước đầu tiên có cùng độ dài ở mọi tọa độ, bất kể thang đo của gradient.
:::

## Bài tập

::: solution exr:sgd-mean-step
Bước cho điểm $4 - \frac12 (4 - a_i)$, tức là $2$, $2.5$ và $4.5$ với $a_i = 0, 1, 5$. Trung bình của chúng là $3$, và bước của phương pháp hạ gradient cho $4 - \frac12 (4 - \bar a) = 3$. Các độ lệch so với $3$ là $-1$, $-0.5$ và $1.5$, nên phương sai là $\frac13 (1 + 0.25 + 2.25) = \frac76$. Giá trị này bằng $\alpha^2 \sigma^2 = \frac14 \cdot \frac{14}{3}$.
:::

::: solution exr:sgd-row-unbiased
Tại $x = 0$ các phần dư $\langle a_i, x \rangle - b_i$ là $-1$, $-1$ và $-3$, nên các gradient ngẫu nhiên là $(-1, 0)$, $(0, -1)$ và $(-3, -3)$, với trung bình $(-\frac43, -\frac43)$. Ngoài ra $\nabla f(0) = -A^{\mathsf T} b/3 = -\frac13 (4, 4)$, khớp với kết quả trên. Hệ phương trình chuẩn $A^{\mathsf T} A x = A^{\mathsf T} b$ là $2x_1 + x_2 = 4$ và $x_1 + 2x_2 = 4$, nên $x^* = (\frac43, \frac43)$. Tại đó các phần dư là $\frac13$, $\frac13$ và $-\frac13$, các gradient của các số hạng là $(\frac13, 0)$, $(0, \frac13)$ và $(-\frac13, -\frac13)$ với trung bình $0$, và $\sigma^2(x^*) = \frac13 (\frac19 + \frac19 + \frac29) = \frac{4}{27}$. Nó khác $0$, vì không có $x$ nào thỏa mãn đồng thời ba phương trình $x_1 = 1$, $x_2 = 1$ và $x_1 + x_2 = 3$.
:::

::: solution exr:sgd-robbins-monro-steps
Các bước $1/(k + 1)$ thỏa mãn cả hai điều kiện. Các bước $1/\sqrt{k + 1}$ không thỏa mãn điều kiện thứ hai, vì $\sum 1/(k + 1) = \infty$. Các bước $(k + 1)^{-0.6}$ thỏa mãn cả hai, vì số mũ $0.6 \le 1$ cho một tổng phân kỳ và $1.2 > 1$ cho một tổng hội tụ. Các bước $1/\big((k + 1) \log(k + 2)\big)$ thỏa mãn cả hai: tổng phân kỳ như $\log \log k$, khi so sánh với $\int dx/(x \log x)$, và các bình phương không vượt quá $1/\big((k + 1)^2 (\log 2)^2\big)$. Hằng số $0.01$ không thỏa mãn điều kiện thứ hai, và $1/(k + 1)^2$ không thỏa mãn điều kiện thứ nhất.
:::

::: solution exr:sgd-running-means
1. Bước $\alpha_0 = 1$ cho $x_1 = a_{i_0}$, với $w_0 = 1$. Nếu khẳng định đúng với $k$, thì $x_{k+1} = \frac{k}{k+2} x_k + \frac{2}{k+2} a_{i_k}$. Các trọng số cũ trở thành $\frac{k}{k+2} \cdot \frac{2(j + 1)}{k(k + 1)} = \frac{2(j + 1)}{(k + 1)(k + 2)}$, và trọng số mới $\frac{2}{k+2}$ chính là công thức này với $j = k$. Tổng các trọng số là $\frac{2}{k(k + 1)} \cdot \frac{k(k + 1)}{2} = 1$.
2. Các số được rút độc lập với phương sai $\sigma^2$, nên phương sai của $x_k$ là $\sigma^2 \sum_j w_j^2 = \frac{4 \sigma^2}{k^2 (k + 1)^2} \cdot \frac{k(k + 1)(2k + 1)}{6} = \frac{2(2k + 1)}{3k(k + 1)} \sigma^2$. Tỉ số của nó với $\sigma^2/k$ là $\frac{2(2k + 1)}{3(k + 1)}$, bằng $1$ khi $k = 1$ và tiến tới $\frac43$. Vậy các bước này kém hơn một chút trên ví dụ trung bình.
3. Trên ví dụ trung bình mọi số đều tốt như nhau, và các trọng số bằng nhau là tốt nhất. Trên một bài toán tổng quát, các điểm lặp ban đầu ở xa $x^*$, và sai số của chúng không có trung bình $0$. Các trọng số tăng theo $j$ quên chúng nhanh hơn.
:::

::: solution exr:sgd-minibatch-small
Tại $x = \bar a = 2$ các gradient của các số hạng là $2$, $1$ và $-3$, và $\nabla f(2) = 0$. Khi lấy mẫu có hoàn lại có $9$ lô có thứ tự. Các lô $(1, 1)$, $(2, 2)$ và $(3, 3)$ cho $2$, $1$ và $-3$, còn mỗi cặp khác xuất hiện hai lần và cho $1.5$, $-0.5$ hoặc $-1$. Trung bình bình phương là $\frac19 (4 + 1 + 9 + 2 \cdot 2.25 + 2 \cdot 0.25 + 2 \cdot 1) = \frac{21}{9} = \frac73$, bằng $\sigma^2/2$. Khi lấy mẫu không hoàn lại có $6$ lô có thứ tự, hai lô cho mỗi cặp, với các gradient $1.5$, $-0.5$ và $-1$. Trung bình bình phương là $\frac13 (2.25 + 0.25 + 1) = \frac76$, bằng $\frac{\sigma^2}{2} \cdot \frac{3 - 2}{3 - 1}$, đúng như @eq:sgd-minibatch-without khẳng định.
:::

::: solution exr:sgd-logistic
1. Theo @eq:sgd-logistic-gradient, $\nabla f_i(x) = -\frac{y_i}{1 + e^{m_i}} a_i + \lambda x$, và $0 < 1/(1 + e^{m_i}) < 1$.
2. Với $m_i = y_i \langle a_i, w \rangle > 0$, $f(tw) = \frac1n \sum_i \log(1 + e^{-t m_i}) \to 0$ khi $t \to \infty$. Mọi số hạng đều dương, nên $f(x) > 0$ với mọi $x$. Cận dưới đúng $0$ không đạt được, và $f$ không có điểm cực tiểu.
3. Mọi mất mát đều bằng $\log 2$ tại $x = 0$, nên $f(x^*) \le f(0) = \log 2$. Các mất mát không âm, nên $f(x^*) \ge \frac{\lambda}{2} \lVert x^* \rVert^2$. Kết hợp lại, $\lVert x^* \rVert^2 \le 2 \log 2 / \lambda$. Với $\lambda = 10^{-3}$ cận này là $1386$, nên $\lVert x^* \rVert \le 37.2$. Giá trị thực $9.91$ nhỏ hơn khoảng bốn lần.
:::

::: solution exr:sgd-floor
1. Lấy lôgarit: $k = \log(e_0/F) / \big( -2 \log(1 - \alpha) \big)$. Với $\alpha$ nhỏ, $-\log(1 - \alpha) \approx \alpha$, và $k \approx \frac{1}{2\alpha} \log(e_0/F)$.
2. Các mức nền là $F = 0.0173028$, $0.00165203$ và $0.000164459$, và công thức cho $k = 29.8$, $429.2$ và $5464.3$.
3. Các tỉ số là $429.2/29.8 = 14.4$ và $5464.3/429.2 = 12.7$. Thừa số $1/(2\alpha)$ cho $10$, và lôgarit tăng thêm $\log 10 = 2.3$ vì mức nền thấp hơn.
:::

::: solution exr:sgd-svrg-unbiased
Chỉ số phân phối đều, nên $\mathbb{E}\, \nabla f_i(x) = \nabla f(x)$ và $\mathbb{E}\, \nabla f_i(\tilde x) = \nabla f(\tilde x)$ theo @prop:sgd-unbiased, và $\mathbb{E}\, v = \nabla f(x) - \nabla f(\tilde x) + \nabla f(\tilde x)$. Trên ví dụ trung bình, $v = (x - a_i) - (\tilde x - a_i) + (\tilde x - \bar a) = x - \bar a = \nabla f(x)$ với mọi $i$. Vậy mỗi bước trong là một bước của phương pháp hạ gradient, với chi phí hai gradient của các số hạng. Với bình phương tối thiểu, $\nabla f_i(x) = a_i (\langle a_i, x \rangle - b_i)$, nên $\nabla f_i(x) - \nabla f_i(\tilde x) = a_i a_i^{\mathsf T} (x - \tilde x)$, và $\nabla f(x) - \nabla f(\tilde x) = H(x - \tilde x)$. Trừ biểu thức thứ hai khỏi $v - \nabla f(\tilde x)$. Nhiễu tuyến tính theo $x - \tilde x$ và triệt tiêu tại điểm chụp.
:::

::: solution exr:sgd-fragile-steps
1. Ở đây $\alpha_k \le \theta < 1$, và chứng minh của @prop:sgd-mean-example cho $\mathbb{E}\, d_{k+1}^2 = (1 - \alpha_k)^2 \mathbb{E}\, d_k^2 + \alpha_k^2 \sigma^2 \ge (1 - \alpha_k)^2 \mathbb{E}\, d_k^2$. Quy nạp cho khẳng định.
2. Với $u = \theta/(j + 1) \le \theta < \frac12$, $\sum_{j=0}^{k-1} \log\big( 1 - \frac{\theta}{j + 1} \big) \ge -\theta \sum_{j=1}^k \frac1j - \theta^2 \sum_{j=1}^k \frac{1}{j^2} \ge -\theta (1 + \log k) - \frac{\theta^2 \pi^2}{6}$. Nhân đôi rồi lấy hàm mũ: tích các bình phương ít nhất là $c\, k^{-2\theta}$ với $c = e^{-2\theta - \theta^2 \pi^2/3}$.
3. Với $\theta = 0.1$ phần đến từ điểm xuất phát giảm như $k^{-0.2}$, nên để giảm nó $100$ lần cần khoảng $k = 100^5 = 10^{10}$ bước. Với $\theta = 1$, bước $\alpha_0 = 1$ quên điểm xuất phát ngay lập tức, và sai số là $\sigma^2/k$.
:::

::: solution exr:sgd-convex-rate-proof
Lấy tổng @eq:sgd-one-step theo $k = 0, \dots, K - 1$ với $\alpha_k = \alpha$. Các khoảng cách triệt tiêu trong tổng:
$$ \mathbb{E} \lVert x_K - x^* \rVert^2 \le \lVert x_0 - x^* \rVert^2 - 2\alpha \sum_{k=0}^{K-1} \big( \mathbb{E} f(x_k) - f^* \big) + K \alpha^2 G^2 . $$
Vế trái không âm và $\lVert x_0 - x^* \rVert \le R$, nên $\frac1K \sum_k (\mathbb{E} f(x_k) - f^*) \le \frac{R^2}{2\alpha K} + \frac{\alpha G^2}{2}$. Với $\alpha = R/(G\sqrt{K})$ cả hai số hạng bằng $RG/(2\sqrt{K})$. Hàm $f$ lồi, nên bất đẳng thức Jensen @eq:cvxf-jensen cho $f(\bar x_K) \le \frac1K \sum_k f(x_k)$ với mỗi lần chạy. Lấy trung bình trên các lần chạy rồi trừ đi $f^*$.
:::

::: solution exr:sgd-strong-rate-proof
Đặt $E_k = \mathbb{E} \lVert x_k - x^* \rVert^2$ và $t = k + k_0 \ge 1$. Với $\alpha_k = 1/(\mu t)$, @eq:sgd-one-step-strong trở thành $E_{k+1} \le (1 - 2/t) E_k + G^2/(\mu^2 t^2)$. Ta chứng minh $E_{k+1} \le C/t$ với mỗi $k \ge 0$, đó chính là @eq:sgd-strong-rate cho $k + 1$.

Nếu $t < 2$, thì $k = 0$ và $1 - 2/t < 0$, nên $E_1 \le G^2/(\mu^2 t^2) \le G^2/(\mu^2 t) \le C/t$, vì $t \ge 1$. Nếu $t \ge 2$, thì $E_k \le C/(t - 1)$: với $k = 0$ điều này là $(k_0 - 1) E_0 \le C$, và với $k \ge 1$ nó là khẳng định cho $k - 1$. Vì $1 - 2/t \ge 0$ và $G^2/\mu^2 \le C$,
$$ E_{k+1} \le \frac{(t - 2) C}{t (t - 1)} + \frac{C}{t^2} = \frac{C}{t} \Big( \frac{t - 2}{t - 1} + \frac1t \Big) \le \frac{C}{t} , $$
vì $\frac1t \le \frac{1}{t - 1}$. Quy nạp theo $k$ hoàn thành chứng minh. Với $k_0 = 1$, $C = G^2/\mu^2$. Nếu $f$ là L-trơn, @eq:cvxf-descent tại $x^*$ với $\nabla f(x^*) = 0$ cho $f(x_k) - f^* \le \frac{L}{2} \lVert x_k - x^* \rVert^2$ với mỗi lần chạy. Lấy trung bình.
:::

::: solution exr:sgd-constant-step-proof
Đặt $E_k = \mathbb{E} \lVert x_k - x^* \rVert^2$, $q = 1 - 2\alpha\mu$ và $F = \alpha G^2/(2\mu)$. Khi đó $qF + \alpha^2 G^2 = F - \alpha^2 G^2 + \alpha^2 G^2 = F$. Trừ đẳng thức này khỏi @eq:sgd-one-step-strong: $E_{k+1} - F \le q (E_k - F)$. Bước thỏa mãn $0 < \alpha \le 1/(2\mu)$, nên $0 \le q < 1$, và phép nhân với $q$ giữ nguyên chiều bất đẳng thức. Quy nạp cho $E_k - F \le q^k (E_0 - F) \le q^k E_0$, chính là @eq:sgd-constant-step.
:::

::: solution exr:sgd-svrg-rate-proof
Cố định một epoch với điểm chụp $\tilde x$, và cho $\mathbb{E}$ là trung bình trên các chỉ số trong của epoch đó. Bước trong cho
$$ \lVert x_{t+1} - x^* \rVert^2 = \lVert x_t - x^* \rVert^2 - 2\eta \langle v_t, x_t - x^* \rangle + \eta^2 \lVert v_t \rVert^2 . $$
Điểm $x_t$ chỉ phụ thuộc vào các chỉ số trước đó. Lấy tổng theo chỉ số cuối trước, như trong @eq:sgd-last-index: theo @prop:sgd-svrg-variance số hạng ở giữa có trung bình $-2\eta\, \mathbb{E} \langle \nabla f(x_t), x_t - x^* \rangle$, và số hạng cuối không vượt quá $4L\eta^2 \big( \mathbb{E} f(x_t) - f^* + f(\tilde x) - f^* \big)$. Tính lồi cho $\langle \nabla f(x_t), x_t - x^* \rangle \ge f(x_t) - f^*$. Vậy
$$ \mathbb{E} \lVert x_{t+1} - x^* \rVert^2 \le \mathbb{E} \lVert x_t - x^* \rVert^2 - 2\eta (1 - 2L\eta) \big( \mathbb{E} f(x_t) - f^* \big) + 4L\eta^2 \big( f(\tilde x) - f^* \big) . $$
Lấy tổng theo $t = 0, \dots, m - 1$, với $x_0 = \tilde x$, và bỏ đi $\mathbb{E} \lVert x_m - x^* \rVert^2 \ge 0$:
$$ 2\eta (1 - 2L\eta) \sum_{t=0}^{m-1} \big( \mathbb{E} f(x_t) - f^* \big) \le \lVert \tilde x - x^* \rVert^2 + 4Lm\eta^2 \big( f(\tilde x) - f^* \big) . $$
Điểm chụp mới $\tilde x^+$ là $x_t$ với một $t$ chọn ngẫu nhiên đều, nên tổng ở vế trái là $m\, (\mathbb{E} f(\tilde x^+) - f^*)$. Theo @eq:cvxf-strong-lower tại $x^*$, nơi $\nabla f(x^*) = 0$, $\lVert \tilde x - x^* \rVert^2 \le \frac{2}{\mu} (f(\tilde x) - f^*)$. Bước thỏa mãn $1 - 2L\eta > 0$, và chia cho $2\eta (1 - 2L\eta) m$ ta được $\mathbb{E} f(\tilde x^+) - f^* \le \rho\, (f(\tilde x) - f^*)$. Lấy trung bình trên các epoch trước đó và dùng quy nạp theo $s$.
:::

::: solution exr:sgd-robbins-monro-paper
1. SGD trên ví dụ trung bình đặt $x_{k+1} = x_k + \alpha_k \big( 0 - (x_k - a_{i_k}) \big)$, và phép đo $y_k = x_k - a_{i_k}$ có trung bình $x_k - \bar a = M(x_k)$. Nghiệm của $M(x) = 0$ là $\bar a$.
2. Chứng minh của @prop:sgd-mean-example cho $u_{k+1} = (1 - \alpha_k)^2 u_k + \alpha_k^2 \sigma^2$, và $(1 - \alpha_k)^2 \le 1 - \alpha_k$ khi $0 \le \alpha_k \le 1$. Cho $\varepsilon > 0$, và chọn $K$ sao cho $\sigma^2 \sum_{k \ge K} \alpha_k^2 < \varepsilon$. Với $k > K$, khai triển bất đẳng thức cho $u_k \le u_K \prod_{j=K}^{k-1} (1 - \alpha_j) + \varepsilon$, vì mọi thừa số đều không vượt quá $1$. Tích này không vượt quá $\exp\big( -\sum_{j=K}^{k-1} \alpha_j \big)$, đại lượng tiến tới $0$. Vậy $\limsup u_k \le \varepsilon$ với mọi $\varepsilon > 0$, và $u_k \to 0$.
3. Bỏ số hạng nhiễu: $u_k \ge e_0 \prod_{j<k} (1 - \alpha_j)^2$. Mọi thừa số đều dương, và $\alpha_j \to 0$, nên $\log(1 - \alpha_j) \ge -2\alpha_j$ khi $\alpha_j \le \frac12$. Vì $\sum \alpha_j < \infty$, tích có giới hạn dương, và $u_k$ luôn lớn hơn một số dương.
:::

::: solution exr:sgd-polyak-paper
1. Đặt $d_j = x_j - \bar a$. Bước cho $d_{j+1} = (1 - \alpha) d_j + \alpha z_j$, và quy nạp theo $j$ cho công thức.
2. Lấy tổng theo $j = 1, \dots, k$ rồi chia cho $k$. Nhiễu $z_s$ đi vào các số hạng với $j \ge s + 1$, với tổng trọng số $\alpha \sum_{r=0}^{k-s-1} (1 - \alpha)^r = 1 - (1 - \alpha)^{k-s}$.
3. Các số $z_s$ độc lập với trung bình $0$ và phương sai $\sigma^2$, và $d_0$ cố định. Vậy các số hạng chéo có trung bình $0$, và
$$ \mathbb{E}(\bar x_k - \bar a)^2 = \Big( \frac{(1 - \alpha)(1 - (1 - \alpha)^k)}{\alpha k} d_0 \Big)^2 + \frac{\sigma^2}{k^2} \sum_{r=1}^{k} \big( 1 - (1 - \alpha)^r \big)^2 . $$
Số hạng thứ nhất không vượt quá số hạng thứ nhất của cận, và mỗi bình phương trong tổng không vượt quá $1$. Tổng ít nhất là $k - 2 \sum_r (1 - \alpha)^r \ge k - 2/\alpha$, nên phần nhiễu nằm giữa $\frac{\sigma^2}{k} - \frac{2\sigma^2}{\alpha k^2}$ và $\frac{\sigma^2}{k}$, và cả hai cận đều là $\frac{\sigma^2}{k} + O(1/k^2)$. Điểm lặp cuối cùng ở gần mức nền $F = \alpha\sigma^2/(2 - \alpha)$, nhưng trung bình có sai số $\sigma^2/k$ của trung bình mẫu, cũng là sai số của các bước $1/(k + 1)$. Trung bình đạt được sai số đó mà không cần bước giảm dần.
:::

::: solution exr:sgd-compute-passes
Bài toán có $L = 0.0844376$, $L_{\max} = 0.584083$ và $f^* = 0.2883285$. Phương pháp hạ gradient đạt $10^{-4}$ sau $86$ lượt và $10^{-8}$ sau $221$ lượt. SVRG, với các epoch dài năm lượt, đạt $10^{-4}$ sau $15$ lượt và $10^{-8}$ sau $25$ lượt. SGD với bước $0.1$ không đạt $10^{-4}$ trong $50$ lượt: sau lượt $10$ khoảng cách giá trị của nó nằm giữa $2.79 \cdot 10^{-4}$ và $3.61 \cdot 10^{-3}$. Bước $0.01$ đạt $10^{-4}$ lần đầu ở lượt $25$, và sau lượt $10$ khoảng cách giá trị của nó nằm giữa $3.13 \cdot 10^{-5}$ và $4.09 \cdot 10^{-4}$ (`TestPassesExercise`). Với $n = 1000$ các con số là $87$ và $222$ cho phương pháp hạ gradient, và $15$ và $40$ cho SVRG. Số lượt của phương pháp hạ gradient phụ thuộc vào $L/\mu$ chứ không phụ thuộc vào $n$. SVRG cần ít hơn một chút, vì mỗi epoch có nhiều bước trong hơn. Mức nền của SGD phụ thuộc vào bước của nó và vào $\sigma^2$, không phụ thuộc vào $n$, và một lượt thực hiện $n$ bước, nên mức nền đạt được sau ít lượt hơn khi $n$ lớn hơn.
:::

::: solution exr:sgd-compute-floor
Các trung bình theo thời gian và các mức nền $F = \alpha\sigma^2/(2 - \alpha)$ với $\sigma^2 = 0.328754$ là (`TestFloorExercise`):

| $\alpha$ | trung bình theo thời gian | $F$ |
| --- | --- | --- |
| $0.2$ | $0.036295$ | $0.036528$ |
| $0.1$ | $0.017152$ | $0.017303$ |
| $0.05$ | $0.0083213$ | $0.0084296$ |
| $0.02$ | $0.0032519$ | $0.0033207$ |
| $0.01$ | $0.0016048$ | $0.0016520$ |

Chúng khớp nhau với sai lệch dưới $3\%$. Sau khoảng $1/(2\alpha)$ bước, điểm lặp quên trạng thái của nó, nên sai số của điểm xuất phát đã biến mất trước $k = 20000$, và các bước từ $20000$ đến $200000$ chứa khoảng $180000 \cdot 2\alpha$ đoạn gần như độc lập. Trung bình của chúng hành xử như trung bình của các mẫu độc lập, như trong luật số lớn. Sai số của ước lượng tăng khi $\alpha$ giảm, vì có ít đoạn độc lập hơn.
:::

::: solution exr:sgd-lean-mean
`Finset.mul_sum` phát biểu $a \sum_i f(i) = \sum_i a f(i)$, chính là mục tiêu cần chứng minh.

```lean
import Mathlib

theorem sgd_mean_sum (n : ℕ) (g : Fin n → ℝ) :
    (1 / (n : ℝ)) * ∑ i, g i = ∑ i, (1 / (n : ℝ)) * g i := by
  rw [Finset.mul_sum]
```
:::
