---
title: Bài tập
source: content/P6-stochastic-calculus/02-ito-integral/exercises.md
source_hash: "19c9c1a2"
translator: agent
reviewed_by: ""
---

::: exercise exr:itoi-parts {level=1}
Chứng minh rằng $\int_0^t s \, dB_s = t B_t - \int_0^t B_s \, ds$. Dùng các tổng trái cho tích phân và đẳng thức $t_{k+1} B(t_{k+1}) - t_k B(t_k) = t_k \Delta_k + B(t_{k+1})(t_{k+1} - t_k)$.
:::

::: exercise exr:itoi-mean-square {level=1}
Chứng minh rằng $\mathbb{E} (\int_0^1 B_s \, dB_s)^2 = 1/2$ theo hai cách: bằng phép đẳng cự, và bằng @eq:itoi-bdb cùng các mômen của $B_1$.
:::

::: exercise exr:itoi-elementary-martingale {level=1}
Cho $a < b$ và cho $\xi$ là $\mathcal{F}_a$-đo được với $\mathbb{E} \xi^2 < \infty$. Chứng minh rằng $Y_t = \xi (B_{t \wedge b} - B_{t \wedge a})$ là một martingale với $\mathbb{E} Y_t^2 = \mathbb{E} \xi^2 \, (t \wedge b - t \wedge a)$, dù $\xi$ không nhất thiết bị chặn.
:::

::: exercise exr:itoi-stopped-indicator {level=1}
Cho $\tau$ là một thời điểm dừng với $\tau \le T$, trong đó $T$ là một hằng số. Chứng minh rằng $\int_0^T \mathbf{1}_{[0, \tau]}(s) \, dB_s = B_\tau$, và suy ra $\mathbb{E} B_\tau = 0$ và $\mathbb{E} B_\tau^2 = \mathbb{E} \tau$.
:::

::: exercise exr:itoi-uniqueness {level=2}
1. Chứng minh rằng $H \cdot M$ cũng là $X \in \mathbb{H}^2$ duy nhất thỏa mãn @eq:itoi-riesz. Vậy chỉ riêng đẳng thức này đã xác định tích phân.
2. Chứng minh rằng chỉ cần đòi hỏi @eq:itoi-characterization với mọi $N$ trong một tập con trù mật của $\mathbb{H}^2$.
:::

::: exercise exr:itoi-associativity {level=2}
Chứng minh @eq:itoi-associativity: với $M \in \mathbb{H}^2$, $H \in L^2(M)$ và $K$ đo được lũy tiến có $KH \in L^2(M)$, hãy chỉ ra rằng $K \cdot (H \cdot M) = (KH) \cdot M$.
:::

::: exercise exr:itoi-cube {level=2}
Dùng các tổng trái, chứng minh rằng $\int_0^t B_s^2 \, dB_s \ne B_t^3/3$, và tìm hiệu của chúng. Dùng $b^3 - a^3 = 3a^2(b - a) + 3a(b - a)^2 + (b - a)^3$.
:::

::: exercise exr:itoi-exp-variance {level=2}
Tìm phân phối của $\int_0^1 e^s \, dB_s$, và tính phương sai của nó đến bốn chữ số thập phân.
:::

::: exercise exr:itoi-sign {level=2}
Chứng minh rằng $\mathbb{E} (\int_0^t \operatorname{sgn}(B_s) \, dB_s)^2 = t$. Vì sao $\operatorname{sgn}(B)$ thuộc $L^2(B^t)$, dù nó không liên tục?
:::

::: exercise exr:itoi-strat-bb {level=2}
Suy ra $\int_0^t B_s \circ dB_s = B_t^2/2$ từ @def:itoi-stratonovich và @eq:itoi-bdb, và tính $\int_0^t B_s^2 \circ dB_s$ bằng @exr:itoi-cube.
:::

::: exercise exr:itoi-ou-covariance {level=2}
Suy ra @eq:itoi-ou-covariance từ @eq:itoi-wiener-covariance. Sau đó chứng minh rằng $\operatorname{Cov}(X_s, X_t) \to e^{-|t - s|}/2$ khi $s, t \to \infty$ với $t - s$ cố định.
:::

::: exercise exr:itoi-stopping-elementary {level=2}
Chứng minh $(H \cdot M)^\tau = H \cdot M^\tau$ với một quá trình sơ cấp $H$, trực tiếp từ @eq:itoi-elementary-integral.
:::

::: exercise exr:itoi-dyadic-as {level=3}
Cho $L_n$ là tổng trái của $\int_0^1 B \, dB$ trên phân hoạch nhị phân gồm $2^n$ đoạn. Chứng minh rằng $L_n \to (B_1^2 - 1)/2$ hầu chắc chắn, bằng bất đẳng thức Chebyshev và bổ đề Borel-Cantelli.
:::

::: exercise exr:itoi-lambda-point {level=3}
Cho $0 \le \lambda \le 1$, và đặt $S_n = \sum_k B(t_k + \lambda (t_{k+1} - t_k)) \Delta_k$. Chứng minh rằng $S_n \to (B_t^2 - t)/2 + \lambda t$ trong $L^2$ khi đường kính dần tới $0$.
:::

::: exercise exr:itoi-random-interval {level=3}
Cho $\sigma \le \tau \le T$ là các thời điểm dừng, với $T$ là một hằng số. Chứng minh rằng $\int_0^T \mathbf{1}_{(\sigma, \tau]}(s) \, dB_s = B_\tau - B_\sigma$, và $\mathbb{E}(B_\tau - B_\sigma)^2 = \mathbb{E}(\tau - \sigma)$.
:::

::: exercise exr:itoi-finite-variation-needed {level=4}
Cho $g$ là một hàm liên tục trên $[0, 1]$, và cho $\pi_n$ là các phân hoạch nhị phân $t_k = k 2^{-n}$. Giả sử $T_n f = \sum_k f(t_k)(g(t_{k+1}) - g(t_k))$ hội tụ với mọi hàm liên tục $f$. Chứng minh rằng $g$ có biến phân hữu hạn. Vậy cách làm của Stieltjes không thể lấy tích phân mọi hàm liên tục $f$ theo một quỹ đạo Brown.
:::

::: exercise exr:itoi-three-sums-mc {level=2 compute=true}
Lấy mẫu $1000$ quỹ đạo trên $[0, 1]$, và tính ba tổng của Mục 2.1 với $n = 10$, $100$ và $1000$. Nêu các trung bình và độ lệch chuẩn của $L_n$, $M_n$ và $R_n$, và so sánh với các giá trị chính xác $\operatorname{Var} L_n = (n - 1)/(2n)$, $\operatorname{Var} M_n = (2n + 1)/(4n)$ và $\operatorname{Var} R_n = (n + 3)/(2n)$ trên $[0, 1]$.
:::

::: exercise exr:itoi-discrete-ito {level=2 lean=true}
Với một dãy số thực $B_0, B_1, \dots$, hãy dùng Mathlib để chứng minh trong Lean công thức Itô rời rạc
$$ \sum_{k < n} B_k (B_{k+1} - B_k) = \frac{B_n^2 - B_0^2}{2} - \sum_{k < n} \frac{(B_{k+1} - B_k)^2}{2} . $$
:::

## Cùng trao đổi

- Trong tài chính, tiền cược phải được chọn trước khi giá thay đổi. Tổng nào trong ba tổng của Mục 2.1 mô hình hóa một khoản lãi giao dịch, và vì sao?
- Một nhà vật lý mô hình hóa một mạch điện có nhiễu bằng nhiễu trơn rồi cho nhiễu dần tới nhiễu trắng. Theo @thm:itoi-wong-zakai, phương trình giới hạn nên dùng tích phân nào?
- Dự án: với bộ lấy mẫu chính xác của `examples/P6/itointegral`, ước lượng $\mathbb{E} \int_0^1 X_s^2 \, ds$ cho quá trình Ornstein-Uhlenbeck xuất phát từ $1$, và so sánh với tích phân tính từ trung bình và phương sai của @ex:itoi-ou.
