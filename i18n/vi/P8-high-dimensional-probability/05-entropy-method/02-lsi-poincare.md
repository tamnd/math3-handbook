---
title: "Bất đẳng thức Poincaré trong không gian Gauss"
source: content/P8-high-dimensional-probability/05-entropy-method/02-lsi-poincare.md
source_hash: "e6332f65"
translator: agent
reviewed_by: ""
---

Một hàm của một dấu ngẫu nhiên có hai giá trị, và phương sai của hàm bằng một phần tư bình phương của hiệu hai giá trị đó. Trong mục này và trong @sec:lsi-gross, gọi $\varepsilon^{(i)}$ là vectơ $\varepsilon$ với dấu $\varepsilon_i$ bị *đổi*. Khi đó @thm:lsi-efron-stein nói rằng với mỗi $f : \{-1, 1\}^n \to \mathbb{R}$
$$ \operatorname{Var} f(\varepsilon) \le \frac14 \sum_{i=1}^n \mathbb{E} \big( f(\varepsilon) - f(\varepsilon^{(i)}) \big)^2 . $$ {#eq:lsi-cube-poincare}
Hằng số là $\frac14$ chứ không phải $\frac12$, vì một bản sao độc lập của $\varepsilon_i$ bằng $\varepsilon_i$ với xác suất $\frac12$.

Một tổng chuẩn hóa của nhiều dấu gần như là một biến Gauss. Khi một trong các dấu bị đổi, tổng dịch chuyển một bước nhỏ, nên các hiệu trong @eq:lsi-cube-poincare trở thành các đạo hàm.

::: theorem thm:lsi-poincare (Bất đẳng thức Poincaré Gauss) {lean="none: không có trong Mathlib"}
1. Cho $f : \mathbb{R}^n \to \mathbb{R}$ khả vi liên tục, và giả sử $f(g)$ và $\lvert \nabla f(g) \rvert$ bình phương khả tích. Khi đó
$$ \operatorname{Var} f(g) \le \mathbb{E} \lvert \nabla f(g) \rvert^2 . $$ {#eq:lsi-poincare}
2. Nếu $f$ là $L$-Lipschitz thì $\operatorname{Var} f(g) \le L^2$.
:::

Đây là **bất đẳng thức Poincaré Gauss**. Định lý giới hạn trung tâm chỉ cho giới hạn của kỳ vọng của các hàm liên tục bị chặn. Vì vậy ta bắt đầu với các hàm bằng $0$ bên ngoài một hình cầu, và cuối cùng bỏ điều kiện này.

::: proof
*Bước 1: $f$ có các đạo hàm liên tục mọi cấp và bằng $0$ bên ngoài một hình cầu.* Cho $\varepsilon_{kj}$ với $k \le n$ và $j \le m$ là các dấu ngẫu nhiên độc lập. Vectơ $S_m$ có các tọa độ $m^{-1/2} \sum_j \varepsilon_{kj}$ hội tụ theo phân phối đến $g$ (@thm:lind-multivariate). Khi đó $f(S_m)$ là một hàm của $nm$ dấu. Việc đổi dấu $\varepsilon_{kj}$ làm $S_m$ dịch chuyển một đoạn $2/\sqrt m$ dọc theo trục thứ $k$. Theo công thức Taylor, $f(S_m)$ thay đổi một lượng $\pm \frac{2}{\sqrt m} \partial_k f(S_m) + r$ với $\lvert r \rvert \le C/m$, trong đó $C$ chỉ phụ thuộc vào $f$. Bình phương của lượng thay đổi này khác $\frac4m \partial_k f(S_m)^2$ không quá $C' m^{-3/2}$. Với mỗi $k$ có $m$ dấu, nên @eq:lsi-cube-poincare cho
$$ \operatorname{Var} f(S_m) \le \mathbb{E} \lvert \nabla f(S_m) \rvert^2 + \frac{n C'}{4 \sqrt m} . $$ {#eq:lsi-clt-step}
Các hàm $f$, $f^2$ và $\lvert \nabla f \rvert^2$ bị chặn và liên tục. Cho $m \to \infty$, ta được @eq:lsi-poincare.

*Bước 2: $f$ thỏa mãn giả thiết của phần 1.* Cho $\chi : \mathbb{R}^n \to [0, 1]$ có đạo hàm mọi cấp, với $\chi = 1$ khi $\lvert x \rvert \le 1$ và $\chi = 0$ khi $\lvert x \rvert \ge 2$. Với $R \ge 1$, đặt $f_R(x) = \chi(x/R) f(x)$. Khi đó $\lvert f_R \rvert \le \lvert f \rvert$ và $\lvert \nabla f_R \rvert \le \lvert \nabla f \rvert + C \lvert f \rvert$ với một số $C$ chỉ phụ thuộc vào $\chi$. Khi $R \to \infty$, tại mỗi điểm $f_R$ hội tụ đến $f$ và $\nabla f_R$ hội tụ đến $\nabla f$. Theo định lý hội tụ bị trội, chỉ cần chứng minh @eq:lsi-poincare cho $f_R$. Hàm này khả vi liên tục và bằng $0$ bên ngoài một hình cầu. Cho $\rho \ge 0$ có đạo hàm mọi cấp và có tích phân bằng $1$, với $\rho = 0$ bên ngoài một hình cầu. Các trung bình $\int f_R(x - \delta y) \rho(y) \, dy$ thỏa mãn điều kiện của Bước 1. Khi $\delta \to 0$, các trung bình này hội tụ đều đến $f_R$ và gradient của chúng hội tụ đều đến $\nabla f_R$.

*Bước 3: $f$ là $L$-Lipschitz.* Các hàm $f_\delta$ của @lem:cms-smoothing thỏa mãn $\lvert \nabla f_\delta \rvert \le L$ và $\lvert f_\delta - f \rvert \le \delta L \sqrt n$. Theo Bước 2, $\operatorname{Var} f_\delta(g) \le L^2$. Cho $\delta \to 0$.
:::

Với một hàm tuyến tính $f(x) = \langle a, x \rangle$, hai vế của @eq:lsi-poincare đều bằng $\lvert a \rvert^2$, nên hằng số không thể nhỏ hơn. Số chiều không xuất hiện.

::: example ex:lsi-maximum (Biến lớn nhất trong n biến Gauss)
Hàm $\max_i x_i$ là $1$-Lipschitz (@ex:cms-maximum), nên $\operatorname{Var} \max_i g_i \le 1$ với mọi $n$. Với $n = 1$, đây là một đẳng thức. Với $n = 2$, phương sai là $1 - \frac1\pi = 0.68$. Với $n = 10$, $10^3$ và $10^6$, phương sai lần lượt là $0.344$, $0.123$ và $0.062$ (@fig:lsi-maximum). Tích của ba số này với $\log n$ là $0.79$, $0.85$ và $0.85$.

Bất đẳng thức nhận ra độ dài $1$ của gradient, nhưng không nhận ra rằng hướng của gradient thay đổi theo $g$: xác suất để một tọa độ cho trước là tọa độ lớn nhất chỉ bằng $\frac1n$. @exr:lsi-superconcentration dùng điều này và chứng minh một cận $C / \log n$.
:::

::: check chk:lsi-poincare
1. Hãy tìm $\operatorname{Var} f(g)$ và $\mathbb{E} f'(g)^2$ với $f(x) = x^2$ trên đường thẳng.
2. Phần 2 của @thm:lsi-poincare cho biết gì về $\operatorname{Var} \lvert g \rvert$ với một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$?
:::
