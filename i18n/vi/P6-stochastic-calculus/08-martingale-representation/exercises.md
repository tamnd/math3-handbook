---
title: Bài tập
source: content/P6-stochastic-calculus/08-martingale-representation/exercises.md
source_hash: "617193b6"
translator: agent
reviewed_by: ""
---

::: exercise exr:mrep-square {level=1}
Tìm $\mathbb{E}[B_1^2 \mid \mathcal{F}_s]$ và suy ra $B_1^2 = 1 + \int_0^1 2 B_s \, dB_s$ bằng phương pháp của Mục 8.1. Hãy kiểm tra phép đẳng cự: tính $\mathbb{E} \int_0^1 (2 B_s)^2 \, ds$ và $\operatorname{Var} B_1^2$.
:::

::: exercise exr:mrep-exp-integrand {level=1}
Tìm hàm dưới dấu tích phân của $e^{B_1}$ trong @eq:mrep-ito từ $\mathbb{E}[e^{B_1} \mid \mathcal{F}_s]$ và công thức Itô có biến thời gian, không dùng @eq:mrep-exponential. Sau đó làm tương tự cho $e^{\theta B_T}$ với $\theta$ thực và $T > 0$.
:::

::: exercise exr:mrep-second-chaos {level=1}
Cho $f$ là một hàm sơ cấp đối xứng bậc $2$ như trong @eq:mrep-elementary. Từ định nghĩa, hãy chứng tỏ rằng $\mathbb{E} I_2(f)^2 = 2 \lVert f \rVert^2$. Với các khoảng rời nhau $A, C \subseteq [0, 1]$, hãy tìm $I_2(\mathbf{1}_{A \times C} + \mathbf{1}_{C \times A})$, và chứng tỏ rằng $I_2(\mathbf{1}_{[0, 1]^2}) = B_1^2 - 1$ bằng cách cho đường kính dần tới $0$.
:::

::: exercise exr:mrep-hermite-four {level=1}
Tìm $\mathrm{He}_4$ từ @eq:mrep-hermite-recurrence, kiểm tra đẳng thức $\mathbb{E} \mathrm{He}_4(B_1)^2 = 24$ nhờ các mômen $\mathbb{E} B_1^{2k} = (2k - 1)!!$, và chứng tỏ rằng các không điểm của $\mathrm{He}_4$ là $\pm \sqrt{3 \pm \sqrt 6}$.
:::

::: exercise exr:mrep-fourth {level=2}
Tìm hàm dưới dấu tích phân của $B_1^4$ trong @eq:mrep-ito, và kiểm tra phép đẳng cự.
:::

::: exercise exr:mrep-digital-level {level=2}
Cho $a \in \mathbb{R}$ và $F = \mathbf{1}_{\{B_1 > a\}}$. Tìm martingale $\mathbb{E}[F \mid \mathcal{F}_t]$ và hàm dưới dấu tích phân $H$ trong @eq:mrep-ito. Hãy chứng tỏ rằng $\mathbb{E} \int_0^1 H_t^2 \, dt = \Phi(a)(1 - \Phi(a))$ mà không tính tích phân theo $t$.
:::

::: exercise exr:mrep-time-integral {level=2}
Chứng tỏ rằng $\int_0^1 B_s \, ds = \int_0^1 (1 - s) \, dB_s$ bằng công thức Clark-Ocone: áp dụng @thm:mrep-clark-ocone cho các tổng Riemann $F_m = \frac1m \sum_{k=1}^m B_{k/m}$ rồi cho $m \to \infty$. Hãy kiểm tra phương sai $\frac13$.
:::

::: exercise exr:mrep-exp-chaos-theta {level=2}
Cho $T > 0$ và $\theta \in \mathbb{R}$. Tìm khai triển hỗn loạn Wiener của $e^{\theta B_T - \theta^2 T/2}$: các hàm $f_n$, mômen bậc hai của mỗi hỗn loạn Wiener, và tổng của các mômen bậc hai. Với $\theta = T = 1$, đây là @ex:mrep-exp-chaos.
:::

::: exercise exr:mrep-orthogonal {level=2}
Cho $f$ và $g$ là các hàm bậc thang trên $[0, T]$, $X = \int f \, dB$ và $Y = \int g \, dB$, với $V_t = \int_0^t f^2 \, ds$, $W_t = \int_0^t g^2 \, ds$ và $C_t = \int_0^t f g \, ds$. Dùng đẳng thức thứ hai của @eq:mrep-hermite và phép đẳng cự, hãy chứng tỏ bằng quy nạp theo $n + m$ rằng
$$ \mathbb{E} H_n(V_t, X_t) H_m(W_t, Y_t) = \delta_{n m} \, n! \, C_t^n . $$
Vậy các hỗn loạn Wiener có bậc khác nhau trực giao với nhau, mà không cần các tổng sơ cấp của @def:mrep-multiple-integral.
:::

::: exercise exr:mrep-cadlag-local {level=2}
Chứng tỏ rằng mọi martingale địa phương đối với $(\mathcal{F}_t)$ có quỹ đạo càdlàg đều liên tục. Suy ra rằng không có quá trình Poisson $N$ nào có cường độ $1$ đối với $(\mathcal{F}_t)$, tức là không có quá trình thích nghi nào mà các số gia $N_t - N_s$ độc lập với $\mathcal{F}_s$ và có phân phối Poisson với trung bình $t - s$.
:::

::: exercise exr:mrep-two-times {level=2}
Cho $0 < s < t$ và $f \in C^1(\mathbb{R}^2)$ với điều kiện tăng trưởng của @def:mrep-malliavin. Hãy viết công thức Clark-Ocone cho $F = f(B_s, B_t)$ bằng hàm $v$ trong chứng minh của nó. Với $F = B_s B_t$, hãy chứng tỏ rằng $F = s + \int_0^s 2 B_r \, dB_r + \int_s^t B_s \, dB_r$.
:::

::: exercise exr:mrep-coin {level=2}
Trong @ex:mrep-larger, hãy chứng tỏ rằng mọi $F \in L^2(\mathcal{G}_2)$ có dạng $F = F_1 + \xi F_2$ với $F_1, F_2 \in L^2(\mathcal{F}_2)$, và tìm biểu diễn của $F$ thành một hằng số cộng với một tích phân theo $B$ cộng với $\xi$ nhân với một biến của $L^2(\mathcal{F}_1)$. Hãy chứng tỏ rằng $\tau = 1$ trên $\{ \xi = 1 \}$ và $\tau = \infty$ trên $\{ \xi = -1 \}$ là một thời điểm dừng đối với $(\mathcal{G}_t)$ mà không khả đoán.
:::

::: exercise exr:mrep-maximum {level=3}
Đặt $S_t = \max_{u \le t} B_u$. Theo nguyên lý phản xạ, $\mathbb{P}(\max_{u \le r} W_u > y) = 2 \mathbb{P}(W_r > y)$ với một chuyển động Brown $W$ và $y \ge 0$. Hãy chứng tỏ rằng
$$ \mathbb{E}[S_1 \mid \mathcal{F}_t] = S_t + \int_{S_t - B_t}^\infty 2 \Big( 1 - \Phi \Big( \frac{y}{\sqrt{1 - t}} \Big) \Big) \, dy , $$
và rằng hàm dưới dấu tích phân của $S_1$ trong @eq:mrep-ito là $H_t = 2 (1 - \Phi((S_t - B_t)/\sqrt{1 - t}))$. Vì sao quá trình tăng $S$ không để lại số hạng nào?
:::

::: exercise exr:mrep-cube-chaos {level=3}
Tìm các khai triển hỗn loạn Wiener của $B_1^3$ và $B_1^4$ trên $[0, 1]$, và kiểm tra $\mathbb{E} B_1^6 = 15$ và $\operatorname{Var} B_1^4 = 96$ nhờ @eq:mrep-chaos. Tìm lại hàm dưới dấu tích phân của @eq:mrep-cube từ khai triển của $B_1^3$.
:::

::: exercise exr:mrep-product-rule {level=3}
Cho $F$ và $G$ là các biến trụ. Chứng tỏ rằng $F G$ là biến trụ và $D_t(F G) = F D_t G + G D_t F$. Với $\psi \in C^1(\mathbb{R})$ thỏa mãn $\lvert \psi \rvert + \lvert \psi' \rvert \le C e^{C \lvert x \rvert}$ và $F = f(B_{t_1}, \dots, B_{t_n})$ có $\nabla f$ bị chặn, hãy chứng tỏ rằng $\psi(F)$ là biến trụ với $D_t \psi(F) = \psi'(F) D_t F$.
:::

::: exercise exr:mrep-ou {level=4}
Với $F = g(B_1)$, trong đó $g$ tăng không quá mức đa thức, và $u \ge 0$, đặt $P_u F = \int_{\mathbb{R}} g(e^{-u} B_1 + \sqrt{1 - e^{-2u}} \, y) \, \varphi(y) \, dy$, là nửa nhóm Ornstein-Uhlenbeck. Hãy chứng tỏ rằng $P_u \mathrm{He}_n(B_1) = e^{-n u} \mathrm{He}_n(B_1)$, nhờ hàm sinh của các đa thức Hermite. Tiếp theo, cho $B'$ là một chuyển động Brown độc lập với $B$. Cho $F = \exp(X_T - V_T/2)$ với $X = \int f \, dB$ và $f$ là một hàm bậc thang. Gọi $P_u F$ là trung bình theo $B'$ của $F$ được tính từ quỹ đạo $e^{-u} B + \sqrt{1 - e^{-2u}} \, B'$ thay cho $B$. Hãy chứng tỏ rằng $P_u F = \sum_n e^{-n u} I_n(f^{\otimes n})/n!$, tức là $P_u$ nhân hỗn loạn Wiener bậc $n$ với $e^{-n u}$.
:::

::: exercise exr:mrep-compute {level=2 compute=true}
Khai triển của @ex:mrep-exp-chaos cắt sau bậc $n$ có sai số $(\sum_{k > n} 1/k!)^{1/2}$ trong $L^2$. Hãy ước lượng sai số này bằng `CutError` từ $10^6$ giá trị của $B_1$, với $n = 2$, $4$ và $8$, rồi so sánh. Những giá trị nào của $B_1$ mang phần lớn sai số, và điều đó có ý nghĩa gì với mô phỏng tại $n = 8$?
:::

::: exercise exr:mrep-hermite-lean {level=2 lean=true}
Trong Mathlib, `Polynomial.hermite n` là đa thức Hermite của xác suất $\mathrm{He}_n$. Hãy chứng minh trong Lean với Mathlib rằng `Polynomial.hermite 3 = X ^ 3 - 3 * X`.
:::

## Cùng trao đổi

- Chứng minh của @thm:mrep-ito không cho cách nào để tìm hàm dưới dấu tích phân. Những chứng minh nào trong chương này dựng được nó?
- Trong một thị trường được dẫn động bởi một chuyển động Brown, một quyền lợi tài chính bằng một hằng số cộng với một tích phân có thể được sao chép bằng giao dịch. @ex:mrep-larger nói gì về một quyền lợi tài chính mà giá không phản ánh?
- Khai triển hỗn loạn Wiener giống như một chuỗi Fourier. Cái gì đóng vai trò của tần số?
- Dự án: dùng `Conditional` trong `examples/P6/representation` để ước lượng hàm dưới dấu tích phân của $F = \cos(B_1)$ dọc theo một quỹ đạo, và so sánh các tổng trái của nó với $\cos(B_1) - e^{-1/2}$.
