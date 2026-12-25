---
title: Biến phân và tích phân ngẫu nhiên
source: content/P4-stochastic-processes/11-brownian-paths/08-bpth-variation.md
source_hash: "66fd5735"
translator: agent
reviewed_by: ""
---

P3 chứng minh rằng hầu chắc chắn quỹ đạo có biến phân toàn phần vô hạn trên mọi khoảng (@prop:brown-unbounded-variation). Nhờ tính độc lập của các bước, ta thu được tốc độ tăng chính xác của các tổng. Với $t \ge 0$, đặt
$$ V_n(t) = \sum_{1 \le k \le 2^n t} \big\lvert B_{k 2^{-n}} - B_{(k-1) 2^{-n}} \big\rvert . $$

::: proposition prop:bpth-infinite-variation (Tốc độ tăng của các tổng biến phân) {lean="none: giới hạn của các tổng biến phân cần luật mạnh số lớn dọc theo các mức nhị phân, một lập luận dài mà Lean chưa có"}
Hầu chắc chắn
$$ 2^{-n/2} \, V_n(t) \to \sqrt{\tfrac{2}{\pi}} \; t \qquad \text{với mọi } t \ge 0 . $$
Đặc biệt, hầu chắc chắn quỹ đạo có biến phân toàn phần vô hạn trên mọi khoảng có độ dài dương.
:::

::: proof
Cho $t$ là một bội của $2^{-m}$, và $n \ge m$. Có $2^n t$ số hạng của $2^{-n/2} V_n(t)$, mỗi số hạng có dạng $2^{-n} \lvert Z \rvert$ với các biến độc lập $Z \sim N(0, 1)$. Ta có $\mathbb{E} \lvert Z \rvert = \sqrt{2/\pi}$ và $\operatorname{Var} \lvert Z \rvert = 1 - \frac2\pi$. Vậy tổng có trung bình $\sqrt{2/\pi} \, t$ và phương sai $2^{-n} t (1 - \frac2\pi)$. Theo bất đẳng thức Chebyshev, tổng lệch khỏi trung bình của nó quá $\varepsilon$ với xác suất không vượt quá $2^{-n} t / \varepsilon^2$. Các cận này có tổng theo $n$ hữu hạn, và bổ đề Borel-Cantelli thứ nhất cho giới hạn với $t$ này.

Hầu chắc chắn giới hạn đúng cho mọi $t$ nhị phân cùng một lúc. Với mọi $t \ge 0$ và các số nhị phân $r \le t \le r'$, ta có $V_n(r) \le V_n(t) \le V_n(r')$. Vậy mọi giới hạn của các dãy con của $2^{-n/2} V_n(t)$ nằm giữa $\sqrt{2/\pi} \, r$ và $\sqrt{2/\pi} \, r'$. Cho $r$ và $r'$ dần về $t$.

Một khoảng chứa các thời điểm nhị phân $r < r'$. Các tổng trên những bước từ $r$ đến $r'$ là $V_n(r') - V_n(r)$, tăng như $2^{n/2} \sqrt{2/\pi} \, (r' - r)$ và không bị chặn.
:::

Độ lệch chuẩn của $V_n(1)$ là $\sqrt{1 - 2/\pi} \approx 0.60$ với mọi $n$, trong khi trung bình tăng như $2^{n/2}$. Đó là lý do năm đường cong trong @fig:bpth-variation dồn lại gần nhau.

::: figure fig:bpth-variation {fig=p4-bpth-variation width=1.0 panels=2}
Tổng các giá trị tuyệt đối của số gia trên $[0, 1]$ cho năm quỹ đạo mô phỏng với $2^{20}$ bước, từ các hạt giống numpy $1$ đến $5$. (a) $V_n(1)$ theo thang lôgarit đối với $n$, cùng đường thẳng $\sqrt{2/\pi} \, 2^{n/2}$ nét đứt. (b) Thương $2^{-n/2} V_n(1)$. Với $n \ge 14$, mọi giá trị nằm giữa $0.791$ và $0.805$, và giới hạn là $0.7979$.
:::

Điều này có ý nghĩa gì đối với tích phân? Với $f$ liên tục và $\alpha$ có biến phân bị chặn, tích phân Riemann-Stieltjes $\int f \, d\alpha$ của N3 (@def:bv-rs-integral) tồn tại (@thm:bv-rs-exists). Nó là giới hạn của các tổng $\sum_k f(x_k) (\alpha(t_k) - \alpha(t_{k-1}))$ với mọi cách chọn các điểm $x_k \in [t_{k-1}, t_k]$. Quỹ đạo của $B$ có biến phân vô hạn, và ngay tích phân đơn giản nhất cũng không tồn tại.

::: example ex:bpth-stieltjes (Tích phân của B theo B)
Cho $t > 0$ và $t_k = k t 2^{-n}$, $0 \le k \le 2^n$, và viết $\Delta_k = B_{t_k} - B_{t_{k-1}}$. So sánh các tổng lấy tại đầu mút trái và đầu mút phải,
$$ L_n = \sum_{k=1}^{2^n} B_{t_{k-1}} \Delta_k , \qquad R_n = \sum_{k=1}^{2^n} B_{t_k} \Delta_k . $$
Tổng của chúng là $\sum_k (B_{t_k}^2 - B_{t_{k-1}}^2) = B_t^2$, và hiệu của chúng là $R_n - L_n = \sum_k \Delta_k^2 \to t$ hầu chắc chắn (@thm:brown-quadratic-variation). Vậy hầu chắc chắn
$$ L_n \to \tfrac12 (B_t^2 - t) , \qquad R_n \to \tfrac12 (B_t^2 + t) . $$
Hai giới hạn khác nhau, nên hầu chắc chắn $\int_0^t B \, dB$ không tồn tại như một tích phân Riemann-Stieltjes. Cách chọn điểm có ảnh hưởng, dù phân hoạch mịn đến đâu.
:::

Với một hàm $f$ có đạo hàm liên tục, khó khăn này biến mất. N3 (@thm:bv-parts) lấy tích phân từng phần, và hầu chắc chắn $\int_0^t f \, dB = f(t) B_t - \int_0^t B_s f'(s) \, ds$. Rắc rối bắt đầu khi $f$ gồ ghề như $B$. P6 xây dựng tích phân của các hàm ngẫu nhiên theo $B$. Nó dùng các đầu mút trái, với chúng $L_n$ là một martingale theo $t$ trên lưới, và nó thay biến phân bằng biến phân bậc hai, vốn hữu hạn.

::: check chk:bpth-variation
1. Tìm $\lim_n 2^{-n/2} (V_n(3) - V_n(1))$, hầu chắc chắn.
2. Quỹ đạo có biến phân bậc hai hữu hạn bằng $t$ trên $[0, t]$. Vì sao điều này buộc biến phân phải vô hạn?
3. Tính $\mathbb{E}[L_n]$ và $\mathbb{E}[R_n]$.
:::
