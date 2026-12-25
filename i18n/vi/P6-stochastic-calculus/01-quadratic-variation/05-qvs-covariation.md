---
title: Biến phân bậc hai chéo
source: content/P6-stochastic-calculus/01-quadratic-variation/05-qvs-covariation.md
source_hash: "83c0adc6"
translator: agent
reviewed_by: ""
---

Hai quá trình có thể chuyển động cùng chiều hoặc ngược chiều nhau. Tổng các tích của các số gia của chúng đo điều này, cũng như tổng các bình phương đo chuyển động của một quá trình. Vì $xy = \frac14 \big((x + y)^2 - (x - y)^2\big)$, các móc của $M + N$ và $M - N$ cho giới hạn.

::: definition def:qvs-covariation (Biến phân bậc hai chéo)
Cho $M$ và $N$ là các martingale địa phương liên tục. **Biến phân bậc hai chéo** (covariation) của chúng là quá trình
$$ \langle M, N \rangle = \tfrac14 \big( \langle M + N \rangle - \langle M - N \rangle \big) . $$ {#eq:qvs-polarization}
:::

::: proposition prop:qvs-covariation-properties (Các tính chất của biến phân bậc hai chéo)
Cho $M$ và $N$ là các martingale địa phương liên tục.

1. $\langle M, N \rangle$ là quá trình thích nghi liên tục duy nhất có biến phân hữu hạn, có giá trị $0$ tại thời điểm $0$, sao cho $MN - \langle M, N \rangle$ là một martingale địa phương liên tục. Nếu $M$ và $N$ là các martingale bị chặn, thì $MN - \langle M, N \rangle$ là một martingale.
2. Với mỗi $t$ và các phân hoạch $\pi_n$ của $[0, t]$ có đường kính dần tới $0$, các tổng $\sum_k (M_{t_k \wedge s} - M_{t_{k-1} \wedge s})(N_{t_k \wedge s} - N_{t_{k-1} \wedge s})$ dọc theo $\pi_n$ dần tới $\langle M, N \rangle_s$ theo xác suất, đều theo $s \le t$.
3. $\langle M, M \rangle = \langle M \rangle$, $\langle M, N \rangle = \langle N, M \rangle$, và $\langle M, N \rangle$ tuyến tính theo $M$ khi $N$ cố định.
:::

::: proof
Theo đẳng thức phân cực, $MN - \langle M, N \rangle = \frac14 \big( (M + N)^2 - \langle M + N \rangle \big) - \frac14 \big( (M - N)^2 - \langle M - N \rangle \big)$ là một hiệu của các martingale địa phương liên tục, hoặc của các martingale trong trường hợp bị chặn (@thm:qvs-bracket). Hiệu của hai quá trình tăng có biến phân hữu hạn. Nếu $A$ là một quá trình thứ hai có các tính chất trong phần 1, thì $A - \langle M, N \rangle$ là một martingale địa phương liên tục có biến phân hữu hạn với giá trị ban đầu $0$, nên nó bằng $0$ theo @thm:qvs-fv-constant. Phần 2 suy ra từ cùng đẳng thức ấy cho các số gia và @eq:qvs-bracket-limit cho $M + N$ và $M - N$. Với phần 3, tính đối xứng thấy ngay từ @eq:qvs-polarization, $\langle M, M \rangle = \frac14 \langle 2M \rangle = \langle M \rangle$ theo @exr:qvs-scaling, và tính tuyến tính suy ra từ phần 2, vì các tổng trong phần 2 tuyến tính theo $M$ và giới hạn theo xác suất là tuyến tính (@exr:qvs-polarization).
:::

Vậy $\langle M + N \rangle = \langle M \rangle + 2 \langle M, N \rangle + \langle N \rangle$, và móc có tính chất như một bình phương. Biến phân bậc hai chéo là một quá trình có biến phân hữu hạn, nên nó xác định, trên từng quỹ đạo, một độ đo có dấu $d\langle M, N \rangle$ trên mỗi đoạn $[0, t]$, như trong @sec:qvs-finite-variation. Ta viết $\lvert d\langle M, N \rangle \rvert$ cho độ đo $dV$ của quá trình biến phân $V$ của nó. Bất đẳng thức tiếp theo cho một cận của độ đo này theo hai móc, giống như bất đẳng thức Cauchy-Schwarz cho một cận của tích trong.

::: theorem thm:qvs-kunita-watanabe (Bất đẳng thức Kunita-Watanabe)
Cho $M$ và $N$ là các martingale địa phương liên tục, và cho $H$ và $K$ là các quá trình có các quỹ đạo là hàm Borel. Khi đó hầu chắc chắn, với mọi $t \le \infty$,
$$ \int_0^t \lvert H_s K_s \rvert \, \lvert d\langle M, N \rangle_s \rvert \le \Big( \int_0^t H_s^2 \, d\langle M \rangle_s \Big)^{1/2} \Big( \int_0^t K_s^2 \, d\langle N \rangle_s \Big)^{1/2} . $$ {#eq:qvs-kunita-watanabe}
:::

Đây là **bất đẳng thức Kunita-Watanabe**.

::: proof
Với một quá trình $X$, viết $X_{s, t} = X_t - X_s$. *Các khoảng.* Với mỗi $r$ hữu tỉ, $\langle M + rN \rangle = \langle M \rangle + 2r \langle M, N \rangle + r^2 \langle N \rangle$ là tăng. Vậy ngoài một tập có độ đo không, với mọi $r$ hữu tỉ và mọi $s < t$ hữu tỉ,
$$ \langle M \rangle_{s, t} + 2r \langle M, N \rangle_{s, t} + r^2 \langle N \rangle_{s, t} \ge 0 . $$
Do tính liên tục theo $r$, điều này đúng với mọi $r$ thực, nên biệt thức của tam thức bậc hai này theo $r$ không dương: $\lvert \langle M, N \rangle_{s, t} \rvert \le (\langle M \rangle_{s, t})^{1/2} (\langle N \rangle_{s, t})^{1/2}$. Do tính liên tục theo $s$ và $t$, điều này đúng với mọi $s < t$ thực. Cố định $\omega$ ngoài tập có độ đo không, và đặt $\mu = \lvert d\langle M, N \rangle \rvert$, $\alpha = d\langle M \rangle$ và $\beta = d\langle N \rangle$. Với một phân hoạch $s = u_0 < \cdots < u_m = t$, bất đẳng thức Cauchy-Schwarz cho các tổng cho
$$ \sum_i \lvert \langle M, N \rangle_{u_{i-1}, u_i} \rvert \le \sum_i \alpha((u_{i-1}, u_i])^{1/2} \beta((u_{i-1}, u_i])^{1/2} \le \alpha((s, t])^{1/2} \beta((s, t])^{1/2} . $$
Supremum trên các phân hoạch là $\mu((s, t])$, nên $\mu(I) \le \alpha(I)^{1/2} \beta(I)^{1/2}$ với mỗi khoảng $I = (s, t]$.

*Các tập Borel.* Với $\lambda > 0$, điều này cho $\mu(I) \le \rho(I)$, trong đó $\rho = \frac12 (\lambda \alpha + \lambda^{-1} \beta)$, vì $\sqrt{ab} \le \frac12 (\lambda a + \lambda^{-1} b)$. Cả hai vế đều cộng tính, nên $\mu(A) \le \rho(A)$ với mỗi hợp hữu hạn $A$ của các khoảng như vậy rời nhau. Độ đo $\rho$ là độ đo Lebesgue-Stieltjes của hàm tăng liên tục $\frac12 (\lambda \langle M \rangle + \lambda^{-1} \langle N \rangle)$, và nó hữu hạn trên các khoảng bị chặn. Vậy theo phần 3 của @thm:omeas-extension, $\rho$ là mở rộng của thu hẹp của nó trên đại số các hợp hữu hạn của các khoảng rời nhau $(a, b]$, và $\rho(E)$ là độ đo ngoài @eq:omeas-induced-outer dựng từ thu hẹp đó. Do đó, với một tập Borel $E \subseteq (0, \infty)$ và $\varepsilon > 0$, có các hợp như vậy $A_1, A_2, \ldots$ phủ $E$ với $\sum_j \rho(A_j) \le \rho(E) + \varepsilon$. Khi đó $\mu(E) \le \sum_j \mu(A_j) \le \rho(E) + \varepsilon$, nên $\mu(E) \le \frac12 (\lambda \alpha(E) + \lambda^{-1} \beta(E))$ với mọi $\lambda > 0$. Lấy cực tiểu theo $\lambda$ cho $\mu(E) \le \alpha(E)^{1/2} \beta(E)^{1/2}$; khi $\alpha(E) = 0$ hoặc $\beta(E) = 0$, cho $\lambda \to \infty$ hoặc $\lambda \to 0$.

*Các hàm.* Cho $h = \sum_i c_i \mathbf{1}_{E_i}$ và $k = \sum_i d_i \mathbf{1}_{E_i}$ với các tập Borel rời nhau $E_i \subseteq (0, t]$ và $c_i, d_i \ge 0$. Theo cận cho các tập hợp và bất đẳng thức Cauchy-Schwarz,
$$ \int hk \, d\mu = \sum_i c_i d_i \, \mu(E_i) \le \sum_i c_i \alpha(E_i)^{1/2} \, d_i \beta(E_i)^{1/2} \le \Big( \int h^2 \, d\alpha \Big)^{1/2} \Big( \int k^2 \, d\beta \Big)^{1/2} . $$
Hai hàm đơn giản luôn có thể viết trên cùng một họ các tập rời nhau. Chọn các hàm đơn giản $0 \le h_n \uparrow \lvert H(\omega) \rvert$ và $0 \le k_n \uparrow \lvert K(\omega) \rvert$ trên $(0, t]$. Theo định lý hội tụ đơn điệu, ba tích phân hội tụ, và điều này chứng minh @eq:qvs-kunita-watanabe với $t$ hữu hạn; điểm $0$ có độ đo $0$ đối với cả ba độ đo. Với $t = \infty$, cho $t \to \infty$.
:::

Với $H = K = 1$, bất đẳng thức nói rằng biến phân của $\langle M, N \rangle$ trên $[0, t]$ không vượt quá $(\langle M \rangle_t \langle N \rangle_t)^{1/2}$.

::: example ex:qvs-correlated (Các chuyển động Brown tương quan)
Cho $B^1$ và $B^2$ là các chuyển động Brown độc lập đối với bộ lọc: $(B^1, B^2)$ là một chuyển động Brown trong $\mathbb{R}^2$, và $(B^1_t - B^1_s, B^2_t - B^2_s)$ độc lập với $\mathcal{F}_s$ khi $s < t$. Khi đó $\langle B^1, B^2 \rangle = 0$ (@exr:qvs-independent). Với $-1 \le \rho \le 1$, quá trình $W = \rho B^1 + \sqrt{1 - \rho^2} \, B^2$ có các số gia Gauss độc lập với phương sai $(\rho^2 + 1 - \rho^2)(t - s) = t - s$, nên nó là một chuyển động Brown, và theo tính tuyến tính
$$ \langle W, B^1 \rangle_t = \rho \langle B^1 \rangle_t + \sqrt{1 - \rho^2} \, \langle B^2, B^1 \rangle_t = \rho t . $$
Vậy biến phân bậc hai chéo của hai chuyển động Brown có thể là $\rho t$ bất kỳ với $\lvert \rho \rvert \le 1$, và bất đẳng thức Kunita-Watanabe với $H = K = 1$ nói rằng $\lvert \rho \rvert t \le t$. @exr:qvs-correlated yêu cầu trình bày các chi tiết.
:::

@fig:qvs-covariation cho thấy trường hợp $\rho = 0.6$.

::: figure fig:qvs-covariation {fig=p6-qvs-covariation width=0.95 panels=2}
(a) Hai quỹ đạo Brown $B^1$ và $W = 0.6 B^1 + 0.8 B^2$ trên $[0, 1]$, có xu hướng chuyển động cùng chiều. (b) Tổng các tích của các số gia của chúng dọc theo phân hoạch thành $1000$ đoạn bằng nhau, xét như một hàm của $s$, và biến phân bậc hai chéo $0.6 s$ (nét đứt).
:::

::: check chk:qvs-covariation
1. Hãy tìm $\langle B, 3B + 2 \rangle_t$ với một chuyển động Brown $B$.
2. Nếu $\langle M \rangle_1 = 4$ và $\langle N \rangle_1 = 9$, thì $\lvert \langle M, N \rangle_1 \rvert$ có thể lớn đến mức nào?
:::
