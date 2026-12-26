---
title: Các bất đẳng thức của Burkholder, Davis và Gundy
source: content/P6-stochastic-calculus/04-levy-bdg/05-bdg-inequalities.md
source_hash: "8767e40f"
translator: agent
reviewed_by: ""
---

Theo @thm:bdg-dds, một martingale địa phương liên tục là một chuyển động Brown đọc theo đồng hồ $\langle M \rangle$. Một chuyển động Brown chạy trong khoảng thời gian $s$ có cực đại cỡ $\sqrt{s}$, nên ta chờ đợi $M^*_\tau = \sup_{t \le \tau} \lvert M_t \rvert$ có cỡ $\langle M \rangle_\tau^{1/2}$. Đồng hồ này là ngẫu nhiên và không nhất thiết độc lập với $W$, nên đây chưa phải là một chứng minh. @thm:bdg-bdg dưới đây làm cho phép so sánh này trở nên chính xác với mọi mômen, sai khác các hằng số, và với $p = 2$ nó là @eq:bdg-two. Chứng minh của nó dựa trên hai bất đẳng thức giữa phân phối của $X = M^*_\infty$ và phân phối của $Y = \langle M \rangle_\infty^{1/2}$: nếu một trong hai đại lượng này lớn trong khi đại lượng kia nhỏ, thì martingale đã làm một điều khó xảy ra.

::: lemma lem:bdg-good-lambda (Các bất đẳng thức λ tốt)
Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$, và đặt $X = M^*_\infty$ và $Y = \langle M \rangle_\infty^{1/2}$. Với $\beta > 1$, $\delta > 0$ và $\lambda > 0$,
$$ \mathbb{P}(X > \beta \lambda, \, Y < \delta \lambda) \le \frac{\delta^2}{(\beta - 1)^2} \, \mathbb{P}(X \ge \lambda) , \qquad \mathbb{P}(Y > \beta \lambda, \, X < \delta \lambda) \le \frac{4 \delta^2}{\beta^2 - 1} \, \mathbb{P}(Y \ge \lambda) . $$ {#eq:bdg-good-lambda}
:::

::: proof
Với bất đẳng thức thứ nhất, đặt $S = \inf\{t : \lvert M_t \rvert \ge \lambda\}$, $T = \inf\{t : \lvert M_t \rvert \ge \beta \lambda\}$ và $R = \inf\{t : \langle M \rangle_t \ge \delta^2 \lambda^2\}$, và đặt
$$ N_t = M_{t \wedge T \wedge R} - M_{t \wedge S \wedge R} = \int_0^t \mathbf{1}_{(S \wedge R, \, T \wedge R]}(s) \, dM_s . $$
Theo @prop:itoi-stopping, $\langle N \rangle_\infty = \langle M \rangle_{T \wedge R} - \langle M \rangle_{S \wedge R}$. Đại lượng này bằng $0$ trên $\{S = \infty\}$, nơi ta cũng có $T = \infty$, và không vượt quá $\langle M \rangle_R \le \delta^2 \lambda^2$ ở những chỗ khác. Vậy $\mathbb{E} \langle N \rangle_\infty \le \delta^2 \lambda^2 \, \mathbb{P}(S < \infty)$, và $\mathbb{P}(S < \infty) \le \mathbb{P}(X \ge \lambda)$. Theo @prop:qvs-h2-bracket, $N$ là một martingale bị chặn trong $L^2$ với $\mathbb{E} N_\infty^2 = \mathbb{E} \langle N \rangle_\infty$. Trên biến cố $\{X > \beta \lambda, \, Y < \delta \lambda\}$ ta có $R = \infty$, $T < \infty$, $\lvert M_S \rvert = \lambda$ và $\lvert M_T \rvert = \beta \lambda$, nên $\lvert N_\infty \rvert = \lvert M_T - M_S \rvert \ge (\beta - 1) \lambda$. Bất đẳng thức Chebyshev cho
$$ \mathbb{P}(X > \beta \lambda, \, Y < \delta \lambda) \le \frac{\mathbb{E} N_\infty^2}{(\beta - 1)^2 \lambda^2} \le \frac{\delta^2}{(\beta - 1)^2} \, \mathbb{P}(X \ge \lambda) . $$

Với bất đẳng thức thứ hai, ta đổi vai trò của $\lvert M \rvert$ và $\langle M \rangle^{1/2}$ cho nhau. Đặt $S = \inf\{t : \langle M \rangle_t \ge \lambda^2\}$, $T = \inf\{t : \langle M \rangle_t \ge \beta^2 \lambda^2\}$ và $R = \inf\{t : \lvert M_t \rvert \ge \delta \lambda\}$, và định nghĩa $N$ bằng cùng công thức đó. Bây giờ $\lvert M \rvert \le \delta \lambda$ cho đến $R$, nên $\lvert N \rvert \le 2 \delta \lambda$, và $N = 0$ trên $\{S = \infty\}$. Do đó $\mathbb{E} \langle N \rangle_\infty = \mathbb{E} N_\infty^2 \le 4 \delta^2 \lambda^2 \, \mathbb{P}(Y \ge \lambda)$. Trên biến cố $\{Y > \beta \lambda, \, X < \delta \lambda\}$ ta có $R = \infty$ và $S < T < \infty$, nên $\langle N \rangle_\infty = \langle M \rangle_T - \langle M \rangle_S = (\beta^2 - 1) \lambda^2$. Vì vậy $(\beta^2 - 1) \lambda^2 \, \mathbb{P}(Y > \beta \lambda, \, X < \delta \lambda) \le \mathbb{E} \langle N \rangle_\infty$, và đó là điều cần chứng minh.
:::

@fig:bdg-good-lambda vẽ các thời điểm của phần thứ nhất trên một quỹ đạo. Martingale $N$ là phần của $M$ giữa lần đầu chạm mức $\lambda$ và lần đầu chạm mức $\beta \lambda$, và nó dừng khi móc đạt tới $\delta^2 \lambda^2$. Để đi lên từ $\lambda$ tới $\beta \lambda$ mà móc tăng chưa đến $\delta^2 \lambda^2$, $N$ phải đi một quãng $(\beta - 1) \lambda$ với một lượng phương sai không quá $\delta^2 \lambda^2$, và bất đẳng thức Chebyshev cho thấy điều đó khó xảy ra.

::: figure fig:bdg-good-lambda {fig=p6-bdg-good-lambda width=0.95}
(a) Một quỹ đạo của $\lvert M \rvert$ với $M = B$ trên $[0, 4]$, cùng các mức $\lambda = 1$ và $\beta \lambda = 2$ (nét đứt), các thời điểm chạm đầu tiên $S$ và $T$, và khoảng từ $S$ tới $T \wedge R$ (phần tô xám). (b) Móc $\langle M \rangle_t = t$ với mức $\delta^2 \lambda^2$ khi $\delta = 1.5$ và thời điểm $R$. Martingale $N$ của chứng minh là $M$ giữa $S$ và $T \wedge R$.
:::

Tên gọi λ tốt (good-λ) đến từ dạng của @eq:bdg-good-lambda: với một cách chọn $\delta$ tốt, biến cố $\{X > \beta \lambda\}$ chỉ tốn hơn $\{Y \ge \delta \lambda\}$ một chút. Phép lấy tích phân theo $\lambda$ biến điều này thành một bất đẳng thức giữa các mômen.

::: theorem thm:bdg-bdg (Burkholder, Davis và Gundy)
Với mỗi $p \in (0, \infty)$ có các hằng số $0 < c_p \le C_p < \infty$ sao cho với mọi martingale địa phương liên tục $M$ có $M_0 = 0$ và mọi thời điểm dừng $\tau$, ta có
$$ c_p \, \mathbb{E} \, \langle M \rangle_\tau^{p/2} \le \mathbb{E} \, (M^*_\tau)^p \le C_p \, \mathbb{E} \, \langle M \rangle_\tau^{p/2} , $$ {#eq:bdg-bdg}
trong đó cả hai trung bình đều có thể bằng $\infty$.
:::

Cặp bất đẳng thức @eq:bdg-bdg là **bất đẳng thức Burkholder-Davis-Gundy**. Các hằng số không phụ thuộc vào $M$ hay $\tau$.

::: proof
Vì $(M^\tau)^*_\infty = M^*_\tau$ và $\langle M^\tau \rangle_\infty = \langle M \rangle_\tau$, chỉ cần xét $\tau = \infty$. Trước hết cho $M$ bị chặn và có móc bị chặn, để $X = M^*_\infty$ và $Y = \langle M \rangle_\infty^{1/2}$ bị chặn. Với một biến $V \ge 0$, định lý Tonelli cho $\mathbb{E} V^p = \int_0^\infty p \lambda^{p-1} \, \mathbb{P}(V > \lambda) \, d\lambda$, và cũng như vậy với $\ge$ thay cho $>$.

Bất đẳng thức chặn trên. Theo phần thứ nhất của @eq:bdg-good-lambda với $\beta = 2$,
$$ \mathbb{P}(X > 2 \lambda) \le \mathbb{P}(X > 2 \lambda, \, Y < \delta \lambda) + \mathbb{P}(Y \ge \delta \lambda) \le \delta^2 \, \mathbb{P}(X \ge \lambda) + \mathbb{P}(Y \ge \delta \lambda) . $$
Nhân với $p \lambda^{p-1}$ rồi lấy tích phân trên $\lambda > 0$. Các phép thế $\mu = 2 \lambda$ và $\mu = \delta \lambda$ cho
$$ 2^{-p} \, \mathbb{E} X^p \le \delta^2 \, \mathbb{E} X^p + \delta^{-p} \, \mathbb{E} Y^p . $$
Chọn $\delta^2 = 2^{-p-1}$. Vì $\mathbb{E} X^p < \infty$, ta trừ được nó ở hai vế, và $\mathbb{E} X^p \le 2^{p+1} \delta^{-p} \, \mathbb{E} Y^p$. Đây là bất đẳng thức chặn trên với $C_p = 2^{p + 1 + p(p+1)/2}$.

Bất đẳng thức chặn dưới. Phần thứ hai của @eq:bdg-good-lambda với $\beta = 2$ cho, cũng theo cách đó, $2^{-p} \, \mathbb{E} Y^p \le \frac43 \delta^2 \, \mathbb{E} Y^p + \delta^{-p} \, \mathbb{E} X^p$. Với $\frac43 \delta^2 = 2^{-p-1}$, ta được $\mathbb{E} Y^p \le 2^{p+1} \delta^{-p} \, \mathbb{E} X^p$, tức bất đẳng thức chặn dưới với $c_p = 2^{-p-1} \delta^p$.

Trường hợp $M$ tổng quát. Đặt $T_n = \inf\{t : \lvert M_t \rvert \ge n \text{ hoặc } \langle M \rangle_t \ge n\}$. Khi đó $M^{T_n}$ và móc $\langle M \rangle^{T_n}$ của nó bị chặn, nên @eq:bdg-bdg đúng cho $M^{T_n}$ với $\tau = \infty$. Khi $n \to \infty$, $T_n \uparrow \infty$, nên $M^*_{T_n} \uparrow X$ và $\langle M \rangle_{T_n} \uparrow \langle M \rangle_\infty$. Theo hội tụ đơn điệu (@thm:mct-monotone), ta có @eq:bdg-bdg cho $M$.
:::

Các hằng số của chứng minh còn xa mới là tốt nhất. Với $p = 1$ nó cho $C_1 = 8$ và $c_1 = \sqrt{3}/16 = 0.1083$, trong khi Mục 4.6 tìm được tỉ số $\mathbb{E} B^*_1 / \mathbb{E} \langle B \rangle_1^{1/2} = 1.2533$ với $M = B$ và $\tau = 1$.

Với $p \ge 2$, công thức Itô cho một chứng minh trực tiếp của bất đẳng thức chặn trên, với một hằng số tốt hơn. Cho $M$ bị chặn và có móc bị chặn, như trong chứng minh. Hàm $\lvert x \rvert^p$ thuộc $C^2$, với đạo hàm cấp hai $p (p - 1) \lvert x \rvert^{p-2}$, nên @thm:itof-ito cho
$$ \lvert M_t \rvert^p = \int_0^t p \lvert M_s \rvert^{p-1} \operatorname{sgn}(M_s) \, dM_s + \frac{p (p - 1)}{2} \int_0^t \lvert M_s \rvert^{p-2} \, d\langle M \rangle_s . $$
Tích phân ngẫu nhiên có hàm dưới dấu tích phân bị chặn và móc bị chặn, nên nó là một martingale trong $\mathbb{H}^2$ có trung bình $0$. Dùng bất đẳng thức Doob @eq:ctm-doob-lp trên $[0, T]$, với $\mathbb{E} \lvert M_T \rvert^p \le \mathbb{E} \lvert M_\infty \rvert^p$, và hội tụ đơn điệu khi $T \to \infty$, rồi bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $\frac{p}{p-2}$ và $\frac{p}{2}$, ta được
$$ \mathbb{E} X^p \le \Bigl( \frac{p}{p - 1} \Bigr)^p \mathbb{E} \lvert M_\infty \rvert^p \le \Bigl( \frac{p}{p - 1} \Bigr)^p \frac{p (p - 1)}{2} \, \mathbb{E} \bigl[ X^{p-2} \, Y^2 \bigr] \le K_p \, \bigl( \mathbb{E} X^p \bigr)^{1 - 2/p} \bigl( \mathbb{E} Y^p \bigr)^{2/p} , $$ {#eq:bdg-ito-bound}
với $K_p = (p/(p - 1))^p \, p (p - 1)/2$. Chia cho $(\mathbb{E} X^p)^{1 - 2/p}$, ta được bất đẳng thức chặn trên với hằng số $K_p^{p/2}$ (@exr:bdg-upper-constant). Với $p = 2$, hằng số đó là $K_2 = 4$, đúng bằng hằng số của @eq:bdg-two.

Burkholder, Davis và Gundy chứng minh các bất đẳng thức này trước hết cho các martingale thời gian rời rạc, trong đó hàm bình phương thay cho móc. Với một martingale $(X_n)$ có $X_0 = 0$, đặt $X^* = \sup_n \lvert X_n \rvert$ và $S = (\sum_{k \ge 1} (X_k - X_{k-1})^2)^{1/2}$. Với $p > 1$, $\mathbb{E} (X^*)^p$ và $\mathbb{E} S^p$ so sánh được với nhau, với các hằng số chỉ phụ thuộc vào $p$. Với $p = 1$, Davis chứng minh rằng có các hằng số phổ dụng $0 < c \le C$ sao cho $c \, \mathbb{E} S \le \mathbb{E} X^* \le C \, \mathbb{E} S$ với mọi martingale như vậy [@davis1970b]. Với $p < 1$ các bất đẳng thức rời rạc có thể sai, vì các bước nhảy của $X$ có thể lớn. Tính liên tục là điều làm cho @thm:bdg-bdg đúng với mọi $p > 0$.

::: check chk:bdg-inequalities
1. Cho $M = B$ và cho $\tau$ là thời điểm thoát khỏi $(-1, 1)$. $M^*_\tau$ bằng bao nhiêu, và @eq:bdg-bdg nói gì về $\mathbb{E} \tau^{p/2}$?
2. Vì sao chứng minh không thể trừ $\delta^2 \, \mathbb{E} X^p$ ở cả hai vế nếu thiếu bước đầu tiên, trong đó $M$ bị chặn?
:::
