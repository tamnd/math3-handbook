---
title: "Các công thức trong tọa độ"
source: content/G12-lie-groups/05-haar-measure/04-lhaa-formulas.md
source_hash: "a244cacf"
translator: agent
reviewed_by: ""
---

Cho $\Phi \colon V \to G$ là một vi phôi từ một tập mở $V \subseteq \mathbb{R}^n$ lên một tập mở của $G$. [Vận tốc trái]{.idx} của đường cong tọa độ thứ $i$ là $\Phi^{-1}\partial_i\Phi = d(L_{\Phi^{-1}})\partial_i\Phi \in \mathfrak{g}$. Với một nhóm ma trận, nó là một tích của các ma trận. Cho $\omega$ là một $n$-dạng bất biến trái có giá trị $1$ trên một cơ sở cố định của $\mathfrak{g}$. Khi đó $\omega(\partial_1\Phi, \dots, \partial_n\Phi) = \det(\Phi^{-1}\partial_1\Phi, \dots, \Phi^{-1}\partial_n\Phi)$ trong cơ sở này. Vậy theo @lem:lhaa-density
$$ \int_{\Phi(V)} f \, d|\omega| = \int_V f(\Phi(t)) \, \big| \det(\Phi^{-1}\partial_1\Phi, \dots, \Phi^{-1}\partial_n\Phi) \big| \, dt . $$ {#eq:lhaa-velocities}
Đôi khi không cần tính toán gì.

::: example ex:lhaa-three-groups (Ba nhóm không cần tính toán)
**Các ma trận khả nghịch.** Trên $GL(n, \mathbb{R})$, độ đo $|\det x|^{-n} \, dx$ là một độ đo Haar trái và phải (@prop:rmk-haar-examples). Nhóm mở trong $\mathbb{R}^{n^2}$, và ánh xạ $x \mapsto gx$ tác động lên mỗi cột trong $n$ cột bởi $g$. Vậy định thức của nó là $(\det g)^n$, và các hàng cho cùng kết quả với $x \mapsto xg$.

**Nhóm Heisenberg.** Theo @eq:gliea-heisenberg, các phép tịnh tiến trái và phải của $\mathrm{Heis} = \mathbb{R}^3$ là các ánh xạ affine, có phần tuyến tính là ma trận tam giác với các số một trên đường chéo. Vậy $dx \, dy \, dz$ là một độ đo Haar trái và phải.

**Nhóm $SU(2)$.** Xem như các quaternion đơn vị, nó là $S^3$. Mục 5.1 đã cho thấy rằng độ đo mặt $\sigma$ bất biến. Vậy $\mu_{SU(2)} = \sigma/(2\pi^2)$ theo tính duy nhất.
:::

::: example ex:lhaa-euler (Các góc Euler)
Viết các phép quay thành $\Phi(\alpha, \beta, \gamma) = R_z(\alpha)R_y(\beta)R_z(\gamma)$ với $0 < \alpha, \gamma < 2\pi$ và $0 < \beta < \pi$, ở đó $R_y$ và $R_z$ là các phép xoay quanh $\mathbf{e}_2$ và $\mathbf{e}_3$. Ta đồng nhất $\mathfrak{so}(3)$ với $\mathbb{R}^3$. Theo @lem:gexp-left-velocity, ba vận tốc trái là $R_z(\gamma)^{-1}R_y(\beta)^{-1}\mathbf{e}_3$, $R_z(\gamma)^{-1}\mathbf{e}_2$ và $\mathbf{e}_3$. Ta nhân cả ba với $R_z(\gamma)$, và điều này không làm thay đổi định thức. Bây giờ $R_y(\beta)^{-1}\mathbf{e}_3 = (-\sin\beta, 0, \cos\beta)$, nên giá trị tuyệt đối của định thức là $\sin\beta$.

Ở đây ánh xạ $\Phi$ là đơn ánh. Nó chỉ bỏ sót các tích với $\beta \in \{0, \pi\}$ hoặc $\alpha = 0$ hoặc $\gamma = 0$. Các tích này là ảnh của các mặt và các đường cong, và có độ đo không. Tích phân của $\sin\beta$ là $2\pi \cdot 2 \cdot 2\pi = 8\pi^2$. Do đó
$$ d\mu_{SO(3)} = \frac{\sin\beta}{8\pi^2} \, d\alpha \, d\beta \, d\gamma . $$ {#eq:lhaa-euler}
Vậy $\alpha$, $\gamma$ và $\cos\beta$ phân phối đều, nhưng $\beta$ thì không (@fig:lhaa-euler).
:::

::: figure fig:lhaa-euler {fig=g12-lhaa-euler width=1.0}
Độ đo Haar của $SO(3)$ trong các góc Euler. (a) Mật độ $\frac12\sin\beta$ của góc $\beta$. Sáu dải có xác suất bằng nhau, và chúng rộng ở gần $0$ và $\pi$. (b) Điểm $R_z(\alpha)R_y(\beta)\mathbf{e}_3$ trên mặt cầu tạo với $\mathbf{e}_3$ góc $\beta$. Năm giá trị của $\beta$ giữa các dải cắt mặt cầu thành sáu đới có chiều cao bằng nhau, nên $\cos\beta$ phân phối đều.
:::

## Tọa độ loại một

Chọn một cơ sở của $\mathfrak{g}$, cho $dX$ là độ đo Lebesgue trong các tọa độ của nó, và cho $\omega$ là $n$-dạng bất biến trái có giá trị $1$ trên cơ sở này.

::: proposition prop:lhaa-exp-density (Độ đo Haar trong tọa độ loại một) {lean="none: phát biểu dùng ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $V \subseteq \mathfrak{g}$ là một tập mở mà trên đó $\exp$ là đơn ánh, sao cho không trị riêng nào của $\operatorname{ad} X$ với $X \in V$ có dạng $2\pi ik$ với một số nguyên $k \ne 0$. Khi đó $\exp$ là một vi phôi từ $V$ lên một tập mở, và với mỗi hàm Borel $f \ge 0$
$$ \int_{\exp V} f \, d|\omega| = \int_V f(\exp X) \, j(X) \, dX , \qquad j(X) = \Big| \det\frac{1 - e^{-\operatorname{ad} X}}{\operatorname{ad} X} \Big| = \prod_\lambda \Big| \frac{1 - e^{-\lambda}}{\lambda} \Big| . $$ {#eq:lhaa-exp-density}
Tích chạy qua các trị riêng $\lambda$ của $\operatorname{ad} X$ trên $\mathfrak{g} \otimes \mathbb{C}$ với bội của chúng, và một nhân tử với $\lambda = 0$ là $1$. Với độ đo Haar phải có cùng mật độ tại $e$, mật độ là $j(-X)$. Nếu $G$ liên thông và đơn modula thì
$$ j(X) = j(-X) = \prod_\lambda \Big| \frac{\sinh(\lambda/2)}{\lambda/2} \Big| . $$ {#eq:lhaa-exp-sinh}
:::

::: proof
Theo @cor:gexp-regular, $\exp$ là một vi phôi địa phương tại mỗi điểm của $V$, và nó là đơn ánh. Vậy nó là một vi phôi lên một tập mở. Theo @thm:gexp-derivative, các vận tốc trái của các đường cong tọa độ là các cột của ma trận của $\beta(\operatorname{ad} X)$. Ở đây $\beta$ không phải là một góc mà là hàm $\beta(z) = (1 - e^{-z})/z$ của Chương 2. Bây giờ @eq:lhaa-velocities cho tích phân với $j(X) = |\det\beta(\operatorname{ad} X)|$. Trên $\mathbb{C}$, ta có thể viết $\operatorname{ad} X$ thành một ma trận tam giác. Khi đó $\beta(\operatorname{ad} X)$ là ma trận tam giác với các số $\beta(\lambda)$ trên đường chéo.

Theo phần 2 của @prop:lhaa-modular, độ đo Haar phải có mật độ $\Delta_G(\exp X)^{-1}j(X)$. Đây là $|\det e^{\operatorname{ad} X}| \, j(X)$, và $e^z\beta(z) = \beta(-z)$, nên nó là $j(-X)$. Với một nhóm liên thông đơn modula, tổng của các $\lambda$ là $\operatorname{tr}\operatorname{ad} X = 0$, vì $1 = \det\operatorname{Ad}(\exp tX) = e^{t\operatorname{tr}\operatorname{ad} X}$ với mọi $t$. Vậy ta có thể nhân tích với $\prod_\lambda e^{\lambda/2} = 1$.
:::

Ảnh $\exp V$ có thể bỏ sót một tập có độ đo dương, như trong $SL(2, \mathbb{R})$. Nếu $\mathfrak{g}$ lũy linh thì mọi $\lambda$ là $0$ và $j = 1$. Điều này khớp với nhóm Heisenberg.

::: example ex:lhaa-so3-exp (Quả cầu các vectơ quay)
Một vectơ $X = \theta\mathbf{n} \in \mathbb{R}^3 = \mathfrak{so}(3)$ cho phép quay $\exp X = R(\mathbf{n}, \theta)$. Cho $V$ là quả cầu $\theta < \pi$. Ở đó $\exp$ là đơn ánh, và $\operatorname{ad} X$ là ánh xạ $\mathbf{y} \mapsto X \times \mathbf{y}$ với các trị riêng $0$ và $\pm i\theta$. Vậy
$$ j(X) = \Big( \frac{\sin(\theta/2)}{\theta/2} \Big)^2 . $$ {#eq:lhaa-so3-density}
Nó giảm từ $1$ tại tâm đến $4/\pi^2 \approx 0.405$ tại biên (@fig:lhaa-exp). Ảnh là toàn bộ $SO(3)$ trừ các phép xoay góc $180^\circ$. Các phép xoay này là ảnh của một mặt cầu, nên chúng có độ đo không. Tổng khối lượng là
$$ \int_0^\pi 4\pi\theta^2 \, \frac{4\sin^2(\theta/2)}{\theta^2} \, d\theta = 8\pi\int_0^\pi (1 - \cos\theta) \, d\theta = 8\pi^2 . $$
Vậy góc có mật độ $8\pi(1 - \cos\theta)/(8\pi^2) = (1 - \cos\theta)/\pi$, như trong @eq:lhaa-angle.
:::

::: figure fig:lhaa-exp {fig=g12-lhaa-exp width=1.0}
Độ đo Haar của $SO(3)$ trong quả cầu các vectơ quay. (a) Một mặt cắt qua tâm của quả cầu bán kính $\pi$. Các vành đậm hơn có mật độ lớn hơn. (b) Mật độ như một hàm của góc $\theta$, với giá trị $4/\pi^2$ tại $\theta = \pi$.
:::

::: check chk:lhaa-formulas
1. Một chương trình chọn đều ba góc Euler. Những phép quay nào xuất hiện quá thường xuyên?
2. Trong nhóm các ánh xạ $ax + b$, cho $X = xv_1 + yv_2$. Các trị riêng của $\operatorname{ad} X$ là $0$ và $x$. Tìm $j(X)$, và mật độ của độ đo Haar phải.
3. Vì sao @eq:lhaa-exp-density không đúng với $SO(3)$ và quả cầu $\theta < 2\pi$?
:::
