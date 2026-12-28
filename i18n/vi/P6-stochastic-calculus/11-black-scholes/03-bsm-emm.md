---
title: Độ đo martingale
source: content/P6-stochastic-calculus/11-black-scholes/03-bsm-emm.md
source_hash: "ff84888a"
translator: agent
reviewed_by: ""
---

Dưới $\mathbb{P}$, giá chiết khấu của cổ phiếu thỏa mãn $d\widetilde S_t = \sigma \widetilde S_t (dB_t + \theta \, dt)$ với $\theta = (\mu - r)/\sigma$. Số $\theta$ là giá thị trường của rủi ro (market price of risk): phần sinh lợi vượt trội $\mu - r$ của cổ phiếu so với trái phiếu trên mỗi đơn vị độ biến động. Nếu $\theta \ne 0$ thì $\widetilde S$ không phải là martingale dưới $\mathbb{P}$. Định lý Girsanov khử độ trôi $\theta$ bằng một phép đổi độ đo.

::: proposition prop:bsm-emm (Độ đo martingale)
Đặt $L = -\theta B^T$, với hàm mũ ngẫu nhiên $\mathcal{E}(L)$ của @thm:itof-exponential, và cho $\mathbb{Q}$ là độ đo xác suất trên $\mathcal{F}_\infty$ với
$$ \frac{d\mathbb{Q}}{d\mathbb{P}} = \mathcal{E}(L)_T = \exp\Big( -\theta B_T - \frac{\theta^2 T}{2} \Big) . $$ {#eq:bsm-density}

1. $\mathbb{Q} \sim \mathbb{P}$ trên $\mathcal{F}_\infty$, quá trình $W_t = B_t + \theta (t \wedge T)$ là một chuyển động Brown đối với $(\mathcal{F}_t)$ dưới $\mathbb{Q}$, và với $t \le T$ ta có
$$ \widetilde S_t = s_0 \exp\Big( \sigma W_t - \frac{\sigma^2 t}{2} \Big) , \qquad S_t = s_0 \exp\Big( \big( r - \tfrac12 \sigma^2 \big) t + \sigma W_t \Big) . $$ {#eq:bsm-stock-q}
Vậy $\widetilde S$ là một $\mathbb{Q}$-martingale trên $[0, T]$.
2. Cho $\xi$ là một quá trình đo được lũy tiến với $\int_0^T \xi_t^2 S_t^2 \, dt < \infty$ hầu chắc chắn, và đặt $G_t = \int_0^{t \wedge T} \xi_u \, d\widetilde S_u$ như trong @eq:bsm-gains. Khi đó $G$ là một $\mathbb{Q}$-martingale địa phương liên tục, và nó là tích phân $\int_0^t \mathbf{1}_{[0, T]}(u) \, \xi_u \sigma \widetilde S_u \, dW_u$ tính dưới $\mathbb{Q}$.
:::

::: proof
1. Theo @prop:itof-exp-bm, ta có $\mathbb{E} \, \mathcal{E}(L)_T = \mathbb{E} \, \mathcal{E}(-\theta B)_T = 1$. Phần 1 của @thm:girs-girsanov cho $\mathbb{Q} \sim \mathbb{P}$ trên $\mathcal{F}_\infty$, và @cor:girs-brownian với hàm dưới dấu tích phân là hằng số $-\theta$ cho thấy $W_t = B_t - \int_0^{t \wedge T} (-\theta) \, ds$ là một chuyển động Brown đối với $(\mathcal{F}_t)$ dưới $\mathbb{Q}$. Với $t \le T$, ta có $\sigma B_t + (\mu - r) t = \sigma (B_t + \theta t) = \sigma W_t$, và @eq:bsm-stock cho @eq:bsm-stock-q. Theo @prop:itof-exp-bm áp dụng cho chuyển động Brown $W$ dưới $\mathbb{Q}$, $\widetilde S_t = s_0 \, \mathcal{E}(\sigma W)_t$ là một $\mathbb{Q}$-martingale trên $[0, T]$.

2. Đặt $\eta_u = \mathbf{1}_{[0, T]}(u) \, \xi_u \sigma \widetilde S_u$, và $M = \int \eta \, dB$, một $\mathbb{P}$-martingale địa phương liên tục. Theo @prop:itoi-stopping, ta có $\langle M, L \rangle_t = -\theta \int_0^t \eta_u \, du$ và $\langle B, L \rangle_t = -\theta (t \wedge T)$. Vì $\theta \sigma = \mu - r$, phần 2 của @thm:girs-girsanov nói rằng
$$ M - \langle M, L \rangle^T = \int_0^{\cdot} \eta_u \, dB_u + \int_0^{\cdot} \mathbf{1}_{[0, T]}(u) \, \xi_u (\mu - r) \widetilde S_u \, du = G $$
là một $\mathbb{Q}$-martingale địa phương liên tục. Tương tự, $W = B - \langle B, L \rangle^T$. Phần 3 của @thm:girs-girsanov tính các móc dưới $\mathbb{Q}$ từ các móc dưới $\mathbb{P}$:
$$ \langle G \rangle^{\mathbb{Q}}_t = \langle M \rangle_t = \int_0^t \eta_u^2 \, du , \qquad \langle G, W \rangle^{\mathbb{Q}}_t = \langle M, B \rangle_t = \int_0^t \eta_u \, du . $$
Bây giờ đặt $I = \int \eta \, dW$ dưới $\mathbb{Q}$. Tích phân này tồn tại vì $\int_0^t \eta_u^2 \, du < \infty$ hầu chắc chắn dưới $\mathbb{P}$, do đó cả dưới $\mathbb{Q}$. Theo @prop:itoi-stopping dưới $\mathbb{Q}$, ta có $\langle I \rangle^{\mathbb{Q}} = \int \eta^2 \, du$ và $\langle G, I \rangle^{\mathbb{Q}} = \int \eta \, d\langle G, W \rangle^{\mathbb{Q}} = \int \eta^2 \, du$. Vậy
$$ \langle G - I \rangle^{\mathbb{Q}} = \langle G \rangle^{\mathbb{Q}} - 2 \langle G, I \rangle^{\mathbb{Q}} + \langle I \rangle^{\mathbb{Q}} = 0 , $$
và @cor:qvs-bracket-zero dưới $\mathbb{Q}$ cho $G - I = G_0 - I_0 = 0$.
:::

Phần 4 của @thm:girs-girsanov cho ngay phần 2 khi $\xi$ liên tục. Một phép phòng hộ dựng từ định lý biểu diễn Itô không nhất thiết liên tục, và vì thế chứng minh phần 2 dùng các móc.

::: definition def:bsm-equivalent-martingale-measure (Độ đo martingale tương đương)
Một độ đo xác suất $\mathbb{Q}'$ trên $\mathcal{F}_T$ là một độ đo martingale tương đương nếu $\mathbb{Q}' \sim \mathbb{P}$ trên $\mathcal{F}_T$ và $(\widetilde S_t)_{t \le T}$ là một $\mathbb{Q}'$-martingale.
:::

Một độ đo $\mathbb{Q}'$ như vậy là một **độ đo martingale tương đương** (equivalent martingale measure), còn gọi là độ đo trung hòa rủi ro (risk-neutral measure). Theo @thm:radn-radon-nikodym, nó có một mật độ $d\mathbb{Q}'/d\mathbb{P}$ trên $\mathcal{F}_T$, và mật độ này dương hầu chắc chắn. Theo @prop:bsm-emm, độ đo $\mathbb{Q}$ của @eq:bsm-density, hạn chế trên $\mathcal{F}_T$, là một độ đo như vậy. Mục 11.4 chứng minh rằng nó là độ đo duy nhất.

::: example ex:bsm-mean-q (Cổ phiếu dưới hai độ đo)
Với $s_0 = 100$, $\mu = 0.1$, $r = 0.05$ và $\sigma = 0.2$, ta có $\theta = 0.25$. Dưới $\mathbb{P}$, $\log S_1$ có phân phối chuẩn với trung bình $\log 100 + 0.08$ và phương sai $0.04$, và $\mathbb{E} S_1 = 100 e^{0.1} = 110.52$. Dưới $\mathbb{Q}$, theo @eq:bsm-stock-q, $\log S_1$ có phân phối chuẩn với trung bình $\log 100 + 0.03$ và cùng phương sai, và $\mathbb{E}_{\mathbb{Q}} S_1 = 100 e^{0.05} = 105.13$. Hai phân phối khác nhau ở một phép tịnh tiến $\log S_1$ đi một lượng $\mu - r = 0.05$. Dưới $\mathbb{Q}$, cổ phiếu sinh lợi trung bình đúng bằng trái phiếu, nên $\mathbb{E}_{\mathbb{Q}} \widetilde S_1 = 100$. @fig:bsm-paths và @fig:bsm-densities vẽ cả hai phân phối.
:::

::: figure fig:bsm-paths {fig=p6-bsm-paths width=0.95}
(a) Hai mươi quỹ đạo của cổ phiếu dưới $\mathbb{P}$ trên $[0, 1]$ xuất phát từ $100$, với $\mu = 0.1$ và $\sigma = 0.2$, cùng với trung bình $100 e^{0.1 t}$ (nét đứt). (b) Các quỹ đạo dưới $\mathbb{Q}$ tạo từ cùng các gia số chuẩn, với lãi suất $r = 0.05$ thay cho $\mu$, cùng với trung bình $100 e^{0.05 t}$ (nét đứt). Mỗi quỹ đạo của (b) nằm dưới quỹ đạo tương ứng của (a), sai khác một thừa số $e^{-0.05 t}$.
:::

::: figure fig:bsm-densities {fig=p6-bsm-densities width=0.95}
Các mật độ của $S_1$ dưới $\mathbb{P}$ (nét liền) và dưới $\mathbb{Q}$ (nét đứt), với giá từ $50$ đến $200$; hai đường thẳng đứng đánh dấu các trung bình $110.52$ và $105.13$. Mật độ dưới $\mathbb{Q}$ là mật độ dưới $\mathbb{P}$ co về phía $0$ theo thừa số $e^{-0.05}$, nên nó nằm về bên trái và đỉnh của nó cao hơn một chút.
:::

::: theorem thm:bsm-no-arbitrage (Không có cơ hội kinh doanh chênh lệch giá)
Thị trường không có cơ hội kinh doanh chênh lệch giá.
:::

::: proof
Cho $(\xi, \psi)$ là một chiến lược chấp nhận được với $V_0 = 0$ và $V_T \ge 0$, và cho $V_t \ge -c$ với $c \ge 0$. Theo @prop:bsm-discounted, ta có $\widetilde V_t = G_t$ với $t \le T$, trong đó $G$ như trong @prop:bsm-emm. Kéo dài $\widetilde V$ quá $T$ bằng cách đặt $\widetilde V_t = G_t = G_T$. Theo phần 2 của @prop:bsm-emm, $\widetilde V$ là một $\mathbb{Q}$-martingale địa phương liên tục, và $\widetilde V_t \ge -c \max(1, e^{-rT})$ với mọi $t$. Theo phần 2 của @prop:qvs-supermartingale, nó là một $\mathbb{Q}$-martingale trên, nên $\mathbb{E}_{\mathbb{Q}} \widetilde V_T \le \widetilde V_0 = 0$. Nhưng $\widetilde V_T = e^{-rT} V_T \ge 0$. Vậy $\widetilde V_T = 0$ hầu chắc chắn dưới $\mathbb{Q}$, do đó cả dưới $\mathbb{P}$, và $\mathbb{P}(V_T > 0) = 0$.
:::

Chứng minh này chỉ dùng việc $\mathbb{Q}$ là một độ đo tương đương mà dưới nó các khoản lãi chiết khấu là martingale địa phương. Đây là nửa dễ của một nguyên lý tổng quát: một thị trường có độ đo martingale tương đương thì không có cơ hội kinh doanh chênh lệch giá. Chiều ngược lại cần thận trọng hơn, và Mục 11.7 phát biểu nó.

::: check chk:bsm-emm
1. Chứng tỏ rằng $\mathbb{E}_{\mathbb{Q}} S_t = s_0 e^{rt}$ với $t \le T$, và tính $\mathbb{E} S_t$ dưới $\mathbb{P}$.
2. Trong chứng minh của @thm:bsm-no-arbitrage, cận dưới $V_t \ge -c$ được dùng ở đâu?
:::
