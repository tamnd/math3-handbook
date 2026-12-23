---
title: "Mặt cầu trông giống Gauss"
source: content/P8-high-dimensional-probability/02-random-vectors/06-rvd-maxwell.md
source_hash: "a9386b61"
translator: agent
reviewed_by: ""
---

Lấy $k$ tọa độ đầu tiên của một điểm ngẫu nhiên trên mặt cầu bán kính $\sqrt n$. Theo mục trước, đuôi của chúng là dưới Gauss. Thật ra, toàn bộ phân phối của chúng gần với phân phối Gauss: theo @lem:rvd-direction, các tọa độ của $\sqrt n \, \theta$ là các tọa độ của $g$ nhân với $\sqrt n / \lvert g \rvert$, và nhân tử này gần $1$. Để nói rõ gần đến mức nào, ta tính mật độ.

::: proposition prop:rvd-coordinates (Phân phối của một số tọa độ) {lean="none: các phân phối biên của độ đo mặt không có trong Mathlib"}
Cho $1 \le k < n$ và cho $\theta$ có phân phối đều trên $S^{n-1}$. Vectơ $(\theta_1, \ldots, \theta_k)$ có mật độ
$$ \frac{\Gamma(\frac n2)}{\pi^{k/2} \, \Gamma(\frac{n-k}{2})} \, \big( 1 - \lvert y \rvert^2 \big)^{(n-k)/2 - 1} \qquad (y \in \mathbb{R}^k , \ \lvert y \rvert < 1) , $$ {#eq:rvd-coordinates}
và mật độ bằng $0$ khi $\lvert y \rvert \ge 1$. Với $n \ge 2$, một tọa độ của $\sqrt n \, \theta$ có mật độ
$$ c_n \Big( 1 - \frac{x^2}{n} \Big)^{(n-3)/2} \quad (\lvert x \rvert < \sqrt n) , \qquad c_n = \frac{\Gamma(\frac n2)}{\sqrt{\pi n} \; \Gamma(\frac{n-1}{2})} . $$ {#eq:rvd-one-coordinate}
:::

::: proof
Cho $f \ge 0$ là một hàm Borel trên $\mathbb{R}^k$. Ta tính tích phân $I$ của $f(x' / \lvert x \rvert) \, e^{-\lvert x \rvert^2}$ theo $x = (x', x'') \in \mathbb{R}^k \times \mathbb{R}^{n-k}$ bằng hai cách. Tọa độ cực trong $\mathbb{R}^n$ (@thm:cvar-polar) cho $I = \sigma(S^{n-1}) \; \mathbb{E} f(\theta_1, \ldots, \theta_k) \; J$ với $J = \int_0^\infty e^{-\rho^2} \rho^{n-1} \, d\rho$. Trong cách thứ hai, ta dùng định lý Tonelli (@thm:fub-tonelli) và tọa độ cực chỉ cho $x''$, với $r = \lvert x'' \rvert$:
$$ I = \sigma(S^{n-k-1}) \int_0^\infty \int_{\mathbb{R}^k} f\Big( \frac{x'}{\sqrt{\lvert x' \rvert^2 + r^2}} \Big) e^{-\lvert x' \rvert^2 - r^2} \, dx' \; r^{n-k-1} \, dr . $$
Với $r$ cố định, đặt $x' = r y / \sqrt{1 - \lvert y \rvert^2}$ với $\lvert y \rvert < 1$. Khi đó $\lvert x' \rvert^2 + r^2 = r^2 / (1 - \lvert y \rvert^2)$, và đối số của $f$ là $y$. Ánh xạ này giãn theo hệ số $r (1 - \lvert y \rvert^2)^{-3/2}$ theo hướng của $y$ và theo hệ số $r (1 - \lvert y \rvert^2)^{-1/2}$ theo $k - 1$ hướng trực giao với $y$. Vậy định thức Jacobi của nó là $r^k (1 - \lvert y \rvert^2)^{-(k+2)/2}$, và theo @thm:cvar-change-of-variables
$$ I = \sigma(S^{n-k-1}) \int_{\lvert y \rvert < 1} f(y) \, (1 - \lvert y \rvert^2)^{-(k+2)/2} \int_0^\infty e^{-r^2/(1 - \lvert y \rvert^2)} \, r^{n-1} \, dr \, dy . $$
Tích phân bên trong là $(1 - \lvert y \rvert^2)^{n/2} J$, nhờ phép đổi biến $r = \rho \sqrt{1 - \lvert y \rvert^2}$. Hãy so sánh hai kết quả. Mật độ là $(1 - \lvert y \rvert^2)^{(n - k - 2)/2}$ nhân với $\sigma(S^{n-k-1}) / \sigma(S^{n-1})$, và @prop:cvar-sphere-area cho tỉ số này. Với công thức thứ hai, lấy $k = 1$ và $y = x / \sqrt n$.
:::

Số mũ $\frac{n-3}{2}$ bằng $0$ khi $n = 3$. Vậy một tọa độ trên mặt cầu thông thường có phân phối đều. Đây là định lý Archimedes về diện tích của các đới cầu (@exr:rvd-archimedes). Khi $n$ lớn hơn, mật độ tiến gần đến đường cong hình chuông, như @fig:rvd-sphere-density cho thấy.

::: figure fig:rvd-sphere-density {fig=p8-rvd-sphere-density width=0.9}
Mật độ của một tọa độ của $\sqrt n \, \theta$ với $n = 3$, $5$ và $20$, và mật độ của $N(0, 1)$ (nét đứt). Với $n = 3$, tọa độ có phân phối đều trên $[-\sqrt3, \sqrt3]$.
:::

Với $x$ cố định, $(1 - \frac{x^2}{n})^{(n-3)/2} \to e^{-x^2/2}$. **Định lý Poincaré-Maxwell-Borel** biến giới hạn này thành một phát biểu về các phân phối.

::: theorem thm:rvd-maxwell (Định lý Poincaré-Maxwell-Borel) {lean="none: giới hạn của độ đo mặt không có trong Mathlib"}
Cho $k \ge 1$ cố định, và với $n > k$ cho $\theta^{(n)}$ có phân phối đều trên $S^{n-1}$. Gọi $f_n$ là mật độ của $k$ tọa độ đầu tiên của $\sqrt n \, \theta^{(n)}$, và đặt $\varphi_k(x) = (2\pi)^{-k/2} e^{-\lvert x \rvert^2/2}$. Khi đó
$$ \int_{\mathbb{R}^k} \lvert f_n(x) - \varphi_k(x) \rvert \, dx \longrightarrow 0 \qquad (n \to \infty) . $$ {#eq:rvd-maxwell}
Nói riêng, $k$ tọa độ đầu tiên của $\sqrt n \, \theta^{(n)}$ hội tụ theo phân phối đến một vectơ Gauss chuẩn tắc trong $\mathbb{R}^k$.
:::

::: proof
Theo @prop:rvd-coordinates, $f_n = a_n h_n$ với một hằng số $a_n$, trong đó $h_n(x) = (1 - \lvert x \rvert^2/n)^{(n-k)/2 - 1}$ khi $\lvert x \rvert < \sqrt n$ và $h_n(x) = 0$ trong trường hợp còn lại. Cho $n \ge 2k + 4$. Khi đó số mũ $\frac{n-k-2}{2}$ ít nhất là $\frac n4$, và $1 - u \le e^{-u}$ cho $0 \le h_n(x) \le e^{-\lvert x \rvert^2/4}$, một cận khả tích không phụ thuộc vào $n$. Với $x$ cố định, $\log h_n(x) = \frac{n-k-2}{2} \log(1 - \lvert x \rvert^2/n) \to -\lvert x \rvert^2/2$. Vậy theo @thm:mct-dominated, $\int h_n \, dx \to \int e^{-\lvert x \rvert^2/2} \, dx = (2\pi)^{k/2}$. Vì $\int f_n \, dx = 1$, điều này cho $a_n \to (2\pi)^{-k/2}$. Do đó $f_n \to \varphi_k$ tại mọi điểm. Các số $a_n$ bị chặn, chẳng hạn bởi $a$, nên $\lvert f_n - \varphi_k \rvert \le a e^{-\lvert x \rvert^2/4} + \varphi_k$, và định lý hội tụ bị trội lại cho @eq:rvd-maxwell. Vậy kỳ vọng của mọi hàm liên tục bị chặn hội tụ.
:::

::: remark rem:rvd-diaconis-freedman (Bao nhiêu tọa độ)
Định lý có $k$ cố định. Diaconis và Freedman chứng minh rằng tích phân trong @eq:rvd-maxwell không vượt quá
$$ \frac{2(k+3)}{n - k - 3} \qquad (1 \le k \le n - 4) $$ {#eq:rvd-diaconis-freedman}
[@diaconisfreedman1987]. Vậy $k$ có thể tăng theo $n$ miễn là $k/n \to 0$. Họ cũng chứng tỏ cỡ $k/n$ là đúng. @exr:rvd-total-variation chứng minh cận $40 k/n$ từ @eq:rvd-coordinates mà không cần hàm gamma.
:::

Hình chiếu của một hướng ngẫu nhiên cũng hiếm khi nhỏ hơn nhiều so với $1/\sqrt n$. Hàm $\log \Gamma$ lồi, nên $\Gamma(\frac n2)^2 \le \Gamma(\frac{n-1}{2}) \, \Gamma(\frac{n+1}{2}) = \frac{n-1}{2} \, \Gamma(\frac{n-1}{2})^2$. Cùng với @eq:rvd-one-coordinate, ta được
$$ c_n \le \sqrt{\frac{n-1}{2 \pi n}} < \frac{1}{\sqrt{2\pi}} < 0.4 . $$ {#eq:rvd-density-bound}
Với $n \ge 3$, mật độ của $\langle \sqrt n \, \theta, x \rangle$ không vượt quá $c_n$, nên $\mathbb{P}(\lvert \langle \theta, x \rangle \rvert \le t / \sqrt n) \le 0.8 \, t$ với mọi vectơ đơn vị $x$. Với $t = \frac12$, xác suất không vượt quá $0.4$. Chương 6 cần điều này cho giá trị kỳ dị nhỏ nhất của một ma trận.

::: check chk:rvd-maxwell
1. Có mật độ cho $n$ tọa độ đầu tiên của $\theta$, tức là trường hợp $k = n$, không? Với $k = n - 1$, mật độ lớn ở đâu?
2. Với $n = 5$, hãy viết mật độ của một tọa độ của $\theta$ và tính $\mathbb{P}(\lvert \theta_1 \rvert \le \frac12)$.
3. Hai siêu phẳng song song nằm ở hai phía đối nhau của tâm, mỗi siêu phẳng cách tâm $0.0316$, cắt mặt cầu $S^{999}$. Phần mặt cầu nằm giữa chúng chiếm khoảng bao nhiêu diện tích của cả mặt cầu?
:::
