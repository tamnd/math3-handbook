---
title: "Martingale của bộ lọc Brown"
source: content/P6-stochastic-calculus/08-martingale-representation/03-mrep-martingales.md
source_hash: "28226fd0"
translator: agent
reviewed_by: ""
---

Một biến $F \in L^2(\mathcal{F}_T)$ và martingale $\mathbb{E}[F \mid \mathcal{F}_t]$ của nó mang cùng một thông tin, nên @thm:mrep-ito cũng là một khẳng định về các martingale.

::: theorem thm:mrep-martingale (Martingale là tích phân)
Cho $M$ là một martingale đối với $(\mathcal{F}_t)$ có quỹ đạo càdlàg, hoặc một martingale địa phương liên tục đối với $(\mathcal{F}_t)$. Khi đó $M_0$ là hằng số hầu chắc chắn, các quỹ đạo của $M$ liên tục, và tồn tại một quá trình $H$ đo được lũy tiến, thỏa mãn $\int_0^t H_s^2 \, ds < \infty$ với mọi $t$, hầu chắc chắn, sao cho
$$ M_t = M_0 + \int_0^t H_s \, dB_s \quad \text{với mọi } t \ge 0, \text{ hầu chắc chắn}. $$ {#eq:mrep-martingale}
Quá trình $H$ là duy nhất nếu không kể một tập có độ đo $0$ đối với $ds \otimes \mathbb{P}$. Nếu $M$ là một martingale có $\mathbb{E} M_t^2 < \infty$ với mọi $t$, thì $\mathbb{E} \int_0^t H_s^2 \, ds = \mathbb{E} (M_t - M_0)^2$.
:::

Đây là **định lý biểu diễn martingale**. Theo @thm:ctm-cadlag, mọi martingale đối với $(\mathcal{F}_t)$ có một bản sửa đổi càdlàg, nên mọi martingale của bộ lọc Brown có một bản sửa đổi liên tục.

::: proof
Biến $M_0$ là $\mathcal{F}_0$-đo được, nên nó là hằng số hầu chắc chắn theo @thm:mrep-ito.

Bước 1: martingale có $\mathbb{E} M_t^2 < \infty$ với mọi $t$. Với mỗi $n \ge 1$, @thm:mrep-ito cho $M_n = M_0 + \int_0^n H^n \, dB$, trong đó $H^n \in L^2(B^n)$, vì $\mathbb{E} M_n = M_0$. Cả hai vế là martingale theo $t \le n$, nên $M_t = \mathbb{E}[M_n \mid \mathcal{F}_t] = M_0 + \int_0^t H^n \, dB$ hầu chắc chắn với $t \le n$. Đẳng thức tương tự cho $n + 1$, xét tại $t = n$, là một biểu diễn thứ hai của $M_n$, nên $H^{n+1} = H^n$ trên $[0, n]$ nếu không kể một tập có độ đo không, theo tính duy nhất trong @thm:mrep-ito. Đặt $H = H^n$ trên $(n - 1, n]$. Khi đó $M_t = M_0 + (H \cdot B)_t$ hầu chắc chắn với mỗi $t$. Cả hai vế liên tục phải, và chúng bằng nhau đồng thời tại mọi $t$ hữu tỉ, nên bằng nhau với mọi $t$. Phép đẳng cự @eq:itoi-isometry cho $\mathbb{E} \int_0^t H^2 \, ds = \mathbb{E} (M_t - M_0)^2$.

Bước 2: martingale. Cho $M$ là một martingale càdlàg và $T > 0$. Đặt $F^k = \max(-k, \min(M_T, k))$ và $M^k_t = \mathbb{E}[F^k \mid \mathcal{F}_t]$. Theo @thm:ctm-cadlag và Bước 1, ta có thể lấy mỗi $M^k$ liên tục. Quá trình $\lvert M^k - M \rvert$ là một martingale dưới liên tục phải, và bất đẳng thức Doob (@prop:ctm-doob) cho, với $\lambda > 0$,
$$ \mathbb{P} \Big( \sup_{t \le T} \lvert M^k_t - M_t \rvert \ge \lambda \Big) \le \frac{\mathbb{E} \lvert F^k - M_T \rvert}{\lambda} , $$
và vế phải dần tới $0$ khi $k \to \infty$ theo hội tụ bị trội. Chọn $k_j$ sao cho xác suất này không vượt quá $2^{-j}$ khi $\lambda = 2^{-j}$. Theo bổ đề Borel-Cantelli, $\sup_{t \le T} \lvert M^{k_j}_t - M_t \rvert \to 0$ hầu chắc chắn. Giới hạn đều của các hàm liên tục là liên tục, nên các quỹ đạo của $M$ liên tục trên $[0, T]$, với mọi $T$. Khi đó $M$ là một martingale địa phương liên tục, và Bước 3 áp dụng được.

Bước 3: martingale địa phương liên tục. Cho $(T_n)$ là một dãy địa phương hóa của $M$, đặt $\tau_n = \inf \{ t : \lvert M_t - M_0 \rvert \ge n \}$ và $\sigma_n = T_n \wedge \tau_n$. Khi đó $\sigma_n \uparrow \infty$, và $N^n = M^{\sigma_n} - M_0$ là một martingale bị chặn bởi $n$. Theo Bước 1, $N^n = K^n \cdot B$, trong đó $\mathbb{E} \int_0^t (K^n)^2 \, ds < \infty$ với mọi $t$. Theo @prop:itoi-stopping, $(N^{n+1})^{\sigma_n} = (K^{n+1} \mathbf{1}_{[0, \sigma_n]}) \cdot B$, và đây chính là $N^n$. Vậy $K^{n+1} \mathbf{1}_{[0, \sigma_n]} = K^n$ theo tính duy nhất, và tương tự $K^n \mathbf{1}_{[0, \sigma_n]} = K^n$. Đặt $H = K^n$ trên $(\sigma_{n-1}, \sigma_n]$, với $\sigma_0 = 0$ và $H_0 = K^1_0$. Khi đó $H \mathbf{1}_{[0, \sigma_n]} = K^n$, nên $\int_0^t H^2 \, ds < \infty$ với mọi $t$, và tích phân của @eq:itoi-localization thỏa mãn $(H \cdot B)^{\sigma_n} = K^n \cdot B = M^{\sigma_n} - M_0$ với mọi $n$. Đây là @eq:mrep-martingale. Nếu $H'$ cũng là một hàm dưới dấu tích phân như vậy, thì $(H - H') \cdot B = 0$, và móc $\int_0^t (H_s - H'_s)^2 \, ds$ của nó bằng $0$ với mọi $t$.
:::

Với một hàm của $B_1$, dự đoán tốt nhất thường có dạng tường minh, và công thức Itô cho hàm dưới dấu tích phân.

::: example ex:mrep-digital (Dấu của $B_1$)
Cho $F = \mathbf{1}_{\{B_1 > 0\}}$. Với $t < 1$, viết $B_1 = B_t + W$ như trong Mục 8.1. Khi đó $M_t = \mathbb{E}[F \mid \mathcal{F}_t] = \mathbb{P}(W > -x)$ tại $x = B_t$, tức là
$$ M_t = \Phi \Big( \frac{B_t}{\sqrt{1 - t}} \Big) \qquad (0 \le t < 1) . $$
Hàm $u(t, x) = \Phi(x/\sqrt{1 - t})$ thỏa mãn @eq:itof-backward-heat trên $[0, 1) \times \mathbb{R}$: với $z = x/\sqrt{1 - t}$, $\partial_t u = z \varphi(z)/(2 (1 - t))$ và $\frac12 \partial_{xx} u = -z \varphi(z)/(2 (1 - t))$. Công thức Itô có biến thời gian (@cor:itof-time) trên $[0, t]$ cho
$$ M_t = \frac12 + \int_0^t H_s \, dB_s , \qquad H_s = \frac{1}{\sqrt{1 - s}} \, \varphi \Big( \frac{B_s}{\sqrt{1 - s}} \Big) . $$ {#eq:mrep-digital}
Khi $t \uparrow 1$, $M_t \to F$ hầu chắc chắn, vì $B_1 \ne 0$ hầu chắc chắn, và trong $L^2$, vì $0 \le M_t \le 1$. Theo hội tụ đơn điệu và phép đẳng cự, $\mathbb{E} \int_0^1 H_s^2 \, ds = \lim_t \mathbb{E} (M_t - \frac12)^2 = \mathbb{E} (F - \frac12)^2 = \frac14$. Vậy $H \in L^2(B^1)$, và vì $\int_0^t H \, dB \to \int_0^1 H \, dB$ trong $L^2$ theo phép đẳng cự, $F = \frac12 + \int_0^1 H \, dB$ là biểu diễn của @thm:mrep-ito. @fig:mrep-martingale vẽ $M$ trên sáu quỹ đạo.
:::

::: figure fig:mrep-martingale {fig=p6-mrep-martingale width=0.95 panels=2}
(a) Sáu quỹ đạo của $B$ từ hạt giống $81$; bốn quỹ đạo kết thúc phía trên $0$. (b) Martingale $\Phi(B_t/\sqrt{1 - t})$ trên mỗi quỹ đạo, đi từ $\frac12$ tới $1$ hoặc $0$ tùy theo dấu của $B_1$.
:::

Hàm dưới dấu tích phân chỉ lớn ở giai đoạn cuối và khi quỹ đạo ở gần $0$: tại $B_t = 0$ nó bằng $1/\sqrt{2 \pi (1 - t)}$, tức là $3.9894$ tại $t = 0.99$. Vì $\mathbb{E} e^{-B_t^2/(1 - t)} = \sqrt{(1 - t)/(1 + t)}$ nên
$$ \mathbb{E} H_t^2 = \frac{1}{2 \pi (1 - t)} \, \mathbb{E} e^{-B_t^2/(1 - t)} = \frac{1}{2 \pi \sqrt{1 - t^2}} , $$
và $\int_0^1 dt / (2 \pi \sqrt{1 - t^2}) = \frac14$, như đã tìm được ở trên. Với $200000$ giá trị của $B_t$ từ hạt giống $181$, gói cho $\mathbb{E} H_t^2 = 0.26539$ tại $t = 0.8$, so với $0.26526$ (@fig:mrep-digital).

::: figure fig:mrep-digital {fig=p6-mrep-digital width=0.95 panels=2}
(a) Hàm dưới dấu tích phân của @eq:mrep-digital như một hàm của $x = B_t$, với $t = 0.5$, $0.9$ và $0.99$: một bướu tại $0$ ngày càng cao và hẹp. (b) Trung bình bình phương $1/(2 \pi \sqrt{1 - t^2})$ của nó, tiến ra vô cực tại $t = 1$ nhưng có diện tích $\frac14$; phần tô màu, cắt tại $t = 0.995$, có diện tích $0.234$.
:::

::: check chk:mrep-martingales
1. Bước 2 của chứng minh dùng việc $M$ có quỹ đạo liên tục phải. Vì sao, và vì sao định lý vẫn nói được điều gì đó về một martingale chỉ được xác định sai khác một bản sửa đổi?
2. Tìm $H$ trong @eq:mrep-martingale với $M_t = B_t^2 - t$ và với $M_t = \exp(\theta B_t - \theta^2 t/2)$.
:::
