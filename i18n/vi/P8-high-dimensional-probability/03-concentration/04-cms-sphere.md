---
title: "Mặt cầu"
source: content/P8-high-dimensional-probability/03-concentration/04-cms-sphere.md
source_hash: "cd8b67ec"
translator: agent
reviewed_by: ""
---

Hướng của một vectơ Gauss có phân phối đều trên mặt cầu (@lem:rvd-direction). Vậy sự tập trung trong không gian Gauss phải kéo theo sự tập trung trên mặt cầu. Nhưng thang độ dài thay đổi: vectơ $g$ có độ dài gần $\sqrt n$, còn điểm $\theta = g/\lvert g \rvert$ có độ dài $1$. Một dao động cỡ $1$ trong không gian Gauss trở thành một dao động cỡ $1/\sqrt n$ trên mặt cầu.

::: theorem thm:cms-sphere (Sự tập trung trên mặt cầu) {lean="none: Mathlib có độ đo mặt nhưng không có sự tập trung trên mặt cầu"}
Có một hằng số tuyệt đối $c > 0$ với tính chất sau. Cho $n \ge 1$ và cho $f : S^{n-1} \to \mathbb{R}$ là $1$-Lipschitz. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\big( \lvert f(\theta) - \mathbb{E} f(\theta) \rvert \ge t \big) \le 2 e^{-c n t^2} , $$ {#eq:cms-sphere}
và $c = \frac1{9\pi^2}$ là đủ. Mỗi đuôi trong hai đuôi có cận $e^{-cnt^2}$.
:::

Hàm $f(x/\lvert x \rvert)$ thay đổi nhanh ở gần gốc tọa độ, và không phải là hàm Lipschitz nếu $f$ khác hằng số. Nhân tử $\lvert x \rvert$ khắc phục điều này. Hàm
$$ F(x) = \lvert x \rvert \, f\Big( \frac{x}{\lvert x \rvert} \Big) \quad (x \ne 0) , \qquad F(0) = 0 $$ {#eq:cms-extension}
mở rộng $f$ thành một hàm thuần nhất trên $\mathbb{R}^n$. @fig:cms-extension cho một ví dụ trong mặt phẳng.

::: figure fig:cms-extension {fig=p8-cms-extension width=1.0 panels=2}
(a) Hàm $f(\xi) = \xi_1 \xi_2$ trên đường tròn, xem như một hàm của góc tính bằng độ. (b) Hàm mở rộng $F(x) = x_1 x_2/\lvert x \rvert$ của nó lên mặt phẳng. Các đường cong là các tập mức của $F$ ứng với các giá trị $\pm 0.2$, $\pm 0.4$ và $\pm 0.6$ (nét đứt với các giá trị âm), được cắt ở khoảng cách $2$ đến gốc tọa độ. Các đường màu xám là hai trục, và đường tròn có bán kính $1$.
:::

::: proof
Ta có thể trừ $f$ đi một hằng số và giả sử $\mathbb{E} f(\theta) = 0$.

*Hàm mở rộng là Lipschitz.* Vì $f$ có kỳ vọng $0$, $\lvert f(\xi) \rvert = \lvert \mathbb{E}[f(\xi) - f(\theta)] \rvert \le \mathbb{E} \lvert \xi - \theta \rvert \le 2$ với mọi $\xi$. Cho $\lvert x \rvert \ge \lvert y \rvert > 0$. Khi đó
$$ F(x) - F(y) = \big( \lvert x \rvert - \lvert y \rvert \big) f\Big( \frac{x}{\lvert x \rvert} \Big) + \lvert y \rvert \Big( f\Big( \frac{x}{\lvert x \rvert} \Big) - f\Big( \frac{y}{\lvert y \rvert} \Big) \Big) . $$
Số hạng thứ nhất có giá trị tuyệt đối không vượt quá $2 \lvert x - y \rvert$. Số hạng thứ hai có giá trị tuyệt đối không vượt quá $\lvert y \rvert \, \big\lvert \frac{x}{\lvert x \rvert} - \frac{y}{\lvert y \rvert} \big\rvert$, và theo @exr:cms-extension-constant, đại lượng này không vượt quá $\lvert x - y \rvert$. Với $y = 0$ ta có $\lvert F(x) \rvert \le 2 \lvert x \rvert$. Vậy $F$ là $3$-Lipschitz.

*Từ $g$ đến $\theta$.* Đặt $\theta = g/\lvert g \rvert$. Vectơ này xác định với xác suất $1$, và theo @lem:rvd-direction, nó có phân phối đều trên mặt cầu và độc lập với $\lvert g \rvert$. Vậy $\mathbb{E} F(g) = \mathbb{E} \lvert g \rvert \cdot \mathbb{E} f(\theta) = 0$, và @eq:cms-gauss-mgf với $L = 3$ cho
$$ \mathbb{E} \exp\big( \lambda \lvert g \rvert f(\theta) \big) \le e^{9\pi^2\lambda^2/8} \qquad (\lambda \in \mathbb{R}) . $$
Đặt $m = \mathbb{E} \lvert g \rvert$. Với mỗi giá trị cố định $\xi$ của $\theta$, bất đẳng thức Jensen (@prop:lsp-jensen) cho $\mathbb{E} \exp(\lambda \lvert g \rvert f(\xi)) \ge \exp(\lambda m f(\xi))$. Theo tính độc lập và định lý Tonelli
$$ \mathbb{E} \exp\big( \lambda m f(\theta) \big) \le e^{9\pi^2\lambda^2/8} . $$ {#eq:cms-sphere-mgf}

*Đuôi.* Theo cận Chernoff, $\mathbb{P}(f(\theta) \ge t) \le \exp(-\lambda m t + 9\pi^2\lambda^2/8)$ với $\lambda \ge 0$. Chọn $\lambda = 4mt/(9\pi^2)$, ta được $\exp(-2m^2t^2/(9\pi^2))$. Với $n \ge 2$ ta có $m^2 \ge n - 1 \ge \frac n2$ theo @exr:rvd-variance-half, và với $n = 1$ ta có $m^2 = \frac2\pi > \frac12$. Vậy $\mathbb{P}(f(\theta) \ge t) \le e^{-nt^2/(9\pi^2)}$. Áp dụng cận này cho $-f$, ta được @eq:cms-sphere.
:::

Số mũ có cỡ đúng theo $n$. Hàm $f(\xi) = \xi_1$ có phương sai $\frac1n$, nên độ lệch của nó so với kỳ vọng không thể có cỡ nhỏ hơn $1/\sqrt n$ (@exr:cms-exponent). Hằng số $\frac1{9\pi^2} = 0.0113$ còn xa hằng số tốt nhất. Phương pháp đẳng chu cho $\frac14$ đối với độ lệch so với trung vị (@prop:cms-half-measure).

::: example ex:cms-subspace (Khoảng cách đến một không gian con)
Cho $V \subseteq \mathbb{R}^n$ là một không gian con có số chiều $k$ với $1 \le k < n$. Khoảng cách $d(\theta, V)$ là độ dài hình chiếu của $\theta$ lên $V^\perp$, và là một hàm $1$-Lipschitz. Theo @prop:rvd-gallery, mỗi cơ sở trực chuẩn của $V^\perp$ cho $\mathbb{E} \, d(\theta, V)^2 = \frac{n-k}n$.

Ta tính được kỳ vọng. Hình chiếu của $g$ lên $V^\perp$ là một vectơ Gauss chuẩn tắc của $V^\perp$, và độ dài của nó là $\lvert g \rvert \, d(\theta, V)$ với hai nhân tử độc lập. Vậy
$$ \mathbb{E} \, d(\theta, V) = \frac{\mathbb{E} \lvert g^{(n-k)} \rvert}{\mathbb{E} \lvert g^{(n)} \rvert} , $$ {#eq:cms-subspace-mean}
trong đó $g^{(j)}$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^j$. Với $n = 1000$ và $k = 900$, kỳ vọng là $0.3155$, gần với $\sqrt{0.1} = 0.3162$, và độ lệch chuẩn là $0.021$.
:::

::: check chk:cms-sphere
1. Phần nào của chứng minh dùng $\mathbb{E} f(\theta) = 0$?
2. Khi $n = 1$, với những $t$ nào thì @eq:cms-sphere với $c = \frac1{9\pi^2}$ cho thông tin?
3. Cho $f$ là $1$-Lipschitz trên mặt cầu bán kính $\sqrt n$ trong $\mathbb{R}^n$. Từ đó suy ra cận nào cho $f(\sqrt n \, \theta)$?
:::
