---
title: "Hệ gradient và hệ Hamilton"
source: content/N4-ordinary-differential-equations/10-lyapunov/06-lyap-gradient-hamiltonian.md
source_hash: "43ae6cab"
translator: agent
reviewed_by: ""
---

Với hầu hết các hệ, rất khó tìm một hàm Lyapunov. Có hai lớp hệ lớn đi kèm sẵn một hàm như vậy. Trong một hệ gradient, trường hướng xuống dốc của một hàm $V$, nên $V$ giảm dọc theo mọi nghiệm. Trong một hệ Hamilton, trường chạy dọc theo các tập mức của một hàm $H$, nên $H$ không đổi. Con lắc thuộc lớp thứ hai, và ma sát đẩy nó về phía lớp thứ nhất.

## Hệ gradient

::: definition def:lyap-gradient-system (Hệ gradient)
Cho $V \colon W \to \mathbb{R}$ thuộc lớp $C^2$ trên một tập mở $W \subseteq \mathbb{R}^n$. Hệ
$$ \mathbf{x}' = -\nabla V(\mathbf{x}) $$ {#eq:lyap-gradient}
được gọi là **hệ gradient** của $V$.
:::

::: lean def:lyap-gradient-system
:::

Trường $-\nabla V$ thuộc lớp $C^1$, nên nghiệm tồn tại và duy nhất. Các điểm cân bằng là các điểm tới hạn của $V$, nơi [[gradient|gradient]] triệt tiêu. Theo @eq:lyap-vdot,
$$ \dot V = \nabla V \cdot (-\nabla V) = -\lVert \nabla V \rVert^2 , $$ {#eq:lyap-gradient-vdot}
và đại lượng này âm tại mọi điểm không phải là điểm cân bằng. Tại một điểm chính quy, trường trực giao với tập mức của $V$ đi qua điểm đó, và hướng về phía các giá trị thấp hơn.

::: proposition prop:lyap-gradient (Các tính chất của một hệ gradient)
Cho $\mathbf{x}' = -\nabla V(\mathbf{x})$ là một hệ gradient trên $W$.

1. Dọc theo mỗi nghiệm không phải là điểm cân bằng, $V$ giảm ngặt. Đặc biệt, hệ không có nghiệm tuần hoàn nào ngoài các điểm cân bằng.
2. Nếu $\mathbf{p}$ là một cực tiểu địa phương chặt của $V$ và không có điểm tới hạn nào khác của $V$ nằm gần $\mathbf{p}$, thì $\mathbf{p}$ ổn định tiệm cận.
3. Nếu một nghiệm ở lại trong một tập con compact của $W$ với mọi $t \ge 0$, thì mỗi điểm giới hạn của nó là một điểm cân bằng.
:::

::: proof
1. Theo tính duy nhất, một nghiệm đi qua một điểm có $\nabla V \ne \mathbf{0}$ không bao giờ tới một điểm cân bằng. Vậy @eq:lyap-gradient-vdot âm tại mọi thời điểm, và $V(\mathbf{x}(t))$ giảm ngặt. Một nghiệm tuần hoàn với chu kỳ $T > 0$ sẽ có $V(\mathbf{x}(T)) = V(\mathbf{x}(0))$.

2. Chọn một hình cầu $B_r$ tâm $\mathbf{p}$ trong $W$ mà trên đó $V(\mathbf{x}) > V(\mathbf{p})$ với $\mathbf{x} \ne \mathbf{p}$ và $\nabla V(\mathbf{x}) \ne \mathbf{0}$ với $\mathbf{x} \ne \mathbf{p}$. Khi đó $V - V(\mathbf{p})$ là một hàm Lyapunov chặt tại $\mathbf{p}$ trên $B_r$, theo @eq:lyap-gradient-vdot. Áp dụng @thm:lyap-asymptotic.

3. Cho $\mathbf{x}(t)$ ở lại trong tập compact $K$. Như trong chứng minh @thm:lyap-lasalle, $V(\mathbf{x}(t))$ giảm tới một giới hạn $L$, $V = L$ trên $\omega(\boldsymbol{\xi})$, và $\dot V = 0$ tại mỗi điểm của $\omega(\boldsymbol{\xi})$, vì $\omega(\boldsymbol{\xi})$ bất biến (@lem:lyap-limit-set). Theo @eq:lyap-gradient-vdot, $\nabla V = \mathbf{0}$ ở đó.
:::

::: lean prop:lyap-gradient
:::

Tuyến tính hóa tại một điểm cân bằng $\mathbf{p}$ là $A = -D^2 V(\mathbf{p})$, tức là đối của [[hessian-matrix|ma trận Hesse]] của $V$. Nó đối xứng (@prop:hessian-symmetric), nên các trị riêng của nó là thực. Do đó một hệ gradient không có điểm tiêu và không có tâm gần một điểm cân bằng mà tại đó ma trận Hesse khả nghịch. Khi ma trận Hesse xác định dương, $\mathbf{p}$ là một cực tiểu địa phương chặt (@thm:second-derivative-test-rn), và mọi trị riêng của $A$ đều âm.

::: example ex:lyap-gradient-two-wells (Hai giếng)
Xét $V = x_1^4 - 2 x_1^2 + x_2^2$ trên $\mathbb{R}^2$. Hệ gradient là
$$ x_1' = 4 x_1 - 4 x_1^3 , \qquad x_2' = -2 x_2 . $$
Các điểm tới hạn là $\mathbf{0}$ và $(\pm 1, 0)$. Tại $(\pm 1, 0)$ ma trận Hesse là $\operatorname{diag}(8, 2)$, nên các điểm này là cực tiểu chặt với $V = -1$, và chúng ổn định tiệm cận. Tại $\mathbf{0}$ ma trận Hesse là $\operatorname{diag}(-4, 2)$, và tuyến tính hóa $\operatorname{diag}(4, -2)$ là một điểm yên ngựa.

Ở đây hai phương trình không ràng buộc nhau, và ta có thể tìm chính xác các miền hút. Đường pha của $x_1' = 4 x_1 (1 - x_1^2)$ (@thm:foe-phase-line) cho thấy $x_1(t) \to 1$ khi $x_1(0) > 0$ và $x_1(t) \to -1$ khi $x_1(0) < 0$. Ngoài ra $x_2(t) = x_2(0) e^{-2t} \to 0$. Vậy miền hút của $(1, 0)$ là nửa mặt phẳng $x_1 > 0$, và miền hút của $(-1, 0)$ là nửa mặt phẳng $x_1 < 0$. Các nghiệm trên trục $x_2$ dần tới điểm yên ngựa. @fig:lyap-gradient cho thấy các quỹ đạo.
:::

::: figure fig:lyap-gradient {fig=n4-lyap-gradient width=1.0}
Hệ gradient của $V = x_1^4 - 2 x_1^2 + x_2^2$. Các đường mức của $V$ được vẽ với $V = -0.75, -0.4, 0, 0.6, 1.6$, và đường $V = 0$ là một hình số tám đi qua điểm yên ngựa tại $\mathbf{0}$. Các quỹ đạo (màu nhấn) cắt các đường mức theo góc vuông và chạy xuống cực tiểu ở phía của chúng. Trục $x_2$ ngăn cách hai miền hút.
:::

## Hệ Hamilton

Cho $n = 2m$, và viết $\mathbf{x} = (\mathbf{u}, \mathbf{v})$ với $\mathbf{u}, \mathbf{v} \in \mathbb{R}^m$. Trong cơ học, $\mathbf{u}$ chứa các vị trí và $\mathbf{v}$ chứa các động lượng. Cho
$$ J = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix} , $$
với các khối $0$ và $I$ cỡ $m \times m$. Khi đó $J^{\mathsf T} = -J$.

::: definition def:lyap-hamiltonian (Hệ Hamilton)
Cho $H \colon W \to \mathbb{R}$ thuộc lớp $C^2$ trên một tập mở $W \subseteq \mathbb{R}^{2m}$. Hệ
$$ \mathbf{x}' = J \nabla H(\mathbf{x}) , \qquad \text{tức là} \qquad \mathbf{u}' = \frac{\partial H}{\partial \mathbf{v}} , \quad \mathbf{v}' = -\frac{\partial H}{\partial \mathbf{u}} , $$ {#eq:lyap-hamiltonian}
được gọi là **hệ Hamilton** của $H$. Hàm $H$ là hàm Hamilton của hệ.
:::

::: lean def:lyap-hamiltonian
:::

Con lắc $x_1' = x_2$, $x_2' = -\sin x_1$ là hệ Hamilton của năng lượng $H = \frac12 x_2^2 + 1 - \cos x_1$, với $m = 1$. Trong mặt phẳng, $J \nabla H$ là gradient quay đi một góc vuông, nên trường tiếp xúc với các đường mức của $H$.

::: proposition prop:lyap-hamiltonian (Các tính chất của một hệ Hamilton)
Cho $\mathbf{x}' = J \nabla H(\mathbf{x})$ là một hệ Hamilton trên $W$.

1. $H$ là một [[first-integral|tích phân đầu]]: nó không đổi dọc theo mọi nghiệm.
2. Nếu $\mathbf{p}$ là một cực tiểu địa phương chặt hoặc một cực đại địa phương chặt của $H$, thì $\mathbf{p}$ là một điểm cân bằng, và nó ổn định nhưng không ổn định tiệm cận.
:::

::: proof
1. Theo @eq:lyap-vdot, $\dot H = \nabla H \cdot J \nabla H = \nabla H^{\mathsf T} J \nabla H$. Số này bằng chuyển vị của nó $\nabla H^{\mathsf T} J^{\mathsf T} \nabla H = -\dot H$, nên $\dot H = 0$.

2. Tại một cực trị địa phương $\nabla H(\mathbf{p}) = \mathbf{0}$, nên $\mathbf{p}$ là một điểm cân bằng. Cho $\mathbf{p}$ là một cực tiểu địa phương chặt. Trên một hình cầu $B_r$ tâm $\mathbf{p}$, hàm $H - H(\mathbf{p})$ dương trừ tại $\mathbf{p}$, và đạo hàm của nó dọc theo các nghiệm bằng $0$. Vậy nó là một hàm Lyapunov, và $\mathbf{p}$ ổn định theo @thm:lyap-stability. Với một cực đại chặt, dùng $H(\mathbf{p}) - H$, hàm này cũng không đổi dọc theo các nghiệm.

Giả sử $\mathbf{p}$ ổn định tiệm cận, với mọi nghiệm xuất phát từ $B_\eta$ dần tới $\mathbf{p}$. Với $\boldsymbol{\xi} \in B_\eta$, $H(\boldsymbol{\xi}) = H(\varphi_t(\boldsymbol{\xi})) \to H(\mathbf{p})$, nên $H(\boldsymbol{\xi}) = H(\mathbf{p})$. Với $\boldsymbol{\xi} \ne \mathbf{p}$ gần $\mathbf{p}$, điều này mâu thuẫn với tính chặt của cực trị.
:::

::: lean prop:lyap-hamiltonian
:::

Mệnh đề nói nhiều hơn tuyến tính hóa. Tại một điểm cân bằng, tuyến tính hóa là $A = J \, D^2 H(\mathbf{p})$. Với $m = 1$, vết của nó bằng $0$, nên các trị riêng của nó là $\pm \lambda$ với $\lambda$ thực hoặc thuần ảo. Khi ma trận Hesse xác định, chúng thuần ảo, và tuyến tính hóa không quyết định được (Mục 10.1). Divergence của $J \nabla H$ cũng bằng $0$, nên theo @thm:dep-liouville mọi ánh xạ thời gian $t$ có đạo hàm với định thức $1$: dòng bảo toàn diện tích.

::: example ex:lyap-double-well (Một hạt trong giếng kép)
Xét $H = \frac12 x_2^2 + \frac14 x_1^4 - \frac12 x_1^2$. Hệ Hamilton là
$$ x_1' = x_2 , \qquad x_2' = x_1 - x_1^3 . $$
Nó mô tả một hạt trong thế $\frac14 x_1^4 - \frac12 x_1^2$, có hai giếng tại $x_1 = \pm 1$. Các điểm cân bằng là $\mathbf{0}$ và $(\pm 1, 0)$. Tại $(\pm 1, 0)$ ma trận Hesse của $H$ là $\operatorname{diag}(2, 1)$, nên các điểm này là cực tiểu chặt với $H = -\frac14$. Theo @prop:lyap-hamiltonian chúng ổn định và không ổn định tiệm cận. Các tuyến tính hóa của chúng có các trị riêng $\pm i\sqrt2$.

Tại $\mathbf{0}$ tuyến tính hóa là $x_1' = x_2$, $x_2' = x_1$, với các trị riêng $\pm 1$, nên $\mathbf{0}$ không ổn định. Mỗi quỹ đạo nằm trong một tập mức của $H$. Với $-\frac14 < c < 0$, tập mức $H = c$ gồm hai đường cong kín, mỗi đường trong một giếng, và với $c > 0$ nó là một đường cong kín bao quanh cả hai giếng. Trường không triệt tiêu trên các đường cong này, nên mỗi đường là một quỹ đạo tuần hoàn. @fig:lyap-hamiltonian cho thấy chúng. So sánh với @fig:lyap-gradient: hệ gradient của cùng một loại hàm có các quỹ đạo cắt ngang các đường mức, còn hệ Hamilton có các quỹ đạo chạy dọc theo các đường mức.
:::

::: figure fig:lyap-hamiltonian {fig=n4-lyap-hamiltonian width=1.0}
Hệ Hamilton của $H = \frac12 x_2^2 + \frac14 x_1^4 - \frac12 x_1^2$. Các quỹ đạo là các đường mức $H = -0.2$ và $-0.1$ bên trong hai giếng và $H = 0.15$ và $0.6$ bao quanh cả hai giếng. Chúng chạy theo chiều kim đồng hồ. Hình số tám $H = 0$ (màu nhấn) gồm điểm yên ngựa tại $\mathbf{0}$ và hai quỹ đạo dần tới nó khi $t \to \infty$ và khi $t \to -\infty$.
:::

Ma sát biến một hệ Hamilton thành một hệ có $H$ giảm. Với con lắc tắt dần của @ex:lyap-damped-pendulum, $\dot H = -b x_2^2$, và điểm cân bằng ổn định trở thành ổn định tiệm cận.

::: pitfall pit:lyap-euler-energy (Một phương pháp số có thể làm thay đổi tính ổn định)
Một quỹ đạo tính bằng máy của một hệ Hamilton không nhất thiết giữ $H$ không đổi. Với $x_1' = x_2$, $x_2' = -x_1$, một bước của phương pháp Euler với bước $h$ biến $(x_1, x_2)$ thành $(x_1 + h x_2, x_2 - h x_1)$. Một phép tính ngắn cho $(x_1 + h x_2)^2 + (x_2 - h x_1)^2 = (1 + h^2)(x_1^2 + x_2^2)$. Vậy các điểm tính được xoắn ốc ra ngoài, và tâm ổn định trông như không ổn định. Phương pháp Runge-Kutta cổ điển (@alg:foe-rk4) làm $H$ thay đổi ít hơn nhiều, nhưng cũng không giữ nó chính xác. Hãy kiểm tra giá trị của $H$ dọc theo một quỹ đạo tính được trước khi tin vào hình vẽ của nó.
:::

::: check chk:lyap-gradient-hamiltonian
1. $x_1' = -2 x_1$, $x_2' = -4 x_2$ có phải là một hệ gradient không? $x_1' = x_2$, $x_2' = -x_1$ có phải không?
2. Tìm một hàm Hamilton $H$ cho $x_1' = x_2$, $x_2' = -x_1 + x_1^2$. Những điểm cân bằng nào ổn định?
3. Tuyến tính hóa của một hệ gradient tại một điểm cân bằng có thể có các trị riêng $\pm i$ không?
:::
