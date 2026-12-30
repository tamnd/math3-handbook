---
title: "Biến điều khiển"
source: content/C13-monte-carlo-methods/03-variance-reduction/03-vred-control.md
source_hash: "3a86ed69"
translator: agent
reviewed_by: ""
---

Giả sử ta biết kỳ vọng của một hàm thứ hai $h$ biến thiên cùng với $f$. Khi đó ta thấy được sai số của trung bình mẫu của $h$, và ta có thể trừ một bội của sai số đó khỏi giá trị ước lượng của $\theta$.

::: definition def:vred-control-variate (Biến điều khiển) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $X_1, \dots, X_n$ độc lập với phân phối $\pi$, cho $f, h \in L^2(\pi)$, và giả sử ta biết $\mu_h = \pi(h)$. Khi đó $h$ là một **biến điều khiển** cho $f$, và với mỗi số thực $\beta$, ước lượng điều khiển là

$$ \hat{\theta}_\beta = \frac{1}{n} \sum_{i=1}^{n} \big( f(X_i) - \beta (h(X_i) - \mu_h) \big) = \bar{f} - \beta (\bar{h} - \mu_h) . $$

Với $m$ biến điều khiển $h = (h_1, \dots, h_m)$ có các kỳ vọng đã biết $\mu_h \in \mathbb{R}^m$, và $\beta \in \mathbb{R}^m$, ước lượng là $\bar{f} - \beta^{\top} (\bar{h} - \mu_h)$.
:::

Với một $\beta$ cố định, ước lượng này là ước lượng thô của hàm $f - \beta(h - \mu_h)$, hàm có kỳ vọng $\theta$. Vậy nó không chệch, với phương sai $\operatorname{Var}(f - \beta h)/n$.

## Hệ số tốt nhất

::: proposition prop:vred-control-optimal (Hệ số tốt nhất) {lean="none: elementary; not stated in Mathlib"}
Đặt $\sigma^2 = \operatorname{Var} f(X_1)$.

1. Một biến điều khiển với $\operatorname{Var} h > 0$. Phương sai của $\hat{\theta}_\beta$ nhỏ nhất tại $\beta^* = \operatorname{Cov}(f, h)/\operatorname{Var} h$, và khi đó nó bằng $(1 - \rho^2)\sigma^2/n$, trong đó $\rho$ là hệ số tương quan của $f(X_1)$ và $h(X_1)$.
2. Nhiều biến điều khiển với ma trận hiệp phương sai $\Sigma_h$ khả nghịch của $h(X_1)$. Đặt $c = \operatorname{Cov}(h(X_1), f(X_1)) \in \mathbb{R}^m$. Phương sai nhỏ nhất tại $\beta^* = \Sigma_h^{-1} c$, và khi đó nó bằng $(1 - R^2)\sigma^2/n$ với $R^2 = c^{\top} \Sigma_h^{-1} c/\sigma^2$.
:::

::: proof
Theo @prop:jd-covariance-rules, $\operatorname{Var}(f - \beta^{\top} h) = \sigma^2 - 2\beta^{\top} c + \beta^{\top} \Sigma_h \beta$. Ma trận $\Sigma_h$ là một ma trận hiệp phương sai, nên nó đối xứng và nửa xác định dương, và ở đây nó khả nghịch, nên nó xác định dương. Biến đổi về dạng bình phương:

$$ \sigma^2 - 2\beta^{\top} c + \beta^{\top} \Sigma_h \beta = \sigma^2 - c^{\top} \Sigma_h^{-1} c + (\beta - \Sigma_h^{-1} c)^{\top} \Sigma_h (\beta - \Sigma_h^{-1} c) . $$

Số hạng cuối $\ge 0$, và dấu bằng chỉ xảy ra tại $\beta = \Sigma_h^{-1} c$. Đây là phần 2. Phần 1 là trường hợp $m = 1$, khi đó $\Sigma_h = \operatorname{Var} h$ và $c^2/(\sigma^2 \operatorname{Var} h) = \rho^2$.
:::

Số $R^2$ là bình phương hệ số tương quan bội của $f$ với $h_1, \dots, h_m$ (@exr:vred-multiple-r2).

## Một quyền chọn mua

Cho $Z$ có phân phối chuẩn tắc và cho $S_T = S_0 \exp((r - v^2/2)T + v\sqrt{T} Z)$ là giá của một cổ phiếu tại thời điểm $T$, với $S_0 = 100$, lãi suất $r = 0.05$, độ biến động $v = 0.2$ và $T = 1$. Khoản chi trả đã chiết khấu của một quyền chọn mua với giá thực hiện $K = 100$ là $f = e^{-rT} \max(S_T - K, 0)$, và kỳ vọng $\theta$ của nó là giá của quyền chọn. Giá cổ phiếu đã chiết khấu $h = e^{-rT} S_T$ có kỳ vọng đã biết $S_0$, vì $\mathbb{E} e^{aZ} = e^{a^2/2}$ với mọi số thực $a$.

Chương trình tính các mômen bằng công thức Simpson đối với phân phối chuẩn trên $[-12, 12]$:

$$ \begin{aligned} \theta &= 10.4506 , & \operatorname{Var} f &= 216.661 , & \operatorname{Var} h &= 408.108 , \\ \operatorname{Cov}(f, h) &= 274.907 , & \beta^* &= 0.6736 , & \rho^2 &= 0.8547 . \end{aligned} $$

Vậy biến điều khiển tốt nhất để lại $(1 - \rho^2)\operatorname{Var} f = 31.479$ trong phương sai $216.661$, tức là hệ số lợi bằng 6.9. Khoản chi trả bằng 0 với khoảng một nửa các giá trị của $Z$, và ở đó nó hoàn toàn không đi theo $h$. Điều này giới hạn $\rho^2$. @fig:vred-control cho thấy một mẫu.

::: figure fig:vred-control {fig=c13-vred-control width=0.55}
Ba trăm cặp $(h, f)$ cho quyền chọn mua, từ các giá trị chuẩn tắc lấy bằng bộ sinh của NumPy với hạt giống 3500. Ở bên trái, 149 khoản chi trả bằng 0. Đường thẳng là đường bình phương tối thiểu của mẫu, với hệ số góc $0.694$; hệ số góc chính xác $\beta^*$ là $0.6736$. Đường thẳng đứng nét đứt đánh dấu kỳ vọng đã biết $\mathbb{E} h = 100$.
:::

## Hệ số tính từ mẫu

Trong thực tế, ta không biết $\operatorname{Cov}(f, h)$, và ta ước lượng $\beta^*$ từ chính mẫu đó. Với $f_i = f(X_i)$ và $h_i = h(X_i)$, đặt

$$ S_{fh} = \frac{1}{n} \sum_{i=1}^{n} (f_i - \bar{f})(h_i - \bar{h}) , \qquad S_{hh} = \frac{1}{n} \sum_{i=1}^{n} (h_i - \bar{h})^2 , $$

và $\hat{\beta} = S_{fh}/S_{hh}$ khi $S_{hh} > 0$, còn $\hat{\beta} = 0$ trong trường hợp ngược lại. Đây là hệ số góc bình phương tối thiểu. Ước lượng $\hat{\theta}_{\hat{\beta}} = \bar{f} - \hat{\beta}(\bar{h} - \mu_h)$ không còn không chệch nữa, vì $\hat{\beta}$ phụ thuộc vào $\bar{h}$. Nhưng trong giới hạn, nó có cùng phương sai như với $\beta$ cố định tốt nhất.

::: theorem thm:vred-control-estimated (Hệ số ước lượng không tốn gì trong giới hạn) {lean="none: not in Mathlib; the strong law it uses is ProbabilityTheory.strong_law_ae"}
Cho $X_1, X_2, \dots$ độc lập với phân phối $\pi$, cho $\sigma^2 = \operatorname{Var} f(X_1) < \infty$, $\pi(h^2) < \infty$ và $\operatorname{Var} h(X_1) > 0$. Khi đó $\hat{\beta} \to \beta^*$ hầu chắc chắn, và

$$ \sqrt{n} \, (\hat{\theta}_{\hat{\beta}} - \theta) \Rightarrow N(0, (1 - \rho^2)\sigma^2) . $$
:::

::: proof
Đặt $a_i = f_i - \theta$ và $b_i = h_i - \mu_h$, với các trung bình mẫu $\bar{a}$ và $\bar{b}$.

*Hệ số.* Ta có $S_{fh} = \frac{1}{n}\sum_i a_i b_i - \bar{a}\bar{b}$ và $S_{hh} = \frac{1}{n}\sum_i b_i^2 - \bar{b}^2$. Ở đây $\sigma^2 < \infty$ và $\pi(h^2) < \infty$ cho $\mathbb{E}\lvert a_1 b_1 \rvert \le (\mathbb{E} a_1^2 \, \mathbb{E} b_1^2)^{1/2} < \infty$ theo bất đẳng thức Cauchy-Schwarz. Vậy luật mạnh số lớn (@prop:slaw-iid-truncation) áp dụng được cho $a_i b_i$, $b_i^2$, $a_i$ và $b_i$, và hầu chắc chắn $S_{fh} \to \operatorname{Cov}(f, h)$ và $S_{hh} \to \operatorname{Var} h$. Vì $\operatorname{Var} h > 0$, hầu chắc chắn $S_{hh} > 0$ với mọi $n$ đủ lớn, và $\hat{\beta} \to \beta^*$.

*Phép tách.* Viết

$$ \sqrt{n} \, (\hat{\theta}_{\hat{\beta}} - \theta) = \sqrt{n} \, (\bar{a} - \beta^* \bar{b}) - (\hat{\beta} - \beta^*) \sqrt{n} \, \bar{b} = A_n - C_n B_n . $$

Các biến $a_i - \beta^* b_i$ độc lập, có kỳ vọng 0 và phương sai $(1 - \rho^2)\sigma^2$ theo @prop:vred-control-optimal. Nếu phương sai này dương, định lý giới hạn trung tâm (@thm:chf-clt) cho $A_n \Rightarrow N(0, (1 - \rho^2)\sigma^2)$. Nếu nó bằng 0, thì $A_n = 0$ hầu chắc chắn, và giới hạn là khối lượng điểm tại 0, tức là $N(0, 0)$.

*Phần dư.* Ở đây $0 < \operatorname{Var} h < \infty$, nên $B_n = \sqrt{n}\,\bar{b} \Rightarrow N(0, \operatorname{Var} h)$ theo @thm:chf-clt. Ngoài ra $C_n \to 0$ hầu chắc chắn, nên cũng theo xác suất. Theo bổ đề Slutsky (@thm:wconv-slutsky), $C_n B_n \Rightarrow 0$. Hội tụ theo phân phối tới một hằng số kéo theo hội tụ theo xác suất. Thật vậy, với $\varepsilon > 0$, đặt $\varphi(w) = \max(0, 1 - \lvert w \rvert/\varepsilon)$. Hàm này bị chặn và Lipschitz, với $1 - \varphi(w) = 1$ khi $\lvert w \rvert \ge \varepsilon$. Vậy theo @thm:wconv-portmanteau,

$$ \mathbb{P}(\lvert C_n B_n \rvert \ge \varepsilon) \le \mathbb{E}[1 - \varphi(C_n B_n)] \to 1 - \varphi(0) = 0 . $$

*Kết thúc.* Áp dụng bổ đề Slutsky một lần nữa cho $A_n$ và $-C_n B_n \to 0$ theo xác suất, ta được điều cần chứng minh.
:::

Chứng minh dùng $\sigma^2 < \infty$ hai lần: cho định lý giới hạn trung tâm của $A_n$, và cho tính khả tích của $a_1 b_1$ trong luật mạnh số lớn. Nó dùng $\operatorname{Var} h > 0$ cho giới hạn của $\hat{\beta}$; nếu $\operatorname{Var} h = 0$, thì $h$ là hằng số hầu chắc chắn và không cho thông tin gì.

Với $m$ biến điều khiển và $\Sigma_h$ khả nghịch, đặt $\hat{\beta} = S_{hh}^{-1} S_{hf}$ với ma trận hiệp phương sai mẫu $S_{hh}$, và $\hat{\beta} = 0$ khi $S_{hh}$ suy biến. Khi đó $\sqrt{n}(\hat{\theta}_{\hat{\beta}} - \theta) \Rightarrow N(0, (1 - R^2)\sigma^2)$. Chứng minh giống như trên, với các vectơ. Luật mạnh số lớn và tính liên tục của phép lấy ma trận nghịch đảo tại $\Sigma_h$ cho $\hat{\beta} \to \beta^*$ hầu chắc chắn. Các biến $a_i - \beta^{*\top} b_i$ có kỳ vọng 0 và phương sai $(1 - R^2)\sigma^2$, nên @thm:chf-clt cho giới hạn của $A_n$. Phần dư là $\sum_j C_{n,j} B_{n,j}$. Mỗi $B_{n,j} = \sqrt{n}\,\bar{b}_j$ hội tụ theo phân phối theo @thm:chf-clt, vì $\Sigma_h$ khả nghịch nên $\operatorname{Var} h_j > 0$, và mỗi $C_{n,j} \to 0$ hầu chắc chắn. Vậy mỗi số hạng dần tới 0 theo xác suất như ở trên, và tổng cũng vậy.

## Độ chệch khi n nhỏ

Định lý là một phát biểu về giới hạn. Với $n$ nhỏ, hệ số ước lượng $\hat{\beta}$ thêm vào một độ chệch có bậc $1/n$. Với quyền chọn mua, chương trình chạy $20\,000$ giá trị ước lượng cho mỗi $n$, với các hạt giống $(5, n)$.

| $n$ | trung bình của $\hat{\theta}_{\hat{\beta}}$ | độ chệch | $n \operatorname{Var} \hat{\theta}_{\hat{\beta}}$ |
| --- | --- | --- | --- |
| 10 | $9.6088 \pm 0.0151$ | $-0.842 \pm 0.015$ | $45.53 \pm 0.52$ |
| 100 | $10.3758 \pm 0.0040$ | $-0.075 \pm 0.004$ | $32.20 \pm 0.32$ |
| 1000 | $10.4460 \pm 0.0013$ | $-0.0046 \pm 0.0013$ | $31.84 \pm 0.31$ |

Tại $n = 10$, độ chệch bằng khoảng 40% độ lệch chuẩn $\sqrt{4.553} = 2.13$ của một giá trị ước lượng. Tại $n = 1000$, độ chệch nhỏ và $n\operatorname{Var}$ gần giới hạn 31.479. @sec:vred-compare chứng minh một cận bậc $1/n$ cho độ chệch của một dạng của $\hat{\beta}$ có ngưỡng dưới.

::: check chk:vred-control

1. Với $f(x) = e^x$ và $h(x) = x$ trên $[0, 1]$, biến điều khiển tốt nhất loại bỏ bao nhiêu phần của phương sai?
2. Vì sao $\hat{\theta}_\beta$ không chệch với $\beta$ cố định, nhưng nói chung $\hat{\theta}_{\hat{\beta}}$ thì không?
3. Ước lượng cho kết quả gì với biến điều khiển $h = f$? Vì sao biến điều khiển này vô dụng?
:::
