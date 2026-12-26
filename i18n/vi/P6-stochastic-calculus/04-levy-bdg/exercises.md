---
title: Bài tập
source: content/P6-stochastic-calculus/04-levy-bdg/exercises.md
source_hash: "def4c40b"
translator: agent
reviewed_by: ""
---

::: exercise exr:bdg-sgn-pair {level=1}
Cho $B$ là một chuyển động Brown trong $\mathbb{R}$ xuất phát từ $0$, và $Y = \int \operatorname{sgn}(B) \, dB$ như trong @eq:bdg-sgn. Dùng @thm:bdg-levy để chứng minh rằng $Y$ là một chuyển động Brown, và tính $\langle B, Y \rangle_t$. Chứng minh rằng $\mathbb{E} \langle B, Y \rangle_t = 0$ nhưng $\langle B, Y \rangle_t \ne 0$ với xác suất dương, và kết luận rằng $(B, Y)$ không phải là một chuyển động Brown trong $\mathbb{R}^2$.
:::

::: exercise exr:bdg-sum {level=1}
Cho $(B^1, B^2)$ là một chuyển động Brown trong $\mathbb{R}^2$ xuất phát từ $0$. Dùng @thm:bdg-levy để chứng minh rằng $X = (B^1 + B^2)/\sqrt2$ và $Y = (B^1 - B^2)/\sqrt2$ là các chuyển động Brown, và rằng cặp $(X, Y)$ là một chuyển động Brown trong $\mathbb{R}^2$.
:::

::: exercise exr:bdg-exp-clock {level=1}
Cho $M_t = \int_0^t e^s \, dB_s$. Tính $\langle M \rangle_t$ và nghịch đảo $\tau_s$ của nó theo @eq:bdg-clock. Viết $M_t = W_{\langle M \rangle_t}$ với chuyển động Brown $W$ của @thm:bdg-dds, và tìm phân phối của $M_t$.
:::

::: exercise exr:bdg-sup-four {level=1}
Dùng @cor:ctm-maximum và phép co giãn để chứng minh rằng $\mathbb{E} \sup_{s \le 4} B_s = 2 \sqrt{2/\pi} = 1.5958$. Trung bình mẫu $1.6029$, với sai số chuẩn $0.0038$, của @ex:bdg-sup-values có phù hợp với giá trị này không?
:::

::: exercise exr:bdg-bracket-square {level=2}
Cho $M$ là một martingale liên tục với $M_0 = 0$ và $\langle M \rangle_t = t^2$. Chứng minh rằng $M_t = W_{t^2}$ với một chuyển động Brown $W$, và rằng $M_t$ có phân phối chuẩn với trung bình $0$ và phương sai $t^2$. Tìm một tích phân ngẫu nhiên $\int_0^t H_s \, dB_s$ có móc này.
:::

::: exercise exr:bdg-rotation {level=2}
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$ xuất phát từ $0$.

1. Chứng minh @prop:bmc-rotation bằng @thm:bdg-levy: với một ma trận trực giao $Q$ cỡ $d \times d$, $QB$ là một chuyển động Brown.
2. Cho $(O_s)$ là một quá trình đo được lũy tiến có giá trị là các ma trận trực giao cỡ $d \times d$. Chứng minh rằng $X_t = \int_0^t O_s \, dB_s$, với các thành phần $X^i = \sum_k \int O^{ik} \, dB^k$, là một chuyển động Brown trong $\mathbb{R}^d$.
3. Với $d = 2$, cho $O_s$ là phép quay góc $B^1_s$. $X$ có phải là một chuyển động Brown không? $X$ có bằng $B$ không?
:::

::: exercise exr:bdg-cauchy-map {level=2}
Cho $f(z) = (z - i)/(z + i)$.

1. Chứng minh rằng $f$ giải tích trên nửa mặt phẳng trên $H$ và ánh xạ nó một-một lên hình tròn đơn vị mở $D$. Chứng minh thêm rằng $f(i) = 0$ và $f$ ánh xạ đường thẳng thực lên đường tròn đơn vị bỏ đi điểm $1$.
2. Cho $Z$ là một chuyển động Brown phức xuất phát từ $i$, và $T$ là thời điểm nó thoát khỏi $H$. Hàm $f$ không giải tích trên toàn bộ $\mathbb{C}$, nên không áp dụng được ngay @thm:bdg-conformal như đã phát biểu. Hãy theo chứng minh của nó với quá trình được dừng $f(Z_{t \wedge T})$, và dùng phần 2 của @exr:bdg-finite-clock để viết $f(Z_{t \wedge T}) = W_{A_{t \wedge T}}$ với một chuyển động Brown phức $W$ xuất phát từ $0$. Suy ra rằng $f(Z_T)$ là điểm mà tại đó $W$ thoát khỏi $D$, và điểm này phân phối đều trên đường tròn theo @prop:bmc-rotation.
3. Suy ra rằng $Z_T$ có mật độ Cauchy $1/(\pi (1 + x^2))$, như trong @prop:bdg-cauchy-exit.
:::

::: exercise exr:bdg-p-two {level=2}
Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$, và $\tau$ là một thời điểm dừng. Chứng minh $\mathbb{E} \langle M \rangle_\tau \le \mathbb{E} (M^*_\tau)^2 \le 4 \, \mathbb{E} \langle M \rangle_\tau$, tức trường hợp $p = 2$ của @thm:bdg-bdg với các hằng số của @eq:bdg-two. Hãy bắt đầu với $M^\tau$ bị chặn và có móc bị chặn, rồi dùng bất đẳng thức Doob @eq:qvs-doob-infinity và @prop:qvs-h2-bracket.
:::

::: exercise exr:bdg-lil {level=2}
Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$ và $\langle M \rangle_\infty = \infty$ hầu chắc chắn. Dùng @thm:bdg-dds và @thm:bpth-lil để chứng minh rằng hầu chắc chắn
$$ \limsup_{t \to \infty} \frac{M_t}{\sqrt{2 \langle M \rangle_t \log \log \langle M \rangle_t}} = 1 . $$
Áp dụng điều này cho $M_t = \int_0^t e^s \, dB_s$.
:::

::: exercise exr:bdg-sup-abs-t {level=2}
Chứng minh rằng $\mathbb{E} \sup_{s \le t} \lvert B_s \rvert = \sqrt{\pi t/2}$ với $t > 0$. Dùng @prop:bdg-sup-abs và @thm:brown-invariance.
:::

::: exercise exr:bdg-poisson {level=2}
Cho $N$ là một quá trình Poisson có cường độ $1$, và $M_t = N_t - t$. Theo @prop:qvs-poisson-brackets, $M$ và $M_t^2 - t$ là các martingale. Chứng minh theo hai cách rằng $M$ không phải là một chuyển động Brown: bằng các quỹ đạo, và bằng phân phối của $M_1$, biến chỉ nhận giá trị trong $\{-1, 0, 1, 2, \dots\}$. Giả thiết nào của @thm:bdg-levy không được thỏa mãn?
:::

::: exercise exr:bdg-integral-ui {level=2}
Cho $H$ là một quá trình đo được lũy tiến với $\mathbb{E} (\int_0^\infty H_s^2 \, ds)^{1/2} < \infty$.

1. Chứng minh rằng $M = \int H \, dB$ là một martingale khả tích đều trên $[0, \infty)$.
2. Cho $\xi \ge 1$ là một biến $\mathcal{F}_0$-đo được với $\mathbb{P}(\xi > x) = x^{-3/4}$ khi $x \ge 1$, và $H_s = \mathbf{1}_{\{s \le \xi\}}$. Chứng minh rằng $M$ khả tích đều, nhưng $\mathbb{E} \langle M \rangle_\infty = \infty$, nên $M$ không thuộc $\mathbb{H}^2$.
:::

::: exercise exr:bdg-upper-constant {level=3}
Cho $p \ge 2$.

1. Hoàn tất chứng minh của @eq:bdg-ito-bound. Kiểm tra rằng $\lvert x \rvert^p$ thuộc $C^2$, rằng tích phân ngẫu nhiên có trung bình $0$, và chỉ ra chỗ nào dùng đến $\mathbb{E} X^p < \infty$. Bỏ giả thiết rằng $M$ và móc của nó bị chặn.
2. Tính $K_4$ và $K_4^2$, rồi so sánh với hằng số $C_4 = 2^{15}$ trong chứng minh của @thm:bdg-bdg và với giá trị $\mathbb{E} (B^*_1)^4 = 5.9337$ của @ex:bdg-ratio.
:::

::: exercise exr:bdg-finite-clock {level=3}
Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$, và giả sử $\langle M \rangle_\infty < \infty$ với xác suất dương. Cho $\beta$ là một chuyển động Brown độc lập với $\mathcal{F}_\infty$, và đặt $\rho = \langle M \rangle_\infty$.

1. Định nghĩa $W$ như trong @sec:bdg-dds: $W_s = M_{\tau_s}$ khi $s < \rho$ và $W_s = M_\infty + \beta_s - \beta_\rho$ khi $s \ge \rho$. Chứng minh rằng $W$ là một chuyển động Brown và $M_t = W_{\langle M \rangle_t}$ với mọi $t$. Hãy dùng bộ lọc $\mathcal{G}_s = \mathcal{F}_{\tau_s} \vee \sigma(\beta_r : r \le s)$, và chứng minh rằng $W$ và $W_s^2 - s$ là các martingale liên tục đối với nó.
2. Cho $N$ là một martingale địa phương liên tục thứ hai với $N_0 = 0$, $\langle N \rangle = \langle M \rangle$ và $\langle M, N \rangle = 0$, và cho $\beta = (\beta^1, \beta^2)$ là một chuyển động Brown trong $\mathbb{R}^2$ độc lập với $\mathcal{F}_\infty$. Dựng $W^1$ từ $M$ và $\beta^1$, và $W^2$ từ $N$ và $\beta^2$, như trong phần 1. Chứng minh rằng $(W^1, W^2)$ là một chuyển động Brown trong $\mathbb{R}^2$.
:::

::: exercise exr:bdg-cosh {level=3}
Cho $\tau$ là thời điểm $B$, xuất phát từ $0$, thoát khỏi $(-1, 1)$.

1. Chứng minh rằng $\cosh(\theta B_t) \, e^{-\theta^2 t/2}$ là một martingale với mỗi số thực $\theta$.
2. Suy ra $\mathbb{E} \, e^{-\lambda \tau} = 1/\cosh \sqrt{2 \lambda}$ với $\lambda \ge 0$ bằng dừng tùy chọn, không dùng @eq:ctm-exit-transform.
3. Khai triển hai vế theo các lũy thừa của $\lambda$ và tìm $\mathbb{E} \tau$ và $\mathbb{E} \tau^2$.
:::

::: exercise exr:bdg-knight {level=4}
Định lý Knight [@knight1971]. Cho $M^1, \dots, M^d$ là các martingale địa phương liên tục với $M^i_0 = 0$, $\langle M^i, M^j \rangle = 0$ khi $i \ne j$ và $\langle M^i \rangle_\infty = \infty$ với mỗi $i$. Gọi $W^i$ là chuyển động Brown của @thm:bdg-dds ứng với $M^i$. Chứng minh rằng $W^1, \dots, W^d$ độc lập. Với các hàm bậc thang $f_1, \dots, f_d$ trên $[0, \infty)$ có giá compact, hãy xét martingale mũ của $\sum_k \int f_k(\langle M^k \rangle_t) \, dM^k_t$, và chứng minh rằng $\mathbb{E} \exp(i \sum_k \int f_k \, dW^k) = \exp(-\frac12 \sum_k \int f_k^2 \, ds)$.
:::

::: exercise exr:bdg-grid-bias {level=2 compute=true}
Ước lượng $\mathbb{E} \max_{k \le n} \lvert B_{k/n} \rvert$ từ $4000$ quỹ đạo trên lưới gồm $n$ bước trên $[0, 1]$, với $n = 100$, $1000$ và $10000$. Trên mỗi quỹ đạo, hãy rút cả cực đại thật bằng @alg:bdg-bridge, và ước lượng độ chệch $\mathbb{E} (B^*_1 - \max_k \lvert B_{k/n} \rvert)$ từ các hiệu trên cùng những quỹ đạo đó. So sánh độ chệch với $0.5826/\sqrt{n}$, độ dời của hiệu chỉnh Siegmund trong @exr:brown-grid-max, và giải thích vì sao các hiệu cho sai số chuẩn nhỏ hơn nhiều so với các trung bình trên lưới.
:::

::: exercise exr:bdg-gaussian-lean {level=2 lean=true}
Chứng minh trong Lean, dùng Mathlib, rằng $\int_{\mathbb{R}} e^{-x^2/(2t)} \, dx = \sqrt{2 \pi t}$ với $t > 0$. Hãy bắt đầu từ định lý `integral_gaussian`; định lý này cho $\int e^{-b x^2} \, dx = \sqrt{\pi/b}$.
:::

## Cùng trao đổi

- Đặc trưng Lévy nói rằng một martingale liên tục là chuyển động Brown ngay khi móc của nó là $t$. Những tính chất nào của chuyển động Brown, chẳng hạn các số gia độc lập hay phân phối chuẩn, tự có được từ định lý, và giả thiết nào làm nên việc đó?
- Theo @thm:bdg-dds, mỗi martingale địa phương liên tục là một chuyển động Brown chạy theo đồng hồ riêng của nó. Điều này nói gì về các quỹ đạo của một mô hình giá cổ phiếu $\int \sigma_s \, dB_s$, và điều gì về phân phối của nó tại một thời điểm cố định thì nó không nói?
- @thm:bdg-bdg đúng với mọi $p > 0$ cho các martingale liên tục, trong khi các bất đẳng thức rời rạc có thể sai khi $p < 1$. Chứng minh của @lem:bdg-good-lambda dùng tính liên tục ở chỗ nào?
- Dự án: sửa `HalfPlaneExit` của `examples/P6/maxima` để ước lượng phân phối của điểm mà tại đó một chuyển động Brown phức xuất phát từ $1 + i$ thoát khỏi góc phần tư $\{x > 0, y > 0\}$. Tìm phân phối chính xác bằng @thm:bdg-conformal và ánh xạ $z \mapsto z^2$, rồi so sánh.
