---
title: Bài tập
source: content/P6-stochastic-calculus/11-black-scholes/exercises.md
source_hash: "d626b50f"
translator: agent
reviewed_by: ""
---

::: exercise exr:bsm-parity-check {level=1}
Với $x = K = 100$, $\tau = 1$, $r = 0.05$ và $\sigma = 0.2$, tính giá quyền chọn bán từ @eq:bsm-put với $\Phi(0.35) = 0.636831$ và $\Phi(0.15) = 0.559618$, và kiểm tra rằng $C - P = 100 - 100 e^{-0.05} = 4.8771$.
:::

::: exercise exr:bsm-zero-rate {level=1}
Cho $r = 0$ và $x = K$. Chứng tỏ rằng $C = x (2 \Phi(\frac12 \sigma \sqrt \tau) - 1)$, và rằng $C \le x \sigma \sqrt{\tau} / \sqrt{2 \pi}$. Tính cả hai vế với $x = 100$, $\sigma = 0.2$ và $\tau = 1$.
:::

::: exercise exr:bsm-digital {level=1}
Chứng tỏ rằng giá $e^{-r \tau} \Phi(d_2)$ của quyền chọn mua nhị phân $\mathbf{1}\{S_T > K\}$ bằng $-\partial_K C$, trong đó $C$ là giá quyền chọn mua @eq:bsm-formula xem như một hàm của $K$. Tính nó với các số của Mục 11.1.
:::

::: exercise exr:bsm-binomial {level=1}
Trong cây của @ex:bsm-binomial, tính giá của quyền chọn bán với giá thực hiện $100$ bằng các giá trạng thái và bằng một danh mục sao chép, rồi kiểm tra hệ thức ngang giá $C - P = S_0 - K$ khi lãi suất là $0$.
:::

::: exercise exr:bsm-hedged-portfolio {level=2}
Cho $v \in C^{1,2}([0, T) \times (0, \infty))$ và $X_t = v(t, S_t)$. Dùng công thức Itô để chứng tỏ rằng $dX_t - \partial_x v(t, S_t) \, dS_t = (\partial_t v + \frac12 \sigma^2 S_t^2 \, \partial_{xx} v)(t, S_t) \, dt$. Giả sử biểu thức này bằng $r (X_t - \partial_x v(t, S_t) S_t) \, dt$ với mọi $t < T$, tức là khoản lãi của trái phiếu trên số tiền $X - \partial_x v \, S$. Chứng tỏ rằng $v$ là nghiệm của @eq:bsm-pde tại mọi điểm $(t, x)$, và giải thích giả thiết $S_t$ có mật độ dương trên $(0, \infty)$ được dùng ở đâu.
:::

::: exercise exr:bsm-heat {level=2}
Đặt $v(t, x) = e^{-r \tau} w(\tau, \log x)$ với $\tau = T - t$. Chứng tỏ rằng $v$ là nghiệm của @eq:bsm-pde khi và chỉ khi $\partial_\tau w = \frac12 \sigma^2 \partial_{yy} w + (r - \frac12 \sigma^2) \partial_y w$. Sau đó đặt $w(\tau, y) = u(\tau, y + (r - \frac12 \sigma^2) \tau)$ và chứng tỏ rằng $\partial_\tau u = \frac12 \sigma^2 \partial_{zz} u$, phương trình truyền nhiệt.
:::

::: exercise exr:bsm-put-greeks {level=2}
Dùng @prop:bsm-parity để tìm delta, gamma, vega và theta của quyền chọn bán, và tính chúng với các số của Mục 11.1. Hệ số nào trong số đó giống như của quyền chọn mua?
:::

::: exercise exr:bsm-forward {level=2}
Một hợp đồng kỳ hạn (forward contract) với giá $F$ chi trả $S_T - F$ tại $T$. Dùng @cor:bsm-price để chứng tỏ rằng lúc này nó có giá $0$ khi và chỉ khi $F = s_0 e^{rT}$, tức là $105.13$ với các số của Mục 11.1. Chứng tỏ rằng $(s_0 - K e^{-rT})^+ < C < s_0$ với quyền chọn mua, và đưa ra một chiến lược là một cơ hội kinh doanh chênh lệch giá nếu một quyền chọn mua được bán với giá $p \ge s_0$. Ở đây thị trường có cổ phiếu, trái phiếu và quyền chọn mua, tài sản thứ ba chỉ được giao dịch tại thời điểm $0$, và @def:bsm-arbitrage được mở rộng cho thị trường này.
:::

::: exercise exr:bsm-two-stocks {level=2}
Hai cổ phiếu tuân theo $dS^i = \mu_i S^i \, dt + \sigma_i S^i \, dB$ với cùng một chuyển động Brown $B$, với $i = 1, 2$, trong đó $\sigma_i > 0$ và các giá thị trường của rủi ro là $\theta_i = (\mu_i - r)/\sigma_i$. Giả sử $\theta_1 > \theta_2$. Giữ $1/(\sigma_1 S^1_t)$ cổ phiếu thứ nhất và $-1/(\sigma_2 S^2_t)$ cổ phiếu thứ hai, phần còn lại đặt vào trái phiếu, và $V_0 = 0$. Chứng tỏ rằng giá trị chiết khấu là $(\theta_1 - \theta_2) \int_0^t e^{-ru} \, du$, nên đây là một cơ hội kinh doanh chênh lệch giá. Dùng chứng minh của @prop:bsm-discounted với hai cổ phiếu.
:::

::: exercise exr:bsm-vega-limits {level=2}
Chứng tỏ rằng quyền chọn bán có cùng vega với quyền chọn mua. Suy ra rằng giá quyền chọn bán tăng ngặt theo $\sigma$, từ $(K e^{-r \tau} - x)^+$ khi $\sigma \to 0$ đến $K e^{-r \tau}$ khi $\sigma \to \infty$.
:::

::: exercise exr:bsm-implied-put {level=2}
Cho $p$ là một giá quyền chọn bán với $(K e^{-r \tau} - x)^+ < p < K e^{-r \tau}$. Chứng tỏ rằng có đúng một $\sigma$ cho giá này, và rằng nó là độ biến động ngụ ý của giá quyền chọn mua $p + x - K e^{-r \tau}$. Tìm độ biến động ngụ ý của giá quyền chọn bán $5.5735$ ở Mục 11.5.
:::

::: exercise exr:bsm-log-law {level=2}
Chứng tỏ rằng $\log S_T$ có phân phối chuẩn với trung bình $\log s_0 + (\mu - \frac12 \sigma^2) T$ dưới $\mathbb{P}$ và $\log s_0 + (r - \frac12 \sigma^2) T$ dưới $\mathbb{Q}$, với phương sai $\sigma^2 T$ trong cả hai trường hợp. Tính $\mathbb{P}(S_1 > 100)$ và $\mathbb{Q}(S_1 > 100)$ với $s_0 = 100$, $\mu = 0.1$, $r = 0.05$ và $\sigma = 0.2$.
:::

::: exercise exr:bsm-wrong-vol-gain {level=3}
Một nhà giao dịch bán một quyền chọn mua với giá $C^s$ tính bằng một độ biến động $s > \sigma$, trong khi cổ phiếu có độ biến động $\sigma$. (a) Người đó phòng hộ bằng chiến lược sao chép của @thm:bsm-pde ứng với $\sigma$, bắt đầu từ $C^\sigma$, và đặt $C^s - C^\sigma$ vào trái phiếu. Chứng tỏ rằng khoản lãi của người đó tại $T$ là $e^{rT}(C^s - C^\sigma) > 0$ hầu chắc chắn. (b) Người đó phòng hộ như trong @prop:bsm-wrong-volatility với $s$. Chứng tỏ rằng khoản lãi của người đó $\ge 0$ hầu chắc chắn, và trung bình chiết khấu của nó dưới $\mathbb{Q}$ là $C^s - C^\sigma$.
:::

::: exercise exr:bsm-incomplete {level=3}
Cho $(B^1, B^2)$ là một chuyển động Brown trong $\mathbb{R}^2$ với bộ lọc thông thường của nó, và cho cổ phiếu tuân theo $dS = \mu S \, dt + \sigma S \, dB^1$. Với mỗi $\lambda \in \mathbb{R}$, gọi $\mathbb{Q}_\lambda$ là độ đo có mật độ $\mathcal{E}(-\theta B^1 - \lambda B^2)_T$. Chứng tỏ rằng mỗi $\mathbb{Q}_\lambda$ là một độ đo martingale tương đương. Chứng tỏ rằng $e^{-rT} \mathbb{E}_{\mathbb{Q}_\lambda} \mathbf{1}\{B^2_T > 0\} = e^{-rT} \Phi(-\lambda \sqrt T)$, và suy ra rằng không có chiến lược tự tài trợ nào có giá trị bị chặn mà giá trị cuối là $\mathbf{1}\{B^2_T > 0\}$.
:::

::: exercise exr:bsm-bachelier {level=3}
Trong mô hình Bachelier với lãi suất $0$, $S_t = S_0 + a W_t$ với một hằng số $a > 0$ và một chuyển động Brown $W$ dưới $\mathbb{Q}$. Chứng tỏ rằng quyền chọn mua có giá $\mathbb{E}_{\mathbb{Q}} (S_T - K)^+ = (S_0 - K) \Phi(b) + a \sqrt T \, \varphi(b)$ với $b = (S_0 - K)/(a \sqrt T)$, và giá này là $a \sqrt T / \sqrt{2 \pi}$ tại $K = S_0$. Với $S_0 = 100$, $a = 20$ và $T = 1$, hãy so sánh với @exr:bsm-zero-rate, và tính $\mathbb{Q}(S_1 < 0)$.
:::

::: exercise exr:bsm-american-call {level=4}
Cho $r \ge 0$. Một quyền chọn mua kiểu Mỹ chi trả $(S_\varrho - K)^+$ tại một thời điểm dừng $\varrho \le T$ do người giữ nó chọn. Chứng tỏ rằng $\mathbb{E}_{\mathbb{Q}} e^{-r \varrho} (S_\varrho - K)^+ \le C$ với mọi $\varrho$ như vậy, trong đó $C$ là giá của quyền chọn mua kiểu châu Âu. Vì vậy thực hiện sớm không bao giờ tốt hơn. Dùng @thm:ctm-optional-stopping cho $\widetilde S$ và $e^{-r \varrho} K \ge e^{-rT} K$. Chương 10 trình bày các quyền chọn kiểu Mỹ nói chung.
:::

::: exercise exr:bsm-compute {level=2 compute=true}
Ước lượng giá quyền chọn mua ở Mục 11.1 từ $10000$ lần lấy mẫu $S_1$ dưới $\mathbb{Q}$, trước hết theo cách trực tiếp, rồi với biến kiểm soát (control variate) $e^{-rT} S_T - s_0$, một biến có trung bình $0$. Nêu cả hai ước lượng cùng với sai số chuẩn của chúng và tỉ số của các phương sai. Sau đó tính độ lệch chuẩn của sai số phòng hộ với $n = 12$, $52$ và $252$ thời điểm tái cân bằng, và kiểm tra rằng nó gần bằng một hằng số nhân với $n^{-1/2}$.
:::

::: exercise exr:bsm-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng $\max(s - k, 0) - \max(k - s, 0) = s - k$ với mọi số thực $s$ và $k$, tức là hệ thức ngang giá của các khoản chi trả. Chia thành các trường hợp $k \le s$ và $s \le k$ bằng `le_total`.
:::

## Cùng trao đổi

- Giá của quyền chọn mua không phụ thuộc vào $\mu$. Hai nhà giao dịch bất đồng về tỉ suất sinh lợi trung bình của cổ phiếu vẫn đồng ý về giá. Họ phải đồng ý về điều gì, và vì sao?
- Phép phòng hộ của @thm:bsm-pde được tái cân bằng tại mọi thời điểm. Bảng ở Mục 11.6 cho thấy cái giá của việc chỉ tái cân bằng tại $n$ thời điểm. Một khoản phí cho mỗi lần giao dịch làm tăng thêm điều gì, và khi đó nên chọn $n$ ra sao?
- Thị trường của Mục 11.4 là đầy đủ vì nó có một cổ phiếu cho một chuyển động Brown. Những đặc điểm nào của các thị trường thực tế phá vỡ điều này, và cái gì thay cho giá duy nhất?
- Dự án: sửa `HedgePath` của `examples/P6/blackscholes` để nó phòng hộ với độ biến động $0.25$ trong khi cổ phiếu có độ biến động $0.2$. Kiểm tra rằng khoản lãi dương trên phần lớn các quỹ đạo, sai khác sai số do chỉ tái cân bằng tại $n$ thời điểm. Sau đó chạy nó với `mu` bằng lãi suất, để các quỹ đạo tuân theo $\mathbb{Q}$, và so sánh khoản lãi trung bình trên $10000$ quỹ đạo với $e^{rT}(C^{0.25} - C^{0.2})$, như trong @exr:bsm-wrong-vol-gain.
