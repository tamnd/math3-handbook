---
title: Thị trường
source: content/P6-stochastic-calculus/11-black-scholes/02-bsm-market.md
source_hash: "7481be84"
translator: agent
reviewed_by: ""
---

Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất đầy đủ có một chuyển động Brown $B$ xuất phát từ $0$, gọi $\mathcal{N}$ là họ các tập có xác suất không của nó, và gọi $(\mathcal{F}_t)$ là bộ lọc Brown của $B$ (@def:mrep-brownian-filtration). Ta lấy $\mathcal{F} = \mathcal{F}_\infty$. Việc này không làm thay đổi gì: không gian $(\Omega, \mathcal{F}_\infty, \mathbb{P})$ đầy đủ và có cùng các tập có xác suất không, vì $\mathcal{N} \subseteq \mathcal{F}_0$. Theo @thm:mrep-ito, mỗi tập của $\mathcal{F}_0$ có xác suất $0$ hoặc $1$, nên mỗi biến đo được đối với $\mathcal{F}_0$ là hằng số hầu chắc chắn.

Thị trường có hai tài sản. Trái phiếu có giá trị $e^{rt}$ tại thời điểm $t$, với một lãi suất hằng $r \in \mathbb{R}$. Cổ phiếu có giá trị
$$ S_t = s_0 \exp\Big( \big( \mu - \tfrac12 \sigma^2 \big) t + \sigma B_t \Big) , $$ {#eq:bsm-stock}
với các hằng số $s_0 > 0$, $\mu \in \mathbb{R}$ và $\sigma > 0$. Theo @prop:ssde-gbm, đây là nghiệm của $dS_t = \mu S_t \, dt + \sigma S_t \, dB_t$. Giá chiết khấu của nó là $\widetilde S_t = e^{-rt} S_t$.

Một nhà đầu tư giữ $\xi_t$ cổ phiếu và $\psi_t$ đơn vị trái phiếu tại thời điểm $t$. Vị thế bán (short position) được phép, nên $\xi_t$ và $\psi_t$ có thể âm. Với một quá trình $\xi$ đo được lũy tiến sao cho $\int_0^T \xi_t^2 S_t^2 \, dt < \infty$ hầu chắc chắn, ta đặt
$$ \int_0^t \xi_u \, dS_u = \int_0^t \xi_u \sigma S_u \, dB_u + \int_0^t \xi_u \mu S_u \, du , \qquad \int_0^t \xi_u \, d\widetilde S_u = \int_0^t \xi_u \sigma \widetilde S_u \, dB_u + \int_0^t \xi_u (\mu - r) \widetilde S_u \, du $$ {#eq:bsm-gains}
với $t \le T$. Các tích phân ngẫu nhiên tồn tại theo @eq:itoi-local-condition, vì $\widetilde S_u \le S_u \max(1, e^{-rT})$. Các tích phân theo $du$ tồn tại vì $\int_0^T \lvert \xi_u \rvert S_u \, du \le (T \int_0^T \xi_u^2 S_u^2 \, du)^{1/2}$ theo bất đẳng thức Cauchy-Schwarz. Khi $\xi$ bị chặn địa phương, đây là các tích phân của @def:itoi-semimartingale-integral theo $S$ và $\widetilde S$, nhờ @eq:itoi-associativity và phép dừng, vì $S = s_0 + \int \sigma S \, dB + \int \mu S \, du$ và, theo quy tắc tích, $\widetilde S = s_0 + \int \sigma \widetilde S \, dB + \int (\mu - r) \widetilde S \, du$.

::: definition def:bsm-self-financing (Chiến lược tự tài trợ)
Một chiến lược trên $[0, T]$ là một cặp $(\xi, \psi)$ gồm hai quá trình đo được lũy tiến sao cho $\int_0^T \xi_t^2 S_t^2 \, dt < \infty$ và $\int_0^T \lvert \psi_t \rvert \, dt < \infty$ hầu chắc chắn. Giá trị của nó là $V_t = \xi_t S_t + \psi_t e^{rt}$. Chiến lược là tự tài trợ nếu, hầu chắc chắn, với mọi $t \le T$,
$$ V_t = V_0 + \int_0^t \xi_u \, dS_u + \int_0^t \psi_u r e^{ru} \, du . $$ {#eq:bsm-self-financing}
:::

Một cặp như vậy là một **chiến lược tự tài trợ** (self-financing strategy). Thay đổi giá trị của nó chỉ đến từ thay đổi giá của các tài sản đang giữ, nên sau thời điểm $0$ không có tiền được thêm vào hay rút ra. Giá trị $V_0 = \xi_0 s_0 + \psi_0$ đo được đối với $\mathcal{F}_0$, nên nó là một hằng số, chi phí của chiến lược. Theo @eq:bsm-self-financing, giá trị là liên tục.

::: proposition prop:bsm-discounted (Giá trị chiết khấu)
Cho $(\xi, \psi)$ là một chiến lược có giá trị $V$. Khi đó $(\xi, \psi)$ là tự tài trợ khi và chỉ khi, hầu chắc chắn, với mọi $t \le T$,
$$ \widetilde V_t := e^{-rt} V_t = V_0 + \int_0^t \xi_u \, d\widetilde S_u . $$ {#eq:bsm-discounted}
:::

::: proof
Đặt $X_t = V_0 + \int_0^t \xi_u \, dS_u + \int_0^t \psi_u r e^{ru} \, du$, vế phải của @eq:bsm-self-financing. Đó là một semimartingale liên tục có phần martingale địa phương $\int \xi \sigma S \, dB$. Quy tắc tích (@thm:itof-product) áp dụng cho $e^{-rt}$, vốn có biến phân hữu hạn, và $X$ cho
$$ e^{-rt} X_t = V_0 + \int_0^t e^{-ru} \, dX_u - \int_0^t r e^{-ru} X_u \, du , $$
và $\int e^{-ru} \, dX_u$ có phần martingale $\int e^{-ru} \xi_u \sigma S_u \, dB_u = \int \xi_u \sigma \widetilde S_u \, dB_u$, theo @eq:itoi-associativity và phép dừng. Gom các số hạng theo $du$ và dùng $\xi_u S_u + \psi_u e^{ru} = V_u$:
$$ e^{-ru} \big( \xi_u \mu S_u + \psi_u r e^{ru} \big) - r e^{-ru} X_u = \xi_u (\mu - r) \widetilde S_u + r e^{-ru} (V_u - X_u) . $$
Vậy, với $D_t = e^{-rt}(X_t - V_t)$, ta có
$$ e^{-rt} X_t = V_0 + \int_0^t \xi_u \, d\widetilde S_u - r \int_0^t D_u \, du . $$ {#eq:bsm-discounted-proof}
Nếu chiến lược là tự tài trợ thì $X = V$, nên $D = 0$ và @eq:bsm-discounted-proof chính là @eq:bsm-discounted. Ngược lại, giả sử có @eq:bsm-discounted. Trừ nó khỏi @eq:bsm-discounted-proof, ta được $D_t = -r \int_0^t D_u \, du$ với mọi $t \le T$, hầu chắc chắn. Trên một quỹ đạo như vậy, $D$ liên tục và $\frac{d}{dt}\big( e^{rt} \int_0^t D_u \, du \big) = e^{rt}(D_t + r \int_0^t D_u \, du) = 0$, nên $\int_0^t D_u \, du = 0$ và $D_t = 0$ với mọi $t$. Vậy $X = V$, tức là @eq:bsm-self-financing.
:::

Một chiến lược có thể thua lỗ không giới hạn trước khi thắng. Trong một trò chơi công bằng, một người chơi tăng gấp đôi tiền cược sau mỗi lần thua sẽ lãi $1$ với xác suất $1$, nhưng cần một khoản tín dụng không bị chặn để làm việc đó. Với thời gian liên tục, một chiến lược có thể thử làm như vậy, và vay ngày càng nhiều trong khi cổ phiếu giảm giá. Để loại các chiến lược như thế, ta đòi hỏi giá trị bị chặn dưới.

::: definition def:bsm-arbitrage (Cơ hội kinh doanh chênh lệch giá)
Một chiến lược tự tài trợ là chấp nhận được nếu có một hằng số $c \ge 0$ sao cho $V_t \ge -c$ với mọi $t \le T$, hầu chắc chắn. Một cơ hội kinh doanh chênh lệch giá là một chiến lược chấp nhận được với
$$ V_0 = 0 , \qquad V_T \ge 0 \ \text{hầu chắc chắn} , \qquad \mathbb{P}(V_T > 0) > 0 . $$
:::

Một chiến lược như vậy là một **cơ hội kinh doanh chênh lệch giá** (arbitrage opportunity): nó không tốn chi phí, không thể lỗ, và có thể có lãi. Một thị trường mà giá do các nhà giao dịch định ra không nên có cơ hội nào như vậy, vì nhà giao dịch nào cũng sẽ dùng nó và các giá sẽ thay đổi.

::: example ex:bsm-borrow (Vay tiền để mua cổ phiếu)
Lấy $\xi_t = 1$ và $\psi_t = -s_0$: mua một cổ phiếu bằng tiền đi vay. Giá trị là $V_t = S_t - s_0 e^{rt}$, nên $V_0 = 0$, và chiến lược là tự tài trợ vì $dV_t = dS_t - s_0 r e^{rt} \, dt$, tức là @eq:bsm-self-financing. Nó chấp nhận được, vì $V_t \ge -s_0 e^{rt} \ge -s_0 \max(1, e^{rT})$. Nhưng nó không phải là một cơ hội kinh doanh chênh lệch giá: $V_T < 0$ khi $S_T < s_0 e^{rT}$, và biến cố này có xác suất dương vì $\log S_T$ có phân phối chuẩn.
:::

::: definition def:bsm-european-option (Quyền chọn kiểu châu Âu)
Cho $h \colon (0, \infty) \to \mathbb{R}$ là một hàm Borel. Quyền lợi tài chính với khoản chi trả $h$ chi trả $h(S_T)$ tại thời điểm $T$. Quyền chọn mua với giá thực hiện $K > 0$ có $h(x) = (x - K)^+$, và quyền chọn bán có $h(x) = (K - x)^+$.
:::

Một quyền lợi tài chính như vậy là một **quyền chọn kiểu châu Âu** (European option). Nó chỉ có thể được thực hiện tại $T$, và khoản chi trả của nó chỉ phụ thuộc vào $S_T$. Một quyền chọn kiểu Mỹ có thể được thực hiện tại bất kỳ thời điểm nào cho đến $T$; Chương 10 trình bày các bài toán loại này, và @exr:bsm-american-call xét quyền chọn mua kiểu Mỹ.

::: check chk:bsm-market
1. Chứng tỏ rằng một chiến lược với $\xi$ và $\psi$ là hằng số thì tự tài trợ.
2. Một chiến lược giữ một cổ phiếu trên $[0, 1/2)$ và không giữ gì trên $[1/2, 1]$, với $\psi = 0$ và $T = 1$. Chứng tỏ rằng nó không tự tài trợ.
:::
