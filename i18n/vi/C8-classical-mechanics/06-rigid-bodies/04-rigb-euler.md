---
title: "Các phương trình Euler"
source: content/C8-classical-mechanics/06-rigid-bodies/04-rigb-euler.md
source_hash: "18b43415"
translator: agent
reviewed_by: ""
---

Một vật rắn tự do không có thế năng phụ thuộc vào $R$. Lagrangian của nó là động năng. Mục này tìm các chuyển động của nó trong hai bước: một vectơ không đổi trong không gian, rồi ảnh của nó trong vật.

## Lagrangian và đối xứng của nó

Trên $Q = SO(3)$ đặt
$$ L(R, R') = T = \tfrac12\,\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega} , \qquad \hat{\boldsymbol{\Omega}} = R^{\mathsf T}R' . $$ {#eq:rigb-lagrangian}
Vì $\mathbb{I}$ xác định dương, $2T$ là một mêtric Riemann trên $SO(3)$, và $(SO(3), L)$ là một hệ tự nhiên. Theo @prop:lagm-second-order-field mỗi $R(0)$ và $R'(0)$ thuộc về đúng một chuyển động tối đại.

Cho $B$ là một phép quay không đổi. Khi đó $(BR)^{\mathsf T}(BR)' = R^{\mathsf T}B^{\mathsf T}BR' = R^{\mathsf T}R'$. Vậy $\boldsymbol{\Omega}$ và $L$ không thay đổi dưới các phép tịnh tiến trái $R \mapsto BR$. Việc quay vật trước, $R \mapsto RB$, đổi $\boldsymbol{\Omega}$ thành $B^{\mathsf T}\boldsymbol{\Omega}$, và nói chung điều này làm thay đổi $L$.

::: theorem thm:rigb-euler-equations (Các phương trình Euler)
Cho $\mathbb{I}$ xác định dương. Dọc theo mỗi chuyển động của vật tự do @eq:rigb-lagrangian mômen động lượng $\mathbf{M}_s = R\,\mathbb{I}\boldsymbol{\Omega}$ trong không gian không đổi, và trong vật $\mathbf{M} = \mathbb{I}\boldsymbol{\Omega}$ thỏa mãn
$$ \mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega} . $$ {#eq:rigb-euler}
Trong các trục chính,
$$ \begin{aligned} I_1\Omega_1' &= (I_2 - I_3)\,\Omega_2\Omega_3 , \\ I_2\Omega_2' &= (I_3 - I_1)\,\Omega_3\Omega_1 , \\ I_3\Omega_3' &= (I_1 - I_2)\,\Omega_1\Omega_2 . \end{aligned} $$ {#eq:rigb-euler-components}
Ngược lại, nếu $\boldsymbol{\Omega}$ là nghiệm của @eq:rigb-euler và $R' = R\hat{\boldsymbol{\Omega}}$ với $R(0) \in SO(3)$, thì $R$ là một chuyển động của vật tự do.
:::

::: proof
Cố định $\mathbf{w} \in \mathbb{R}^3$. Các phép quay $h_s(R) = e^{s\hat{\mathbf{w}}}R$ là một nhóm một tham số các đối xứng (@def:symn-symmetry). Theo định lý Noether (@thm:symn-noether), đạo hàm của $L$ theo vận tốc theo hướng $\frac{d}{ds}\big|_{s=0}h_s(R) = \hat{\mathbf{w}}R$ không đổi dọc theo một chuyển động. Ta tính nó. Theo @eq:rigb-cross-rotation, $\hat{\mathbf{w}}R = R\hat{\mathbf{u}}$ với $\mathbf{u} = R^{\mathsf T}\mathbf{w}$. Vậy vận tốc $R' + s\hat{\mathbf{w}}R$ có vận tốc góc $\boldsymbol{\Omega} + s\mathbf{u}$, và
$$ \frac{d}{ds}\Big|_{s=0}\tfrac12\,\mathbb{I}(\boldsymbol{\Omega} + s\mathbf{u}) \cdot (\boldsymbol{\Omega} + s\mathbf{u}) = \mathbb{I}\boldsymbol{\Omega} \cdot R^{\mathsf T}\mathbf{w} = \mathbf{M}_s \cdot \mathbf{w} . $$
Điều này không đổi với mỗi $\mathbf{w}$, nên $\mathbf{M}_s$ không đổi. Bây giờ lấy đạo hàm $\mathbf{M}_s = R\mathbf{M}$:
$$ \mathbf{0} = R'\mathbf{M} + R\mathbf{M}' = R\bigl(\boldsymbol{\Omega} \times \mathbf{M} + \mathbf{M}'\bigr) . $$
Do đó $\mathbf{M}' = -\boldsymbol{\Omega} \times \mathbf{M} = \mathbf{M} \times \boldsymbol{\Omega}$. Thành phần thứ nhất của $\mathbf{M} \times \boldsymbol{\Omega}$ là $M_2\Omega_3 - M_3\Omega_2 = (I_2 - I_3)\Omega_2\Omega_3$, và các thành phần khác suy ra bằng cách đổi vòng quanh các chỉ số.

Với chiều ngược lại, chuyển động có cùng $R(0)$ và $R'(0)$ cho một $\boldsymbol{\Omega}$ là nghiệm của @eq:rigb-euler với cùng điểm xuất phát. Theo tính duy nhất của nghiệm (@thm:exu-picard-lindelof) đây là $\boldsymbol{\Omega}$ đã cho. Khi đó cả hai phép quay là nghiệm của phương trình tuyến tính $R' = R\hat{\boldsymbol{\Omega}}$ với cùng điểm xuất phát, nên chúng bằng nhau.
:::

::: lean thm:rigb-euler-equations
:::

Đây là các **phương trình Euler của vật rắn** [@euler1765; @arnold1989, §29]. Chúng không chứa $R$. Vậy bạn có thể tìm $\boldsymbol{\Omega}$ trước, và $R$ sau. Trong @exr:rigb-lagrange-so3 bạn suy ra chúng từ các phương trình Lagrange mà không dùng định lý Noether.

::: pitfall pit:rigb-sign (Dấu phụ thuộc vào hệ quy chiếu)
Trong không gian $\mathbf{M}_s' = \mathbf{0}$. Trong vật, cùng mũi tên đó có $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$, vì vật quay ra khỏi nó. Với $\boldsymbol{\Omega} \times \mathbf{M}$ thay cho $\mathbf{M} \times \boldsymbol{\Omega}$ bạn được chuyển động với thời gian đảo ngược.
:::

## Khi có mômen lực

Cho lực $\mathbf{F}_i$ tác dụng lên điểm $\mathbf{x}_i$, theo các thành phần trong không gian, và cho các ràng buộc của vật là lý tưởng. Khi đó
$$ \mathbf{M}_s' = \sum_i\mathbf{x}_i \times \mathbf{F}_i , \qquad \mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega} + \mathbf{N} , \qquad \mathbf{N} = R^{\mathsf T}\sum_i\mathbf{x}_i \times \mathbf{F}_i . $$ {#eq:rigb-torque}
Bạn chứng minh điều này trong @exr:rigb-torque từ nguyên lý d’Alembert. Với $\mathbf{F}_i = \mathbf{0}$ nó cho một chứng minh thứ hai rằng $\mathbf{M}_s$ không đổi. Các con quay của @sec:rigb-top cần đến nó.

## Hai tích phân

::: proposition prop:rigb-integrals (Năng lượng và độ dài của mômen động lượng)
Cho $I_1, I_2, I_3 > 0$. Các hàm
$$ 2E = I_1\Omega_1^2 + I_2\Omega_2^2 + I_3\Omega_3^2 , \qquad \lvert\mathbf{M}\rvert^2 = I_1^2\Omega_1^2 + I_2^2\Omega_2^2 + I_3^2\Omega_3^2 $$ {#eq:rigb-integrals}
là các tích phân đầu của các phương trình Euler. Mọi nghiệm tồn tại với mọi $t \in \mathbb{R}$.
:::

::: lean prop:rigb-integrals
:::

Chứng minh là @exr:rigb-integrals. Giá trị của $E$ là năng lượng $T$. Độ dài $\lvert\mathbf{M}\rvert = \lvert\mathbf{M}_s\rvert$ là tất cả những gì vật có thể thấy được của vectơ không đổi $\mathbf{M}_s$, vì nó không biết vị trí của chính mình.

::: example ex:rigb-symmetric (Vật tự do đối xứng)
Cho $I_1 = I_2$. Khi đó $\Omega_3' = 0$. Với hằng số $\kappa = \frac{I_3 - I_1}{I_1}\Omega_3$ hai phương trình còn lại là $\Omega_1' = -\kappa\Omega_2$ và $\Omega_2' = \kappa\Omega_1$. Vậy $\boldsymbol{\Omega}$ quay trong vật quanh trục thứ ba với tốc độ $\kappa$.

Trong không gian, $\mathbf{M} = I_1\boldsymbol{\Omega} + (I_3 - I_1)\Omega_3\mathbf{e}_3$ cho $\boldsymbol{\Omega}_s = \mathbf{M}_s/I_1 - \kappa\,\mathbf{d}$, trong đó $\mathbf{d} = R\mathbf{e}_3$ là hướng của trục của vật. Vậy $\mathbf{d}' = \boldsymbol{\Omega}_s \times \mathbf{d} = (\mathbf{M}_s/I_1) \times \mathbf{d}$. Trục chuyển động trên một mặt nón tròn quanh $\mathbf{M}_s$ với tốc độ không đổi $\lvert\mathbf{M}\rvert/I_1$. Chuyển động này là tiến động đều. @exr:rigb-precession viết $R(t)$ thành tích của hai phép quay.
:::

::: check chk:rigb-euler
1. Một vật có $I_1 = I_2 = I_3$ có những nghiệm nào của các phương trình Euler? Nó chuyển động thế nào trong không gian?
2. Cho $I = (1, 2, 3)$, và cho $\Omega_1\Omega_2\Omega_3 > 0$ tại một thời điểm. Những số nào trong ba số $\lvert\Omega_i\rvert$ tăng tại thời điểm này?
3. Cuốn sách của câu hỏi mở đầu xuất phát với $\boldsymbol{\Omega}$ gần $(0, 1, 0)$ và sau đó có $\boldsymbol{\Omega}$ gần $(0, -1, 0)$. Trong không gian hướng của chuyển động quay không thay đổi nhiều. Cái gì đã lật?
:::
