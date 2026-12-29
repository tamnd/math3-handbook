---
title: Tính đầy đủ
source: content/P6-stochastic-calculus/11-black-scholes/04-bsm-completeness.md
source_hash: "727a4d98"
translator: agent
reviewed_by: ""
---

Một quyền lợi tài chính là một biến ngẫu nhiên $H$ đo được đối với $\mathcal{F}_T$, được trả tại thời điểm $T$. Nó có thể phụ thuộc vào toàn bộ quỹ đạo của cổ phiếu, như $\max_{t \le T} S_t$. Ta nói một chiến lược tự tài trợ sao chép (replicate) $H$ nếu hầu chắc chắn $V_T = H$.

::: definition def:bsm-complete-market (Thị trường đầy đủ)
Thị trường là đầy đủ nếu mỗi quyền lợi tài chính $H$ với $\mathbb{E}_{\mathbb{Q}} H^2 < \infty$ đều được sao chép bởi một chiến lược tự tài trợ.
:::

Một thị trường có tính chất này là một **thị trường đầy đủ** (complete market). Để chứng minh rằng thị trường của ta là như vậy, ta áp dụng định lý biểu diễn Itô dưới $\mathbb{Q}$ cho chuyển động Brown $W$ của @prop:bsm-emm. Muốn vậy, $(\mathcal{F}_t)$ phải là bộ lọc Brown của $W$ trên không gian $(\Omega, \mathcal{F}_\infty, \mathbb{Q})$. Điều đó đúng. Vì $\mathbb{Q} \sim \mathbb{P}$ trên $\mathcal{F}_\infty$, không gian $(\Omega, \mathcal{F}_\infty, \mathbb{Q})$ là đầy đủ, và các tập có xác suất không của nó là các tập của $\mathcal{N}$. Vì $\theta$ là một hằng số, $W_s = B_s + \theta (s \wedge T)$ và $B_s = W_s - \theta (s \wedge T)$, nên $\sigma(W_s : s \le u) = \sigma(B_s : s \le u)$ với mọi $u$. Vậy @def:mrep-brownian-filtration cho cùng một $\mathcal{F}_t$ với cả hai chuyển động Brown. Với một độ trôi phụ thuộc vào quỹ đạo, lập luận này không còn đúng, và bộ lọc của $W$ có thể nhỏ hơn.

::: theorem thm:bsm-complete (Mọi quyền lợi tài chính đều được sao chép)
Cho $H$ là một quyền lợi tài chính với $\mathbb{E}_{\mathbb{Q}} H^2 < \infty$. Tồn tại một chiến lược tự tài trợ $(\xi, \psi)$ sao cho hầu chắc chắn $V_T = H$ và
$$ \widetilde V_t = \mathbb{E}_{\mathbb{Q}}\big[ e^{-rT} H \bigm| \mathcal{F}_t \big] \qquad (t \le T) . $$ {#eq:bsm-replicate}
Vậy thị trường là đầy đủ.
:::

::: proof
Đặt $M_t = \mathbb{E}_{\mathbb{Q}}[e^{-rT} H \mid \mathcal{F}_t]$ với $t \ge 0$. Đó là một $\mathbb{Q}$-martingale theo quy tắc tháp (@thm:cexp-properties), và theo @thm:ctm-cadlag ta lấy một bản sửa đổi càdlàg. Theo @thm:mrep-martingale dưới $\mathbb{Q}$, áp dụng cho chuyển động Brown $W$ và bộ lọc Brown của nó, $M_0$ là một hằng số, $M$ liên tục, và có một quá trình $K$ đo được lũy tiến với $\int_0^T K_t^2 \, dt < \infty$ và
$$ M_t = M_0 + \int_0^t K_u \, dW_u \qquad (t \ge 0) . $$
Với $t \le T$, đặt
$$ \xi_t = \frac{K_t}{\sigma \widetilde S_t} , \qquad \psi_t = M_t - \xi_t \widetilde S_t . $$
Cả hai đo được lũy tiến, vì $\widetilde S$ liên tục và dương. Chúng lập thành một chiến lược: $\int_0^T \xi_t^2 S_t^2 \, dt = \sigma^{-2} \int_0^T e^{2rt} K_t^2 \, dt < \infty$, và $\int_0^T \lvert \psi_t \rvert \, dt \le T \max_{t \le T} \lvert M_t \rvert + \sigma^{-1} \int_0^T \lvert K_t \rvert \, dt < \infty$, vì $M$ liên tục và $\int_0^T \lvert K_t \rvert \, dt \le (T \int_0^T K_t^2 \, dt)^{1/2}$. Giá trị là $V_t = \xi_t S_t + \psi_t e^{rt} = e^{rt}(\xi_t \widetilde S_t + \psi_t) = e^{rt} M_t$, nên $\widetilde V = M$ trên $[0, T]$. Theo phần 2 của @prop:bsm-emm,
$$ \int_0^t \xi_u \, d\widetilde S_u = \int_0^t \xi_u \sigma \widetilde S_u \, dW_u = \int_0^t K_u \, dW_u = M_t - M_0 \qquad (t \le T) , $$
hầu chắc chắn dưới $\mathbb{Q}$, do đó cả dưới $\mathbb{P}$. Vậy $\widetilde V_t = V_0 + \int_0^t \xi \, d\widetilde S$, và chiến lược là tự tài trợ theo @prop:bsm-discounted. Cuối cùng, $e^{-rT} H$ đo được đối với $\mathcal{F}_T$, nên $M_T = e^{-rT} H$ và $V_T = H$.
:::

::: corollary cor:bsm-price (Giá của một quyền lợi tài chính)
Cho $H$ là một quyền lợi tài chính với $\mathbb{E}_{\mathbb{Q}} H^2 < \infty$ và $H \ge -c$ với một hằng số $c \ge 0$.

1. Chiến lược của @thm:bsm-complete là chấp nhận được, và giá trị của nó là $V_t = e^{-r(T - t)} \, \mathbb{E}_{\mathbb{Q}}[H \mid \mathcal{F}_t]$.
2. Mọi chiến lược chấp nhận được mà hầu chắc chắn $V'_T \ge H$ đều có $V'_0 \ge e^{-rT} \, \mathbb{E}_{\mathbb{Q}} H$.
:::

::: proof
1. Công thức của giá trị là @eq:bsm-replicate. Vì $H \ge -c$, ta có $V_t \ge -c e^{-r(T - t)} \ge -c \max(1, e^{-rT})$.

2. Như trong chứng minh của @thm:bsm-no-arbitrage, $\widetilde V'$ là một $\mathbb{Q}$-martingale địa phương liên tục bị chặn dưới, do đó là một $\mathbb{Q}$-martingale trên, và $V'_0 = \widetilde V'_0 \ge \mathbb{E}_{\mathbb{Q}} \widetilde V'_T \ge e^{-rT} \, \mathbb{E}_{\mathbb{Q}} H$.
:::

Vậy $V_0 = e^{-rT} \, \mathbb{E}_{\mathbb{Q}} H$ là chi phí nhỏ nhất của một chiến lược chấp nhận được đủ để chi trả $H$, và chiến lược sao chép đạt được chi phí đó. Đây là giá của $H$. Nếu người bán nhận được $p > V_0$ cho quyền lợi tài chính, người đó thực hiện chiến lược sao chép với $V_0$ và đặt $p - V_0$ vào trái phiếu. Tại $T$, người đó trả $H$ và giữ lại $(p - V_0) e^{rT} > 0$ mà không chịu rủi ro. Nếu $H$ cũng bị chặn trên thì $-H$ thỏa mãn cùng các điều kiện, và một người mua trả $p < V_0$ sẽ có lãi theo cùng cách. Giá không phụ thuộc vào $\mu$, vì phân phối của $S$ dưới $\mathbb{Q}$ không phụ thuộc vào nó: theo @eq:bsm-stock-q, phân phối này chỉ chứa $s_0$, $r$ và $\sigma$.

::: proposition prop:bsm-unique-emm (Độ đo martingale là duy nhất)
Mọi độ đo martingale tương đương $\mathbb{Q}'$ đều bằng $\mathbb{Q}$ trên $\mathcal{F}_T$.
:::

::: proof
Cho $Z'$ là quá trình mật độ của $\mathbb{Q}'$ trên $[0, T]$ (@def:girs-density-process), với $Z'_T = d\mathbb{Q}'/d\mathbb{P}$, và đặt $Z'_t = Z'_T$ với $t > T$. Đó là một $\mathbb{P}$-martingale có quỹ đạo càdlàg, nên theo @thm:mrep-martingale nó liên tục, với $Z'_0 = \mathbb{E} Z'_T = 1$. Theo @prop:girs-exponential-form, ta có $Z' > 0$ trên $[0, T]$ và $Z' = \mathcal{E}(L')$ với $L' = \int (Z')^{-1} \, dZ'$. Lại theo @thm:mrep-martingale, ta có $Z' = 1 + \int H' \, dB$ với một quá trình $H'$ đo được lũy tiến, nên $L' = \int \lambda \, dB$ với $\lambda = H'/Z'$, nhờ @eq:itoi-associativity và phép dừng, và $dZ' = Z' \lambda \, dB$.

Vì $\widetilde S$ là một $\mathbb{Q}'$-martingale trên $[0, T]$, tích $\widetilde S Z'$ là một $\mathbb{P}$-martingale trên $[0, T]$, theo tiêu chuẩn sau @prop:girs-bayes. Quy tắc tích (@thm:itof-product) với $d\widetilde S = \sigma \widetilde S \, dB + (\mu - r) \widetilde S \, dt$ và $d\langle \widetilde S, Z' \rangle = \sigma \widetilde S Z' \lambda \, dt$ cho
$$ \widetilde S_t Z'_t = s_0 + \int_0^t \big( \widetilde S_u Z'_u \lambda_u + Z'_u \sigma \widetilde S_u \big) dB_u + \int_0^t Z'_u \widetilde S_u (\mu - r + \sigma \lambda_u) \, du . $$
Tích phân cuối là hiệu của hai $\mathbb{P}$-martingale địa phương liên tục trên $[0, T]$, và nó có biến phân hữu hạn. Theo @thm:qvs-fv-constant, nó bằng $0$ với mọi $t \le T$. Vậy hầu chắc chắn $Z'_u \widetilde S_u (\mu - r + \sigma \lambda_u) = 0$ với hầu mọi $u \le T$, và vì $Z' \widetilde S > 0$ nên $\lambda_u = -\theta$ với hầu mọi $u \le T$. Khi đó $\langle L' - (-\theta B) \rangle_T = \int_0^T (\lambda_u + \theta)^2 \, du = 0$, và theo @cor:qvs-bracket-zero, ta có $L'_t = -\theta B_t$ với $t \le T$. Vậy $Z'_T = \mathcal{E}(-\theta B)_T = d\mathbb{Q}/d\mathbb{P}$, và $\mathbb{Q}' = \mathbb{Q}$ trên $\mathcal{F}_T$.
:::

Hai nửa của mục này khớp với nhau. Thị trường là đầy đủ vì có một nguồn nhiễu là $B$ và một tài sản rủi ro để phòng hộ nó; độ đo martingale là duy nhất cũng vì lý do đó. Với hai chuyển động Brown độc lập và một cổ phiếu, thị trường không đầy đủ và có vô hạn độ đo martingale (@exr:bsm-incomplete).

::: check chk:bsm-completeness
1. Tìm chiến lược sao chép và giá của quyền lợi tài chính $H = S_T$.
2. Vì sao chứng minh của @thm:bsm-complete cần @thm:mrep-martingale dưới $\mathbb{Q}$ chứ không phải dưới $\mathbb{P}$?
:::
