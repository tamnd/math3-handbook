---
title: Bài tập
source: content/P6-stochastic-calculus/07-girsanov/exercises.md
source_hash: "499ae524"
translator: agent
reviewed_by: ""
---

::: exercise exr:girs-drift-density {level=1}
Cho $\theta \in \mathbb{R}$ và $0 < t_1 < \cdots < t_n = t$. Hãy so sánh mật độ đồng thời của $(B_{t_1} + \theta t_1, \ldots, B_{t_n} + \theta t_n)$ với mật độ đồng thời của $(B_{t_1}, \ldots, B_{t_n})$, và chứng tỏ rằng tỉ số của chúng là $e^{\theta x_n - \theta^2 t/2}$. Dùng @thm:salg-pi-lambda, hãy kết luận rằng $e^{\theta B_t - \theta^2 t/2}$ là mật độ của phân phối của $(B_s + \theta s)_{s \le t}$ đối với phân phối của $(B_s)_{s \le t}$.
:::

::: exercise exr:girs-drift-two {level=1}
Dùng @prop:girs-negative-drift, hãy chứng tỏ rằng một chuyển động Brown có độ trôi $-1$ xuất phát từ $0$ có lúc đạt tới $2$ với xác suất $e^{-4} = 0.0183$. Nó đạt tới những mức nào với xác suất ít nhất $\frac12$?
:::

::: exercise exr:girs-bayes-check {level=1}
Cho $\mathbb{Q} = \mathcal{E}(\theta B)_T \cdot \mathbb{P}$ với một hằng số $\theta$. Dùng công thức Bayes (@prop:girs-bayes), hãy chứng tỏ rằng $\mathbb{E}_{\mathbb{Q}}[B_t \mid \mathcal{F}_s] = B_s + \theta (t - s)$ với $s \le t \le T$. Hãy kiểm tra đáp số bằng @cor:girs-brownian.
:::

::: exercise exr:girs-novikov-bounded {level=1}
Cho $\theta$ là quá trình đo được lũy tiến với $\lvert \theta_s \rvert \le K$, và $L = \int \theta \, dB$. Hãy chứng tỏ rằng điều kiện Novikov @eq:girs-novikov đúng trên mọi $[0, T]$, và do đó $\mathcal{E}(L)$ là một martingale.
:::

::: exercise exr:girs-singular {level=2}
Cho $\mu \ne 0$, và cho $\mathbb{P}_\mu$ là phân phối của $(B_t + \mu t)_{t \ge 0}$ trên $C[0, \infty)$. Hãy chứng tỏ rằng $\mathbb{P}_\mu$ và $\mathbb{P}_0$ tương đương trên mỗi $\mathcal{C}_t$ nhưng kỳ dị lẫn nhau trên $\mathcal{C}$. Hãy dùng việc $B_t/t \to 0$ hầu chắc chắn. Hãy chứng tỏ thêm rằng các mật độ $e^{\mu X_t - \mu^2 t/2}$ của $\mathbb{P}_\mu$ trên $\mathcal{C}_t$ dần tới $0$ hầu chắc chắn dưới $\mathbb{P}_0$, nên chúng lập thành một martingale không khả tích đều.
:::

::: exercise exr:girs-ito-proof {level=2}
Cho $\theta$ bị chặn và đo được lũy tiến, $Z = \mathcal{E}(\int \theta \, dB)$, $\mathbb{Q} = Z_T \cdot \mathbb{P}$ và $W_t = B_t - \int_0^{t \wedge T} \theta_s \, ds$, trong trường hợp một chiều. Không dùng @thm:girs-girsanov, hãy chứng tỏ bằng quy tắc tích rằng $WZ$ và $(W^2 - t) Z$ là các $\mathbb{P}$-martingale địa phương trên $[0, T]$. Dùng bổ đề trong chứng minh của @thm:girs-girsanov và @thm:bdg-levy, hãy kết luận rằng $W$ là một chuyển động Brown trên $[0, T]$ dưới $\mathbb{Q}$.
:::

::: exercise exr:girs-ig-moments {level=2}
Cho $\mu > 0$ và $a > 0$. Dùng dạng thứ nhất của @eq:girs-inverse-gaussian và @prop:ctm-first-passage, hãy chứng tỏ rằng $\mathbb{E} \, e^{-\lambda T_a} = e^{a (\mu - \sqrt{\mu^2 + 2 \lambda})}$ với $\lambda \ge 0$. Hãy suy ra rằng $\mathbb{E} \, T_a = a/\mu$ và $\operatorname{Var} T_a = a/\mu^3$.
:::

::: exercise exr:girs-quadratic-lambda {level=2}
Cho $\lambda > 0$. Lặp lại chứng minh của @prop:girs-quadratic-functional với $\theta = -\sqrt{2 \lambda} \, B$, trong đó dùng @exr:girs-benes để thấy rằng $\mathcal{E}(-\sqrt{2 \lambda} \int B \, dB)$ là một martingale trên $[0, 1]$ khi $\lambda > \frac12$, hãy chứng tỏ rằng $\mathbb{E} \exp(-\lambda \int_0^1 B_s^2 \, ds) = (\cosh \sqrt{2 \lambda})^{-1/2}$. Hãy tính giá trị này với $\lambda = 1$.
:::

::: exercise exr:girs-kazamaki {level=2}
Giả sử có điều kiện Novikov @eq:girs-novikov. Hãy chứng tỏ rằng $L^T$ là một martingale, rằng $e^{L/2}$ là một martingale dưới trên $[0, T]$, và rằng nó khả tích đều, trong đó dùng bất đẳng thức của Bước 1 trong chứng minh của @thm:girs-novikov áp dụng cho $\mathbb{E}[e^{L_S/2} \mathbf{1}_A]$. Vậy điều kiện Novikov kéo theo điều kiện Kazamaki.
:::

::: exercise exr:girs-max-drift {level=2}
Cho $a > 0$, $\mu \in \mathbb{R}$, $t > 0$ và $\bar\Phi(x) = \mathbb{P}(N > x)$ với biến chuẩn tắc $N$. Hãy chứng tỏ rằng
$$ \mathbb{P}\Big( \max_{s \le t} (B_s + \mu s) \ge a \Big) = \bar\Phi\Big( \frac{a - \mu t}{\sqrt t} \Big) + e^{2 \mu a} \, \bar\Phi\Big( \frac{a + \mu t}{\sqrt t} \Big) . $$
Hãy viết vế trái dưới dạng $\mathbb{E}[\mathbf{1}\{\max_{s \le t} B_s \ge a\} \, e^{\mu B_t - \mu^2 t/2}]$ và dùng phân phối đồng thời của giá trị lớn nhất và $B_t$ có từ nguyên lý phản xạ. Hãy kiểm tra giá trị $0.1803$ của Mục 7.1 với $a = 1$, $\mu = -\frac12$ và $t = 1$.
:::

::: exercise exr:girs-mle {level=2}
Hãy chứng tỏ rằng ước lượng $\hat\theta = X_T/T$ của @eq:girs-mle không chệch, có phương sai $1/T$, và $\hat\theta \to \theta$ hầu chắc chắn khi $T \to \infty$. Hãy chứng tỏ rằng ước lượng hợp lý cực đại xây dựng từ các giá trị trên lưới $X_{kT/n}$, $k \le n$, vẫn là $X_T/T$, với mọi $n$.
:::

::: exercise exr:girs-sgn-stationary {level=2}
Với $dX_t = -\operatorname{sgn}(X_t) \, dt + dB_t$, toán tử sinh là $\mathcal{L} f = -\operatorname{sgn} f' + \frac12 f''$. Hãy chứng tỏ rằng $p(y) = e^{-2 \lvert y \rvert}$ là một mật độ xác suất thỏa mãn $\int \mathcal{L} f(y) \, p(y) \, dy = 0$ với mọi $f \in C_c^\infty(\mathbb{R})$. Hãy tìm mật độ $p$ có cùng tính chất ứng với $dX_t = -c \operatorname{sgn}(X_t) \, dt + dB_t$, $c > 0$, và phương sai của nó.
:::

::: exercise exr:girs-bridge {level=3}
Cho $X_t = B_t - t B_1$ là cầu Brown của @def:gpr-bridge và $t < 1$. Hãy chứng tỏ rằng phân phối của $(X_s)_{s \le t}$ có mật độ
$$ (1 - t)^{-1/2} \exp\Big( -\frac{B_t^2}{2 (1 - t)} \Big) $$
đối với phân phối của $(B_s)_{s \le t}$. Hãy chứng tỏ rằng quá trình mật độ này là $\mathcal{E}(L)_t$ với $L_t = -\int_0^t B_s/(1 - s) \, dB_s$, và rằng dưới độ đo mới, $B$ là nghiệm của $dB_t = -B_t/(1 - t) \, dt + dW_t$. Vì sao mật độ không có giới hạn trong $L^1$ khi $t \to 1$?
:::

::: exercise exr:girs-uniqueness-time {level=3}
Cho $b \colon [0, \infty) \times \mathbb{R}^d \to \mathbb{R}^d$ là hàm Borel bị chặn. Sửa chứng minh của @thm:girs-weak-existence cho thích hợp, hãy chứng tỏ rằng $dX_t = b(t, X_t) \, dt + dB_t$ có một nghiệm yếu xuất phát từ mỗi $x$, với tính duy nhất theo phân phối. Hai bước của chứng minh dùng việc $b$ không phụ thuộc vào $t$. Hãy thay bước đi qua @thm:wsol-equivalence bằng việc kiểm tra trực tiếp rằng $X_t - x - \int_0^t b(s, X_s) \, ds$ là một chuyển động Brown dưới $\mathbb{Q}$, và áp dụng @lem:wsol-law cho quá trình $(t, X_t)$ trong $\mathbb{R}^{1 + d}$.
:::

::: exercise exr:girs-entropy {level=3}
Với $h \in H$, hãy chứng tỏ rằng entropy tương đối của $\mathbb{W}_h$ đối với $\mathbb{W}$ là
$$ \int \log \frac{d\mathbb{W}_h}{d\mathbb{W}} \, d\mathbb{W}_h = \frac12 \int_0^1 h'(s)^2 \, ds . $$
Hãy dùng việc $I_h$ có phân phối $N(\lVert h \rVert_H^2, \lVert h \rVert_H^2)$ dưới $\mathbb{W}_h$. Hãy so sánh với độ phân kỳ $(\theta - \theta')^2 T/2$ giữa các phân phối của $\theta t + B$ và $\theta' t + B$ trên $[0, T]$.
:::

::: exercise exr:girs-benes {level=4}
Cho $b \colon [0, T] \times \mathbb{R} \to \mathbb{R}$ là hàm Borel với $\lvert b(t, x) \rvert \le K (1 + \lvert x \rvert)$. Hãy chứng tỏ rằng $\mathcal{E}(\int b(s, B_s) \, dB_s)$ là một martingale trên $[0, T]$. Hãy cắt $[0, T]$ thành các khoảng có độ dài $\delta$ đủ nhỏ để điều kiện Novikov đúng cho các số gia của tích phân trên mỗi khoảng, nhờ cận $\mathbb{E} \, e^{c \sup_{s \le T} B_s^2} < \infty$ với $c < 1/(2T)$, rồi ghép các đoạn lại bằng quy tắc tháp. Đây là tiêu chuẩn Beneš [@benes1971].
:::

::: exercise exr:girs-compute {level=2 compute=true}
Hãy ước lượng $\mathbb{P}(\max_{s \le 20} (B_s - s/2) \ge 1)$ theo hai cách của @ex:girs-opening-weights: bằng mô phỏng trực tiếp $10000$ quỹ đạo với phép thử cầu Brown của @eq:ctm-bridge, và bằng các trọng số của @alg:girs-weights. Hãy báo cáo cả hai ước lượng cùng với sai số chuẩn, so sánh chúng với giá trị chính xác từ @exr:girs-max-drift, và tìm số quỹ đạo mà phương pháp trực tiếp cần để đạt sai số chuẩn của phương pháp trọng số.
:::

::: exercise exr:girs-lean {level=2 lean=true}
Hãy chứng minh trong Lean với Mathlib rằng $\int_{\mathbb{R}} e^{\theta x - \theta^2/2} \, (2 \pi)^{-1/2} e^{-x^2/2} \, dx = 1$ với mọi số thực $\theta$. Hãy hoàn thành bình phương, tịnh tiến biến bằng `integral_sub_right_eq_self`, và kết thúc bằng `integral_gaussian`.
:::

## Cùng trao đổi

- Một phép đổi độ đo có thể thêm một độ trôi nhưng không thể thay đổi móc. Điều này nói gì về một mô hình trong đó ta muốn chuyển từ xác suất thực của thị trường sang một xác suất định giá, và tham số nào của mô hình giữ nguyên?
- Các trọng số của @ex:girs-opening-weights cho sai số nhỏ hơn mô phỏng trực tiếp. Khi nào các trọng số cho kết quả kém hơn? Hãy nghĩ tới một độ đo tham chiếu mà các quỹ đạo của nó hiếm khi làm điều các quỹ đạo đích làm.
- @thm:girs-weak-existence xây dựng một nghiệm với mọi độ trôi Borel bị chặn, còn Chương 5 cần một độ trôi Lipschitz. Nghiệm yếu thiếu điều gì mà nghiệm mạnh của Chương 5 có, và Zvonkin cùng Veretennikov trả lại điều gì?
- Dự án: sửa `InverseGaussian` của `examples/P6/girsanov` để lấy mẫu $T_a$ của $B_t + \mu t$ với $\mu < 0$, với điều kiện $T_a < \infty$. Hãy kiểm tra rằng tỉ lệ chấp nhận là $e^{-\lvert \mu \rvert a}$ và trung bình mẫu là $a/\lvert \mu \rvert$, rồi giải thích kết quả bằng @eq:girs-inverse-gaussian.
