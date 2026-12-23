---
title: Vật lý trong mặt phẳng
source: content/N5-complex-analysis/08-harmonic/07-harm-physics.md
source_hash: "3b8999ed"
translator: agent
reviewed_by: ""
---

Các hàm điều hòa mô tả các trạng thái cân bằng. Mục này đưa ra ba mô hình trong mặt phẳng và cho thấy một hàm chỉnh hình mô tả một dòng chảy như thế nào.

## Ba mô hình

Mô hình thứ nhất là nhiệt độ ở trạng thái dừng. Nhiệt trong một tấm phẳng truyền từ nơi nóng sang nơi lạnh, với thông lượng $-k \nabla T$ cho nhiệt độ $T$. Ở trạng thái dừng, lượng nhiệt rời mỗi đĩa nhỏ bằng lượng nhiệt đi vào nó. Vậy thông lượng có [[divergence|độ phân kỳ]] bằng $0$, và $\Delta T = 0$. Nhiệt độ ở mép xác định $T$ bên trong, theo @cor:harm-uniqueness.

Mô hình thứ hai là tĩnh điện học. Trong một miền không có điện tích, điện trường là $E = -\nabla \varphi$ với một thế $\varphi$, và định luật Gauss cho $\operatorname{div} E = 0$. Vậy $\varphi$ điều hòa. Một vật dẫn là một tập trên đó $\varphi$ không đổi.

Mô hình thứ ba là dòng chảy lý tưởng. Một dòng chảy phẳng với trường vận tốc $\mathbf{v}$ là không nén được khi $\operatorname{div} \mathbf{v} = 0$, và không xoáy khi rot $\partial_x v_2 - \partial_y v_1$ của nó bằng $0$. Trên một miền đơn liên, một trường không xoáy là một gradient, $\mathbf{v} = \nabla \varphi$, và khi đó tính không nén được nói rằng $\Delta \varphi = 0$.

## Thế phức

::: definition def:harm-complex-potential (Thế phức)
Cho $\varphi$ điều hòa trên một miền $U$, và cho $\psi$ là một liên hợp điều hòa của $\varphi$. Hàm chỉnh hình $\Phi = \varphi + i\psi$ là **thế phức** của dòng chảy với trường vận tốc $\nabla \varphi$. Hàm $\varphi$ là thế vận tốc, và $\psi$ là hàm dòng.
:::

::: lean def:harm-complex-potential
:::

Vận tốc, như một số phức, là $v = \varphi_x + i\varphi_y$. Các phương trình Cauchy-Riemann cho $\Phi' = \varphi_x + i\psi_x = \varphi_x - i\varphi_y$. Vậy
$$ v = \overline{\Phi'(z)} , \qquad |v| = |\Phi'(z)| . $$ {#eq:harm-velocity}
Các hạt chất lỏng chuyển động dọc theo các đường mức của $\psi$. Dọc theo một quỹ đạo $\gamma$ của một hạt, $\frac{d}{ds} \psi(\gamma(s)) = \nabla \psi \cdot \nabla \varphi = 0$ theo @sec:harm-conjugates. Các đường mức này là các đường dòng. Tại nơi $\Phi' = 0$ chất lỏng đứng yên; các điểm này là các điểm dừng.

Ví dụ đơn giản nhất là $\Phi(z) = Uz$ với $U > 0$. Các đường dòng của nó là các đường nằm ngang, và dòng chảy có vận tốc không đổi $U$ hướng sang phải. @exr:harm-source-vortex xét các dòng chảy với $\Phi = \log z$ và $\Phi = -i \log z$. Chúng là một nguồn tại $0$ và một xoáy quanh $0$.

## Dòng chảy quanh một đĩa

::: example ex:harm-flow-disc (Một đĩa trong một dòng chảy đều)
Cho $\Phi(z) = z + 1/z$ trên $|z| > 1$. Với $z = x + iy$,
$$ \psi(z) = \operatorname{Im} \Big( z + \frac{1}{z} \Big) = y - \frac{y}{x^2 + y^2} . $$
Trên đường tròn đơn vị $\psi = 0$, nên đường tròn là một đường dòng và không có chất lỏng nào đi qua nó. Khi $z \to \infty$, $\Phi'(z) = 1 - 1/z^2 \to 1$, và dòng chảy tiến tới dòng chảy đều với vận tốc $1$. Các điểm dừng là $z = \pm 1$, nơi $\Phi' = 0$. Tại $z = \pm i$ tốc độ là $|1 - 1/i^2| = 2$, gấp đôi tốc độ ở xa.
:::

@fig:harm-flow cho thấy các đường dòng. Chất lỏng tách ra tại $-1$, chảy nhanh hơn qua phía trên và phía dưới của đĩa, và nhập lại tại $1$.

::: figure fig:harm-flow {fig=n5-harm-flow width=0.7}
Các đường dòng $\psi = c$ của dòng chảy $\Phi(z) = z + 1/z$ quanh đĩa đơn vị, với $c = 0, \pm 0.25, \pm 0.5, \pm 1, \pm 1.5$. Đường dòng $\psi = 0$ gồm phần trục thực bên ngoài đĩa và đường tròn đơn vị. Các điểm dừng $\pm 1$ được đánh dấu. Gần $\pm i$ các đường dòng dồn sát nhau, nơi tốc độ bằng $2$.
:::

Chương 9 đưa phần ngoài của đĩa thành phần ngoài của các hình khác bằng các ánh xạ bảo giác. Một hàm điều hòa hợp với một ánh xạ bảo giác vẫn điều hòa, và vì vậy dòng chảy này cho dòng chảy quanh một cánh máy bay.

## Nửa mặt phẳng

Bài toán Dirichlet trên nửa mặt phẳng trên $\mathbb{H} = \{ \operatorname{Im} z > 0 \}$ có nhân riêng của nó. Với $y > 0$ đặt
$$ Q_y(x) = \frac{1}{\pi} \frac{y}{x^2 + y^2} = \frac{1}{\pi} \operatorname{Im} \frac{1}{x - iy} . $$ {#eq:harm-half-kernel}
@fig:harm-half-plane cho thấy nhân này.

::: figure fig:harm-half-plane {fig=n5-harm-half-plane width=0.6}
Nhân Poisson $Q_y(x) = \frac{1}{\pi} \frac{y}{x^2 + y^2}$ của nửa mặt phẳng trên với $-3 \le x \le 3$ và các độ cao $y = 0.25$, $0.5$ và $1$. Các đỉnh là $1/(\pi y) \approx 1.27$, $0.64$ và $0.32$. Mỗi đường cong có tích phân $1$ trên $\mathbb{R}$.
:::

::: proposition prop:harm-half-plane (Bài toán Dirichlet trong nửa mặt phẳng) {lean="none: the Poisson integral of the half plane is not in Mathlib; the proof is long"}
Cho $g$ liên tục và bị chặn trên $\mathbb{R}$. Khi đó
$$ u(x + iy) = \int_{-\infty}^{\infty} Q_y(x - t) \, g(t) \, dt = \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{y \, g(t)}{(x - t)^2 + y^2} \, dt $$
điều hòa trên $\mathbb{H}$, $|u| \le \sup |g|$, và $u(z) \to g(x_0)$ khi $z \to x_0 \in \mathbb{R}$ từ $\mathbb{H}$.
:::

::: proof
Nhân dương, và $\int_{-\infty}^{\infty} Q_y(s) \, ds = \frac{1}{\pi} \big[ \arctan(s/y) \big]_{-\infty}^{\infty} = 1$. Vậy tích phân hội tụ và $|u| \le \sup |g|$. Với $\delta > 0$ khối lượng của $Q_y$ bên ngoài $[-\delta, \delta]$ là $1 - \frac{2}{\pi} \arctan(\delta/y)$, đại lượng này tiến tới $0$ khi $y \to 0$. Với hai sự kiện này, chứng minh của @thm:harm-dirichlet-disc cho các giá trị biên. Với $z = x + iy$ ta có $Q_y(x - t) = \frac{1}{\pi} \operatorname{Im} \frac{1}{t - z}$. Vậy tích phân trên $[-n, n]$ là phần ảo của một hàm chỉnh hình theo $z$ (@prop:cif-integral-holomorphic), và nó điều hòa. Các phần đuôi tiến tới $0$ đều địa phương trên $\mathbb{H}$, và giới hạn đều địa phương của các hàm điều hòa là hàm điều hòa (@thm:harm-mean-value-converse).
:::

Nghiệm không duy nhất: $u + cy$ có cùng các giá trị biên với mọi $c$. Nhưng nó là nghiệm bị chặn duy nhất (@exr:harm-unbounded). Trong xác suất, $Q_y$ là hàm mật độ của phân phối Cauchy với tham số tỉ lệ $y$.

::: check chk:harm-physics
1. Tìm các điểm dừng và tốc độ tại $z = 2$ của dòng chảy $\Phi(z) = z + 1/z$.
2. Dòng chảy nào có thế phức $\Phi(z) = z^2$ trên góc phần tư thứ nhất? Hãy mô tả các đường dòng của nó.
3. Dùng @prop:harm-half-plane để tìm hàm điều hòa bị chặn trên $\mathbb{H}$ với giá trị biên $1$ trên $(0, \infty)$ và $0$ trên $(-\infty, 0)$. Dữ liệu có một bước nhảy tại $0$, nhưng công thức vẫn đúng ở xa $0$.
:::
