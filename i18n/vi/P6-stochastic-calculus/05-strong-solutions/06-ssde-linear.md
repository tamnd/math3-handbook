---
title: Các phương trình tuyến tính
source: content/P6-stochastic-calculus/05-strong-solutions/06-ssde-linear.md
source_hash: "f5c4d918"
translator: agent
reviewed_by: ""
---

Một phương trình là tuyến tính nếu $b$ và $\sigma$ là các hàm affine theo $x$. Trong trường hợp một chiều, với các hằng số $\alpha$, $\beta$, $\gamma$ và $\delta$, nó là
$$ dX_t = (\alpha X_t + \beta) \, dt + (\gamma X_t + \delta) \, dB_t . $$ {#eq:ssde-linear}
Theo @thm:ssde-existence, phương trình này có một nghiệm duy nhất xuất phát từ mỗi $\xi \in L^2$. Phương trình thuần nhất $dU = U (\alpha \, dt + \gamma \, dB)$ với $U_0 = 1$ có nghiệm là hàm mũ ngẫu nhiên của $\alpha t + \gamma B_t$ (@thm:itof-exponential):
$$ U_t = \exp \Big( \big( \alpha - \tfrac12 \gamma^2 \big) t + \gamma B_t \Big) . $$
Khi $\delta = 0$, đặt $X = U V$ với $V_t = \xi + \beta \int_0^t U_s^{-1} \, ds$. Quá trình $V$ có biến phân hữu hạn, nên $\langle U, V \rangle = 0$, và quy tắc tích (@thm:itof-product) cho $dX = V \, dU + U \, dV = X (\alpha \, dt + \gamma \, dB) + \beta \, dt$. Vậy khi $\delta = 0$, nghiệm của @eq:ssde-linear là
$$ X_t = U_t \Big( \xi + \beta \int_0^t U_s^{-1} \, ds \Big) . $$ {#eq:ssde-linear-solution}
Một số hạng nhiễu $\delta \ne 0$ thêm vào $V$ một tích phân ngẫu nhiên và một số hạng móc (@exr:ssde-linear-noise). Ba trường hợp có tên riêng.

::: proposition prop:ssde-gbm (Chuyển động Brown hình học)
Cho $\mu, \sigma \in \mathbb{R}$ và cho $S_0 > 0$ là $\mathcal{F}_0$-đo được và thuộc $L^2$. Nghiệm của @eq:ssde-gbm-equation là @eq:ssde-gbm-solution. Khi biết $S_0 = s$, $\log S_t$ có phân phối Gauss với trung bình $\log s + (\mu - \frac12 \sigma^2) t$ và phương sai $\sigma^2 t$, và
$$ \mathbb{E} [S_t \mid S_0 = s] = s e^{\mu t} , \qquad \operatorname{Var} [S_t \mid S_0 = s] = s^2 e^{2 \mu t} \big( e^{\sigma^2 t} - 1 \big) . $$
Nếu $\mu < \frac12 \sigma^2$ thì $S_t \to 0$ hầu chắc chắn, và nếu $\mu > \frac12 \sigma^2$ thì $S_t \to \infty$ hầu chắc chắn.
:::

::: proof
Đây là @eq:ssde-linear-solution với $\alpha = \mu$, $\gamma = \sigma$ và $\beta = \delta = 0$, và nghiệm là duy nhất theo @thm:ssde-existence. Phân phối của $\log S_t$ đọc được từ @eq:ssde-gbm-solution, vì $B$ độc lập với $\mathcal{F}_0$. Với một biến Gauss $Z$ có trung bình $m$ và phương sai $v$, $\mathbb{E} e^{Z} = e^{m + v/2}$ và $\mathbb{E} e^{2Z} = e^{2m + 2v}$, và từ đó suy ra trung bình và phương sai. Cuối cùng, $B_t / t \to 0$ hầu chắc chắn theo @prop:brown-lln, nên $\log S_t = t (\mu - \frac12 \sigma^2 + o(1))$.
:::

Nghiệm của @eq:ssde-gbm-equation được gọi là **chuyển động Brown hình học**. Khi $0 < \mu < \frac12 \sigma^2$, trung bình của nó dần tới $\infty$, còn hầu hết mọi quỹ đạo dần tới $0$.

::: proposition prop:ssde-ou (Quá trình Ornstein-Uhlenbeck)
Cho $\theta > 0$ và $\sigma > 0$, và cho $\xi \in L^2$ là $\mathcal{F}_0$-đo được. Nghiệm của $dX_t = -\theta X_t \, dt + \sigma \, dB_t$ xuất phát từ $\xi$ là
$$ X_t = e^{-\theta t} \xi + \sigma \int_0^t e^{-\theta (t - s)} \, dB_s . $$ {#eq:ssde-ou}
Khi xuất phát từ $\xi = x$, $X_t$ có phân phối Gauss với trung bình $e^{-\theta t} x$ và phương sai $\sigma^2 (1 - e^{-2 \theta t}) / (2\theta)$, và phân phối này dần tới $N(0, \sigma^2/(2\theta))$ khi $t \to \infty$. Nếu $\xi$ có phân phối $N(0, \sigma^2/(2\theta))$ và độc lập với $B$, thì $X$ là quá trình dừng của @def:gpr-ou với $\lambda = \theta$ và phương sai $\sigma^2/(2\theta)$.
:::

::: proof
Theo quy tắc tích, $d(e^{\theta t} X_t) = e^{\theta t} (dX_t + \theta X_t \, dt) = \sigma e^{\theta t} \, dB_t$. Điều này cho @eq:ssde-ou, và nghiệm là duy nhất theo @thm:ssde-existence. Tích phân là một tích phân Wiener, có phân phối Gauss với trung bình $0$ và phương sai $\sigma^2 \int_0^t e^{-2\theta(t - s)} \, ds = \sigma^2 (1 - e^{-2 \theta t})/(2\theta)$ theo @prop:itoi-wiener-gaussian. Khi giá trị ban đầu có phân phối dừng, $X$ là một quá trình Gauss vì nó là tổng của các quá trình Gauss độc lập, và với $s \le t$, @eq:itoi-wiener-covariance cho
$$ \operatorname{Cov}(X_s, X_t) = e^{-\theta(s + t)} \frac{\sigma^2}{2\theta} + \sigma^2 e^{-\theta(s + t)} \int_0^s e^{2\theta r} \, dr = \frac{\sigma^2}{2\theta} e^{-\theta (t - s)} . $$
Khi $\theta = \sigma = 1$, đây là @ex:itoi-ou.
:::

::: example ex:ssde-ou-variance (Phương sai dừng)
Với $\theta = \sigma = 1$, phương sai khi xuất phát từ một điểm cố định là $(1 - e^{-2t})/2$, tức là $0.4323$ tại $t = 1$ và $0.499999999$ tại $t = 10$ (@fig:ssde-ou). Theo @eq:ssde-ou, $X_{t + h} = e^{-\theta h} X_t + \sigma \sqrt{(1 - e^{-2\theta h})/(2\theta)} \, Z$ với một biến chuẩn tắc độc lập $Z$, nên bộ lấy mẫu `OUExact` trong `examples/P6/sde` không cần bước nhỏ. Với bước $h = 0.5$ và $20000$ quỹ đạo xuất phát từ $x = 2$, mẫu tại $t = 10$ có trung bình $-0.0098$ và phương sai $0.4986$, so với các giá trị chính xác $0.00009$ và $0.5$. Khi xuất phát từ $x = 0$, tại $t = 1$ phương sai mẫu là $0.4292$.
:::

::: figure fig:ssde-ou {fig=p6-ssde-ou width=0.95}
Quá trình Ornstein-Uhlenbeck với $\theta = \sigma = 1$. (a) Mười quỹ đạo xuất phát từ $2$ trên $[0, 6]$ (nét mảnh), trung bình $2 e^{-t}$ (nét liền), và hai đường cách trung bình đó hai lần độ lệch chuẩn $\sqrt{(1 - e^{-2t})/2}$ (nét đứt). (b) Một biểu đồ tần suất của $X_6$ trên $20000$ quỹ đạo xuất phát từ $2$ và mật độ của $N(0, \frac12)$.
:::

::: proposition prop:ssde-bridge (Cầu Brown là một nghiệm)
Trên $[0, 1)$, phương trình $dX_t = -X_t/(1 - t) \, dt + dB_t$ xuất phát từ $0$ có một nghiệm duy nhất,
$$ X_t = (1 - t) \int_0^t \frac{dB_s}{1 - s} . $$ {#eq:ssde-bridge}
Hầu chắc chắn $X_t \to 0$ khi $t \to 1$, và $X$ với $X_1 = 0$ là một cầu Brown (@def:gpr-bridge).
:::

::: proof
Độ trôi là Lipschitz theo $x$ với hằng số $1/(1 - T)$ trên $[0, T]$ khi $T < 1$, nên @thm:ssde-existence, áp dụng cho độ trôi $-x/(1 - \min(t, T))$, cho một nghiệm duy nhất trên $[0, T]$ với mỗi $T < 1$. Đặt $M_t = \int_0^t dB_s/(1 - s)$. Theo quy tắc tích, $d((1 - t) M_t) = -M_t \, dt + dB_t = -X_t/(1 - t) \, dt + dB_t$, nên @eq:ssde-bridge là nghiệm. @ex:itoi-bridge cho thấy $X$ là một quá trình Gauss quy tâm với hiệp phương sai $\min(s, t) - st$ trên $[0, 1)$.

Để tìm giới hạn, đặt $I_n = [1 - 2^{-n}, 1 - 2^{-n - 1}]$ và $t_n = 1 - 2^{-n - 1}$. Trên $I_n$, $\lvert X_t \rvert \le 2^{-n} \sup_{t \le t_n} \lvert M_t \rvert$, và $\mathbb{E} M_{t_n}^2 = \int_0^{t_n} (1 - s)^{-2} \, ds \le 2^{n + 1}$. Bất đẳng thức Doob (@prop:ctm-doob (1) áp dụng cho martingale dưới $M^2$) cho ta, với $\varepsilon > 0$,
$$ \mathbb{P} \Big( \sup_{t \in I_n} \lvert X_t \rvert \ge \varepsilon \Big) \le \mathbb{P} \Big( \sup_{t \le t_n} M_t^2 \ge \varepsilon^2 4^n \Big) \le \frac{2^{n + 1}}{\varepsilon^2 4^n} = \frac{2^{1 - n}}{\varepsilon^2} . $$
Tổng theo $n$ hữu hạn, nên theo bổ đề Borel-Cantelli, $\sup_{I_n} \lvert X \rvert < \varepsilon$ với mọi $n$ đủ lớn, hầu chắc chắn. Lấy $\varepsilon = 1/k$ với mọi $k$, ta được $X_t \to 0$. Với $X_1 = 0$, các quỹ đạo liên tục trên $[0, 1]$, và hiệp phương sai $\min(s, t) - st$ đúng trên toàn bộ $[0, 1]$, vì cả hai vế đều là $0$ khi $t = 1$.
:::

Độ trôi $-X_t/(1 - t)$ kéo quỹ đạo về $0$ ngày càng mạnh khi $t \to 1$ (@fig:ssde-bridge). Cầu $B_t - t B_1$ của P4 nhìn vào giá trị cuối $B_1$, còn nghiệm của phương trình chỉ dùng nhiễu cho tới thời điểm $t$.

::: figure fig:ssde-bridge {fig=p6-ssde-bridge width=0.95}
Tám nghiệm của $dX = -X/(1 - t) \, dt + dB$ xuất phát từ $0$ trên $[0, 1]$ (nét mảnh), và các đường cong $\pm 2 \sqrt{t (1 - t)}$ ứng với hai độ lệch chuẩn (nét đứt). Mọi quỹ đạo trở về $0$ tại $t = 1$.
:::

::: check chk:ssde-linear
1. Giải $dX = X \, dt + dB$ xuất phát từ $0$, và tìm phương sai của $X_t$.
2. Vì sao @thm:ssde-existence cho cầu Brown trên $[0, T]$ với mỗi $T < 1$, nhưng không cho nó trên $[0, 1]$?
:::
