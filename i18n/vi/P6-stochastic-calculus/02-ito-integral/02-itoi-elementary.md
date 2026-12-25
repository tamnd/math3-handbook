---
title: Các quá trình sơ cấp
source: content/P6-stochastic-calculus/02-ito-integral/02-itoi-elementary.md
source_hash: "79e8124a"
translator: agent
reviewed_by: ""
---

Các tổng trái của Mục 2.1 là tích phân của các quá trình bậc thang mà giá trị trên mỗi bước đã biết ở đầu bước. Mục này lấy tích phân các quá trình như vậy theo một martingale $M \in \mathbb{H}^2$ và chứng minh phép đẳng cự mà phép mở rộng ở Mục 2.3 cần đến.

::: definition def:itoi-elementary (Quá trình sơ cấp)
Một **quá trình sơ cấp** là một quá trình có dạng
$$ H_t = \sum_{k=0}^{n-1} \xi_k \mathbf{1}_{(t_k, t_{k+1}]}(t), $$ {#eq:itoi-elementary}
trong đó $0 \le t_0 < t_1 < \dots < t_n$ và mỗi $\xi_k$ là một biến ngẫu nhiên bị chặn, $\mathcal{F}_{t_k}$-đo được. Với một quá trình liên tục $M$, tích phân của $H$ theo $M$ là quá trình
$$ (H \cdot M)_t = \sum_{k=0}^{n-1} \xi_k (M_{t \wedge t_{k+1}} - M_{t \wedge t_k}). $$ {#eq:itoi-elementary-integral}
:::

Một quá trình sơ cấp là đo được lũy tiến: trên $[0, t] \times \Omega$, mỗi số hạng với $t_k < t$ là tích của hàm Borel $\mathbf{1}_{(t_k \wedge t, t_{k+1} \wedge t]}$ của $s$ và biến $\mathcal{F}_t$-đo được $\xi_k$, và các số hạng khác bằng $0$. Một điểm thêm vào phân hoạch tách một số hạng thành hai số hạng có cùng $\xi_k$, và điều này không làm thay đổi @eq:itoi-elementary-integral. Hai quá trình sơ cấp có một phân hoạch chung, nên các quá trình sơ cấp lập thành một không gian vectơ, và $H \cdot M$ tuyến tính theo $H$ và theo $M$.

::: proposition prop:itoi-elementary-isometry (Phép đẳng cự cho các quá trình sơ cấp)
Cho $M \in \mathbb{H}^2$ và cho $H$ là một quá trình sơ cấp. Khi đó $H \cdot M \in \mathbb{H}^2$, và với mọi $N \in \mathbb{H}^2$
$$ \langle H \cdot M, N \rangle_t = \int_0^t H_s \, d\langle M, N \rangle_s . $$ {#eq:itoi-elementary-covariation}
Nói riêng, $\langle H \cdot M \rangle = \int_0^{\cdot} H_s^2 \, d\langle M \rangle_s$, và
$$ \mathbb{E} (H \cdot M)_\infty^2 = \mathbb{E} \int_0^\infty H_s^2 \, d\langle M \rangle_s . $$ {#eq:itoi-elementary-isometry}
:::

::: proof
Do tính tuyến tính, với khẳng định thứ nhất và với @eq:itoi-elementary-covariation, chỉ cần xét một số hạng $Y_t = \xi (M_{t \wedge b} - M_{t \wedge a})$ với $a < b$ và $\xi$ bị chặn, $\mathcal{F}_a$-đo được.

*$Y$ là một martingale.* Cho $s < t$. Nếu $s \ge a$, thì $\xi$ là $\mathcal{F}_s$-đo được, $M_{t \wedge a} = M_{s \wedge a}$, và $\mathbb{E}[M_{t \wedge b} - M_{s \wedge b} \mid \mathcal{F}_s] = 0$ vì quá trình được dừng $M^b$ là một martingale (@thm:ctm-optional-stopping). Vậy $\mathbb{E}[Y_t - Y_s \mid \mathcal{F}_s] = 0$. Nếu $s < a$, thì $Y_s = 0$. Với $t \le a$ ta cũng có $Y_t = 0$, và với $t > a$, trường hợp thứ nhất với $s = a$ cho $\mathbb{E}[Y_t \mid \mathcal{F}_a] = Y_a = 0$, nên $\mathbb{E}[Y_t \mid \mathcal{F}_s] = 0$. Với $|\xi| \le C$ ta có $Y_t^2 \le 2C^2 (M_{t \wedge b}^2 + M_{t \wedge a}^2)$, và $\mathbb{E} M_{t \wedge b}^2 \le \mathbb{E} M_\infty^2$ theo bất đẳng thức Jensen cho kỳ vọng có điều kiện. Vì $Y_0 = 0$, ta được $Y \in \mathbb{H}^2$.

*Biến phân bậc hai chéo.* Theo @prop:qvs-covariation-properties, phần 2, $\langle Y, N \rangle_t$ là giới hạn theo xác suất của các tổng $\sum_j (Y_{s_{j+1}} - Y_{s_j})(N_{s_{j+1}} - N_{s_j})$ trên các phân hoạch của $[0, t]$ có đường kính dần tới $0$. Lấy các phân hoạch chứa $a \wedge t$ và $b \wedge t$. Các số gia của $Y$ triệt tiêu ở ngoài $[a \wedge t, b \wedge t]$ và bằng $\xi$ nhân với các số gia của $M$ ở trong, nên tổng này bằng $\xi$ nhân với tổng các tích của $M$ và $N$ trên $[a \wedge t, b \wedge t]$. Nó dần tới $\xi (\langle M, N \rangle_{t \wedge b} - \langle M, N \rangle_{t \wedge a}) = \int_0^t \xi \mathbf{1}_{(a, b]}(s) \, d\langle M, N \rangle_s$. Cộng theo các số hạng của $H$, ta được @eq:itoi-elementary-covariation.

*Móc và phép đẳng cự.* Với $N = M$, @eq:itoi-elementary-covariation và tính đối xứng của biến phân bậc hai chéo cho $\langle M, H \cdot M \rangle = \int H \, d\langle M \rangle$. Với $N = H \cdot M$, nó cho $\langle H \cdot M \rangle = \int H \, d\langle M, H \cdot M \rangle = \int H^2 \, d\langle M \rangle$, vì độ đo $d \int_0^s H \, d\langle M \rangle$ có mật độ $H$ đối với $d\langle M \rangle$. Cuối cùng, @prop:qvs-h2-bracket cho $\mathbb{E} (H \cdot M)_\infty^2 = \mathbb{E} \langle H \cdot M \rangle_\infty$, tức là @eq:itoi-elementary-isometry.
:::

Với $M = B$, phép đẳng cự là một phép tính trực tiếp. Với $\Delta_k = B(t_{k+1}) - B(t_k)$,
$$ \mathbb{E} \Bigl( \sum_k \xi_k \Delta_k \Bigr)^2 = \sum_k \mathbb{E} \xi_k^2 (t_{k+1} - t_k), $$ {#eq:itoi-elementary-brownian}
vì với $j < k$, biến $\xi_j \xi_k \Delta_j$ là $\mathcal{F}_{t_k}$-đo được và $\Delta_k$ độc lập với $\mathcal{F}_{t_k}$, có trung bình $0$. Chứng minh dùng việc $\xi_k$ đã biết ở đầu trái của bước tương ứng. Một bậc có độ cao phụ thuộc vào tương lai làm mất tính chất martingale. Với $\xi = \operatorname{sgn}(B_1 - B_{1/2})$ trên $(1/2, 1]$, tích phân bằng $|B_1 - B_{1/2}|$, và trung bình không còn là $0$ mà là $1/\sqrt{\pi}$.

::: example ex:itoi-elementary (Một chiến lược đi theo dấu)
Cho $H = \mathbf{1}_{(0, 1/2]} + \operatorname{sgn}(B_{1/2}) \mathbf{1}_{(1/2, 1]}$. Khi đó $(H \cdot B)_1 = B_{1/2} + \operatorname{sgn}(B_{1/2})(B_1 - B_{1/2})$, và @eq:itoi-elementary-brownian cho $\mathbb{E} (H \cdot B)_1^2 = 1/2 + 1/2 = 1$. Thật ra $(H \cdot B)_1$ có phân phối $N(0, 1)$: khi biết $\mathcal{F}_{1/2}$, số hạng thứ hai là $\pm (B_1 - B_{1/2})$, có phân phối $N(0, 1/2)$ với mỗi dấu và độc lập với $\mathcal{F}_{1/2}$. Vì $|H| = 1$ trên $(0, 1]$, móc của $H \cdot B$ ở đó là $t$, và đặc trưng Lévy trong Chương 4 cho thấy $H \cdot B$ là một chuyển động Brown trên $[0, 1]$. @fig:itoi-elementary vẽ một quỹ đạo.
:::

::: figure fig:itoi-elementary {fig=p6-itoi-elementary width=0.95}
(a) Quá trình sơ cấp $H = \mathbf{1}_{(0, 1/2]} + \operatorname{sgn}(B_{1/2}) \mathbf{1}_{(1/2, 1]}$ trên một quỹ đạo với $B_{1/2} < 0$. (b) Quỹ đạo $B$ và tích phân $H \cdot B$, đi theo $B$ cho đến $1/2$, rồi đi theo ảnh gương của quỹ đạo này qua mức $B_{1/2}$ sau $1/2$.
:::

::: check chk:itoi-elementary
1. Tính $\mathbb{E} (H \cdot B)_3^2$ với $H = 2 \cdot \mathbf{1}_{(0, 1]} - \mathbf{1}_{(1, 3]}$.
2. Cho $H = \xi \mathbf{1}_{(1, 2]}$ với $\xi$ bị chặn và $\mathcal{F}_1$-đo được. Tìm $\langle H \cdot B \rangle_t$ với $t \ge 0$.
:::
