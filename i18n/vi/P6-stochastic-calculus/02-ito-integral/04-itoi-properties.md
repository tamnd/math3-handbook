---
title: Các tính chất của tích phân
source: content/P6-stochastic-calculus/02-ito-integral/04-itoi-properties.md
source_hash: "57ed5372"
translator: agent
reviewed_by: ""
---

Đặc trưng @eq:itoi-characterization biến mỗi quy tắc tính thành một khẳng định về các biến phân bậc hai chéo. Hai quá trình trong $\mathbb{H}^2$ có cùng biến phân bậc hai chéo với mọi $N$ thì bằng nhau, do tính duy nhất trong @thm:itoi-integral.

::: proposition prop:itoi-stopping (Các quy tắc cho tích phân)
Cho $M, N \in \mathbb{H}^2$, $H \in L^2(M)$, $K \in L^2(N)$, và cho $\tau$ là một thời điểm dừng.

1. $H \cdot M$ tuyến tính theo $H$, và $H \cdot (M + M') = H \cdot M + H \cdot M'$ với $M' \in \mathbb{H}^2$ và $H \in L^2(M) \cap L^2(M')$.
2. $\langle H \cdot M, K \cdot N \rangle_t = \int_0^t H_s K_s \, d\langle M, N \rangle_s$.
3. $(H \cdot M)^\tau = H \cdot M^\tau = (H \mathbf{1}_{[0, \tau]}) \cdot M$.
:::

::: proof
(1) Tính tuyến tính theo $H$ là một phần của @cor:itoi-isometry. Xét như các độ đo, $\langle M + M' \rangle \le 2 \langle M \rangle + 2 \langle M' \rangle$, vì $2 \langle M \rangle + 2 \langle M' \rangle - \langle M + M' \rangle = \langle M - M' \rangle$ là một quá trình tăng. Vậy $H \in L^2(M + M')$, và $H \cdot M + H \cdot M'$ thỏa mãn @eq:itoi-characterization với $M + M'$ vì biến phân bậc hai chéo là song tuyến tính.

(2) Các tích phân tồn tại theo @thm:qvs-kunita-watanabe. Theo @eq:itoi-characterization cho $K \cdot N$ và tính đối xứng của biến phân bậc hai chéo, $\langle M, K \cdot N \rangle = \int K \, d\langle M, N \rangle$. Khi đó, áp dụng @eq:itoi-characterization cho $H \cdot M$, với $K \cdot N$ thay cho $N$, ta được
$$ \langle H \cdot M, K \cdot N \rangle_t = \int_0^t H_s \, d\Bigl( \int_0^s K_r \, d\langle M, N \rangle_r \Bigr) = \int_0^t H_s K_s \, d\langle M, N \rangle_s . $$

(3) Quá trình $\mathbf{1}_{[0, \tau]}(t) = \mathbf{1}_{\{t \le \tau\}}$ là giới hạn từng điểm của các quá trình thích nghi liên tục $1 - \min(1, n(t - \tau)^+)$. Các quá trình này đo được lũy tiến theo @prop:qvs-continuous-progressive, phần 1, nên giới hạn đo được lũy tiến, và $H \mathbf{1}_{[0, \tau]} \in L^2(M)$. Vì $\langle M^\tau \rangle = \langle M \rangle^\tau$, ta cũng có $H \in L^2(M^\tau)$. Chứng minh của @thm:itoi-integral đã cho thấy $\langle Y^\tau, N \rangle = \langle Y, N \rangle^\tau$ với $Y, N \in \mathbb{H}^2$. Vậy với mọi $N \in \mathbb{H}^2$, ba quá trình có biến phân bậc hai chéo
$$ \langle (H \cdot M)^\tau, N \rangle_t = \int_0^{t \wedge \tau} H_s \, d\langle M, N \rangle_s = \int_0^t H_s \mathbf{1}_{[0, \tau]}(s) \, d\langle M, N \rangle_s = \int_0^t H_s \, d\langle M^\tau, N \rangle_s . $$
Cả ba đều thuộc $\mathbb{H}^2$, nên chúng bằng nhau.
:::

Tích phân cũng có tính kết hợp. Nếu $H \in L^2(M)$ và $K$ là một quá trình đo được lũy tiến với $KH \in L^2(M)$, thì $K \in L^2(H \cdot M)$, vì $\mathbb{E} \int K^2 \, d\langle H \cdot M \rangle = \mathbb{E} \int K^2 H^2 \, d\langle M \rangle$, và
$$ K \cdot (H \cdot M) = (KH) \cdot M . $$ {#eq:itoi-associativity}
@exr:itoi-associativity chứng minh điều này bằng cùng phương pháp. Trong ký hiệu vi phân, @eq:itoi-associativity nói rằng $dY = H \, dM$ kéo theo $K \, dY = KH \, dM$.

::: example ex:itoi-stopping (Dừng một tích phân của $B$)
Cho $\tau = \inf \{ t : |B_t| = 1 \} \wedge 1$ và $H = B \mathbf{1}_{[0, 1]}$. Theo @prop:itoi-stopping (3), dừng tích phân $(H \cdot B^1)$ tại $\tau$ cho cùng một quá trình với việc lấy tích phân của $B \mathbf{1}_{[0, \tau]}$. Theo (2), móc của nó là $\int_0^{t \wedge \tau} B_s^2 \, ds$, và phép đẳng cự cho
$$ \mathbb{E} \Bigl( \int_0^\tau B_s \, dB_s \Bigr)^2 = \mathbb{E} \int_0^\tau B_s^2 \, ds \le \mathbb{E} \tau \le 1 . $$
Ở đây, Mục 2.5 cho thấy $\int_0^\tau B \, dB = (B_\tau^2 - \tau)/2$. @fig:itoi-stopping vẽ tích phân được dừng trên một quỹ đạo, tính theo cả hai cách.
:::

::: figure fig:itoi-stopping {fig=p6-itoi-stopping width=0.95}
(a) Một quỹ đạo của $B$ trên $[0, 1]$ và thời điểm $\tau$ mà $|B|$ lần đầu đạt tới $1$. (b) Tích phân $\int_0^t B \, dB$ (màu xám), tích phân được dừng $(\int_0^{\cdot} B \, dB)^\tau$, và tích phân của $B \mathbf{1}_{[0, \tau]}$ (nét đứt); hai tích phân sau trùng nhau.
:::

Quy tắc (2) với $N = M$ và $K = H$ cho $\langle H \cdot M \rangle = \int H^2 \, d\langle M \rangle$. Cùng với @prop:qvs-h2-bracket và đẳng thức phân cực, nó cũng cho phép đẳng cự cho hai tích phân. Cho $H \in L^2(M)$ và $K \in L^2(N)$, và viết $X = H \cdot M$, $Y = K \cdot N$. Các quá trình $X + Y$ và $X - Y$ thuộc $\mathbb{H}^2$, đồng thời $4 XY = (X + Y)^2 - (X - Y)^2$ và $4 \langle X, Y \rangle = \langle X + Y \rangle - \langle X - Y \rangle$. Vậy @prop:qvs-h2-bracket và quy tắc (2) cho
$$ \mathbb{E} \bigl[ (H \cdot M)_\infty (K \cdot N)_\infty \bigr] = \mathbb{E} \int_0^\infty H_s K_s \, d\langle M, N \rangle_s . $$ {#eq:itoi-polarized}
Vế phải hữu hạn theo @thm:qvs-kunita-watanabe và bất đẳng thức Cauchy-Schwarz. Nói riêng, hai tích phân theo cùng một $M$ không tương quan khi $HK = 0$, và hai tích phân theo các martingale với $\langle M, N \rangle = 0$ luôn không tương quan.

::: example ex:itoi-correlated (Các chuyển động Brown tương quan)
Cho $B$ và $B'$ là hai chuyển động Brown độc lập sao cho các số gia của cặp $(B, B')$ sau thời điểm $s$ độc lập với $\mathcal{F}_s$, và cho $-1 \le \rho \le 1$. Quá trình $W = \rho B + \sqrt{1 - \rho^2} \, B'$ là một quá trình Gauss liên tục có trung bình $0$ và hiệp phương sai $(\rho^2 + 1 - \rho^2) \min(s, t) = \min(s, t)$, nên nó là một chuyển động Brown. Tích $B B'$ là một martingale: với $s < t$,
$$ B_t B'_t - B_s B'_s = B_s (B'_t - B'_s) + B'_s (B_t - B_s) + (B_t - B_s)(B'_t - B'_s) , $$
và mỗi số hạng có trung bình có điều kiện $0$ khi biết $\mathcal{F}_s$; với số hạng cuối, đó là vì hai số gia độc lập và có trung bình $0$. Vậy $(B \pm B')^2 - 2t = (B^2 - t) + (B'^2 - t) \pm 2 B B'$ là các martingale, $\langle B + B' \rangle = \langle B - B' \rangle$, và $\langle B, B' \rangle = 0$ theo @def:qvs-covariation. Do tính song tuyến tính, $\langle B, W \rangle_t = \rho t$. Bây giờ @eq:itoi-polarized cho các quá trình được dừng $B^1$ và $W^1$ dẫn đến
$$ \mathbb{E} \Bigl[ W_1 \int_0^1 s \, dB_s \Bigr] = \rho \int_0^1 s \, ds = \frac{\rho}{2} , \qquad \mathbb{E} \Bigl[ \int_0^1 s \, dB_s \int_0^1 (1 - s) \, dW_s \Bigr] = \rho \int_0^1 s (1 - s) \, ds = \frac{\rho}{6} . $$
Với $\rho = 1$, $W = B$, và số thứ hai $1/6$ là tích trong của hai hàm dưới dấu tích phân $s$ và $1 - s$ trong $L^2[0, 1]$, như trong Mục 2.6. Với $\rho = 0$, cả hai số đều bằng $0$, dù các hàm dưới dấu tích phân không trực giao.
:::

::: check chk:itoi-properties
1. Tìm $\langle B \cdot B^1 \rangle_t$ với $0 \le t \le 1$.
2. Tìm $\langle H \cdot B^1, K \cdot B^1 \rangle_1$ với $H_s = 1$ và $K_s = s$.
:::
