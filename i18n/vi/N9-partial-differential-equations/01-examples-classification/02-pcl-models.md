---
title: Các phương trình mẫu
source: content/N9-partial-differential-equations/01-examples-classification/02-pcl-models.md
source_hash: "58ef610b"
translator: agent
reviewed_by: ""
---

Bốn phương trình đứng ở trung tâm của cuốn sách này. Mỗi phương trình đến từ một định luật cân bằng và một định luật cho thông lượng.

## Định luật cân bằng

Một đại lượng phân bố trong một tập mở $U \subseteq \mathbb{R}^3$ với mật độ $u(x, t)$, tức là một lượng trên một đơn vị thể tích. Thông lượng $\mathbf{F}(x, t)$ là một trường vectơ: trong một đơn vị thời gian, lượng $\mathbf{F} \cdot \nu$ đi qua một đơn vị diện tích có pháp tuyến đơn vị $\nu$. Một nguồn sinh ra lượng $f(x, t)$ trên một đơn vị thể tích và thời gian. Định luật cân bằng đúng với mỗi hộp đóng $Q \subseteq U$. Lượng trong $Q$ chỉ thay đổi do dòng chảy qua $\partial Q$ và do nguồn:
$$ \frac{d}{dt} \int_Q u \, dx = - \int_{\partial Q} \mathbf{F} \cdot \nu \, dS + \int_Q f \, dx . $$ {#eq:pcl-balance}
Ở đây $\nu$ là pháp tuyến hướng ra ngoài, nên $\mathbf{F} \cdot \nu > 0$ nghĩa là một sự mất mát (@fig:pcl-balance).

::: figure fig:pcl-balance {fig=n9-pcl-balance width=0.7}
Sự cân bằng trong một hộp từ $x$ đến $x + h$, với thông lượng $F$ dọc theo trục $x$. Lượng $F(x)$ đi vào ở bên trái, $F(x + h)$ đi ra ở bên phải, và nguồn thêm vào $f$.
:::

::: proposition prop:pcl-balance (Dạng vi phân của một định luật cân bằng) {lean="none: Mathlib has the divergence theorem only for boxes in Fin n to R, not for a vector field F(x, t) with a time derivative under the integral over all boxes"}
Cho $J$ là một khoảng mở. Cho $u$ và $u_t$ liên tục trên $U \times J$, cho $f$ liên tục, và cho $\mathbf{F}(\cdot, t)$ thuộc lớp $C^1$ trên $U$ với $\operatorname{div} \mathbf{F}$ liên tục trên $U \times J$. Khi đó @eq:pcl-balance đúng với mọi hộp đóng $Q \subseteq U$ và mọi $t \in J$ khi và chỉ khi
$$ u_t + \operatorname{div} \mathbf{F} = f \qquad \text{trên } U \times J . $$ {#eq:pcl-balance-pde}
:::

::: proof
Cố định một hộp $Q$ và $t \in J$. Trên tập compact $Q \times [t - \eta, t + \eta] \subseteq U \times J$, hàm $u_t$ liên tục đều. Theo định lý giá trị trung bình, các tỉ sai phân của $u$ theo $t$ hội tụ đều về $u_t$ trên $Q$. Vậy $\frac{d}{dt} \int_Q u \, dx = \int_Q u_t \, dx$. Theo @thm:gauss-general, $\int_{\partial Q} \mathbf{F} \cdot \nu \, dS = \int_Q \operatorname{div} \mathbf{F} \, dx$. Vậy @eq:pcl-balance chính là khẳng định $\int_Q (u_t + \operatorname{div} \mathbf{F} - f) \, dx = 0$. Nếu @eq:pcl-balance-pde đúng thì khẳng định này đúng. Ngược lại, hàm dưới dấu tích phân liên tục và có tích phân bằng $0$ trên mỗi hộp, nên nó bằng $0$ theo @lem:sg-zero-integral.
:::

Chứng minh đúng trong mọi số chiều $n$, và Chương 3 phát biểu định lý divergence trong $\mathbb{R}^n$. Với $n = 1$, nó chỉ dùng $\int_a^b F_x \, dx = F(b) - F(a)$. Với $f = 0$, phương trình @eq:pcl-balance-pde là [[continuity-equation|phương trình liên tục]]. Một định luật thứ hai phải cho thông lượng.

## Bốn định luật cho thông lượng

Với sự vận chuyển, một chất lưu mang đại lượng đi với vận tốc không đổi $b \in \mathbb{R}^n$. Khi đó $\mathbf{F} = u b$, và
$$ u_t + b \cdot \nabla u = 0 . $$ {#eq:pcl-transport}
Với $g \in C^1(\mathbb{R}^n)$, hàm $u(x, t) = g(x - bt)$ là một nghiệm, theo quy tắc dây chuyền. Hình dạng di chuyển và không thay đổi.

Với nhiệt, cho $T(x, t)$ là một nhiệt độ. Nhiệt lượng trên một đơn vị thể tích là $\kappa T$, với một hằng số $\kappa > 0$ của vật liệu. Định luật Fourier nói rằng nhiệt truyền từ nơi nóng sang nơi lạnh, tỉ lệ với độ dốc của nhiệt độ: $\mathbf{F} = -\lambda \nabla T$, với hằng số $\lambda > 0$ [@fourier1822]. Vì $\operatorname{div} \nabla T = \Delta T$, định luật cân bằng cho $\kappa T_t = \lambda \Delta T$. Với $k = \lambda/\kappa$ và $u = T$, đây là [[heat-equation|phương trình truyền nhiệt]]
$$ u_t = k \, \Delta u . $$ {#eq:pcl-heat}

Với sóng, một sợi dây có khối lượng $\rho$ trên một đơn vị độ dài và lực căng $\tau$, cả hai đều không đổi, và $u(x, t)$ là độ dời nhỏ của nó. Đại lượng trong định luật cân bằng là động lượng, với mật độ $\rho u_t$. Phần dây bên phải $x$ kéo phần bên trái với lực thẳng đứng $\tau u_x(x, t)$, miễn là độ dốc nhỏ. Vậy thông lượng động lượng sang phải là $-\tau u_x$, và định luật cân bằng cho $\rho u_{tt} = \tau u_{xx}$. Với $c = \sqrt{\tau/\rho}$, đây là $u_{tt} = c^2 u_{xx}$. Một màng có thông lượng $-\tau \nabla u$, và với $n$ biến, [[wave-equation|phương trình sóng]] là
$$ u_{tt} = c^2 \Delta u . $$ {#eq:pcl-wave}

Ở trạng thái cân bằng, một nhiệt độ không thay đổi theo thời gian thỏa mãn phương trình Laplace
$$ \Delta u = 0 , $$ {#eq:pcl-laplace}
và các nghiệm của nó là các [[harmonic-function|hàm điều hòa]]. Với một nguồn $f$ không thay đổi theo thời gian, phương trình là $-\Delta u = f$, phương trình Poisson, khi $k = 1$.

Những từ ngữ vật lý này gợi ý các phương trình. Không chứng minh nào trong cuốn sách này dùng đến chúng.

::: example ex:pcl-models-check (Nghiệm của các phương trình mẫu)
Trong mặt phẳng, $x^2 - y^2$ và $e^x \cos y$ là điều hòa: các đạo hàm cấp hai là $2$ và $-2$, và $e^x \cos y$ và $-e^x \cos y$. Với mỗi $a \in \mathbb{R}$, hàm $e^{-k a^2 t} \sin ax$ là nghiệm của $u_t = k u_{xx}$, vì cả hai vế đều bằng $-k a^2 u$. Hàm $\sin(ax) \cos(act)$ là nghiệm của $u_{tt} = c^2 u_{xx}$, vì cả hai vế đều bằng $-a^2 c^2 u$. Vậy trong phương trình truyền nhiệt một hàm sin tiến về $0$, nhanh hơn khi $|a|$ lớn hơn, còn trong phương trình sóng nó dao động mãi mãi.
:::

## Một bản đồ các phương trình

Ba cái tên nữa hay gặp. Phương trình Burgers $u_t + u u_x = 0$ là một phương trình vận chuyển mà vận tốc chính là ẩn hàm, và Chương 10 chỉ ra rằng các nghiệm của nó có thể bị vỡ. Phương trình tấm $u_{tt} + \Delta^2 u = 0$, với $\Delta^2 u = \Delta(\Delta u)$, có cấp $4$. Phương trình Schrödinger $i u_t + \Delta u = 0$ có nghiệm phức, với $|u|^2$ là mật độ của một xác suất. @fig:pcl-map tập hợp các phương trình.

::: figure fig:pcl-map {fig=n9-pcl-map width=0.95}
Các phương trình của mục này. Các hàng cho cấp và các cột cho loại, theo Mục 1.3. Ba loại dành cho các phương trình thực cấp 2, nên cột cuối chứa các phương trình còn lại.
:::

::: check chk:pcl-models
1. Một dòng sông mang muối đi với vận tốc $b$, và muối cũng khuếch tán với thông lượng $-k \nabla u$. Mật độ $u$ thỏa mãn phương trình nào?
2. Với những số $a$ và $b$ nào thì $e^{at} \sin bx$ là nghiệm của $u_t = 3 u_{xx}$?
3. Trong định luật cân bằng, vì sao số hạng chứa $\mathbf{F} \cdot \nu$ có dấu trừ?
:::
