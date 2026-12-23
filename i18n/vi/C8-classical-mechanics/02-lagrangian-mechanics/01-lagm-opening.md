---
title: "Ràng buộc và cấu hình"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/01-lagm-opening.md
source_hash: "8c1e180b"
translator: agent
reviewed_by: ""
---

Một hệ gồm $N$ điểm trong không gian có vị trí $\mathbf{x} = (\mathbf{x}_1, \dots, \mathbf{x}_N) \in \mathbb{R}^d$ với $d = 3N$, hoặc $d = 2N$ với các điểm trong một mặt phẳng. Các thanh, đường ray và mặt không để các điểm đi khắp nơi. Mục này mô tả các vị trí còn lại [@arnold1989, §§17-18].

## Các ràng buộc holonom

Quả nặng của một con lắc có độ dài $\ell$ giữ phương trình $x^2 + y^2 = \ell^2$. Đây là một phương trình giữa các vị trí, và các vận tốc không xuất hiện trong nó.

::: definition def:lagm-holonomic-constraint (Ràng buộc holonom)
Cho $W \subseteq \mathbb{R}^d$ mở, cho $\mathbf{g} = (g_1, \dots, g_k) \colon W \to \mathbb{R}^k$ trơn, và cho $\mathbf{c}$ là một [[regular-value|giá trị chính quy]] của $\mathbf{g}$ với $\mathbf{g}^{-1}(\mathbf{c})$ khác rỗng. Điều kiện gọi là **ràng buộc holonom** cho bởi $\mathbf{g}$ và $\mathbf{c}$ là điều kiện vị trí thỏa mãn
$$ \mathbf{g}(\mathbf{x}(t)) = \mathbf{c} \qquad \text{tại mọi thời điểm } t . $$ {#eq:lagm-constraint}
:::

::: lean def:lagm-holonomic-constraint
:::

Tại một giá trị chính quy, các gradient $\nabla g_1(\mathbf{x}), \dots, \nabla g_k(\mathbf{x})$ độc lập tuyến tính tại mỗi điểm của tập mức. Vậy không phương trình nào của ràng buộc lặp lại một phương trình khác, ngay cả ở cấp một.

::: definition def:lagm-configuration-space (Không gian cấu hình)
Tập gọi là **không gian cấu hình** của một hệ với ràng buộc @eq:lagm-constraint là $Q = \mathbf{g}^{-1}(\mathbf{c})$. Theo @thm:sie-regular-level-set nó là một [[embedded-submanifold|đa tạp con nhúng]] của $\mathbb{R}^d$ có số chiều $n = d - k$, với các không gian tiếp xúc
$$ T_{\mathbf{x}}Q = \{ \mathbf{v} \in \mathbb{R}^d : \nabla g_j(\mathbf{x}) \cdot \mathbf{v} = 0 \text{ với } j = 1, \dots, k \} . $$ {#eq:lagm-tangent}
Nếu không có ràng buộc, $Q$ là một tập mở của $\mathbb{R}^d$. Số $n$ là số bậc tự do của hệ.
:::

::: lean def:lagm-configuration-space
:::

::: example ex:lagm-spaces (Bốn không gian cấu hình)
1. Con lắc phẳng: $\lvert\mathbf{x}\rvert^2 = \ell^2$ trong $\mathbb{R}^2$. Gradient $2\mathbf{x}$ khác $\mathbf{0}$ ở đó. Vậy $Q$ là một đường tròn và $n = 1$.
2. Con lắc cầu, với một thanh quay được theo mọi hướng: $\lvert\mathbf{x}\rvert^2 = \ell^2$ trong $\mathbb{R}^3$. Vậy $Q$ là một mặt cầu (@thm:smf-sphere) và $n = 2$.
3. Con lắc kép trong một mặt phẳng: $\lvert\mathbf{x}_1\rvert^2 = \ell_1^2$ và $\lvert\mathbf{x}_2 - \mathbf{x}_1\rvert^2 = \ell_2^2$ trong $\mathbb{R}^4$. Các gradient $(2\mathbf{x}_1, \mathbf{0})$ và $2(\mathbf{x}_1 - \mathbf{x}_2, \mathbf{x}_2 - \mathbf{x}_1)$ độc lập, vì $\mathbf{x}_1 \ne \mathbf{0}$ và $\mathbf{x}_2 \ne \mathbf{x}_1$. Vậy $n = 2$. Trong @exr:lagm-torus bạn chứng tỏ rằng $Q$ là mặt xuyến $T^2$ của @ex:smf-torus.
4. Một vật rắn với một điểm cố định $\mathbf{0}$: cho vật ở một vị trí đầu tiên có các điểm của nó tại $\mathbf{b}_1, \dots, \mathbf{b}_N$, không cùng nằm trên một đường thẳng qua $\mathbf{0}$. Mọi vị trí khác là $\mathbf{x}_i = A\mathbf{b}_i$ với đúng một phép quay $A$. Vậy $Q = SO(3)$, một đa tạp compact có số chiều $3$ (@thm:smf-so3). Một vật tự do còn có vị trí của khối tâm của nó, và $Q = \mathbb{R}^3 \times SO(3)$ có số chiều $6$.
:::

Trong phần 4 ta không viết các phương trình giữa các vị trí. Điều quan trọng là đa tạp, chứ không phải các hàm $\mathbf{g}$ cắt nó ra.

## Các tọa độ suy rộng

::: definition def:lagm-generalized-coordinates (Tọa độ suy rộng)
Các **tọa độ suy rộng** của một hệ với không gian cấu hình $Q$ là các tọa độ $q = (q^1, \dots, q^n)$ của một [[smooth-chart|bản đồ trơn]] của $Q$. Với một chuyển động trong bản đồ ta viết $q(t)$, và $q'(t)$ cho các vận tốc suy rộng. Nghịch đảo của bản đồ là một ánh xạ $\mathbf{x} = \mathbf{X}(q)$ vào $\mathbb{R}^d$, và các vectơ $\partial \mathbf{X}/\partial q^i$ lập thành một cơ sở của $T_{\mathbf{x}}Q$.
:::

::: lean def:lagm-generalized-coordinates
:::

Khẳng định cuối đúng vì $\mathbf{X}$ là phép nhúng bao hàm của $Q$ viết trong một bản đồ. Phép nhúng bao hàm là một phép dìm, và vi phân của nó đưa các vectơ tọa độ đến $\partial\mathbf{X}/\partial q^i$. @fig:lagm-pendulums cho thấy các tọa độ của ba con lắc. Ta đo các góc từ vị trí thấp nhất, và trục thứ ba hướng lên trên:
$$ \begin{aligned} \text{con lắc:} \quad & \mathbf{X}(q) = \ell(\sin q, -\cos q) , \\ \text{con lắc kép:} \quad & \mathbf{X}_1 = \ell(\sin\theta_1, -\cos\theta_1) , \quad \mathbf{X}_2 = \mathbf{X}_1 + \ell(\sin\theta_2, -\cos\theta_2) , \\ \text{con lắc cầu:} \quad & \mathbf{X}(\theta, \varphi) = \ell(\sin\theta\cos\varphi, \sin\theta\sin\varphi, -\cos\theta) . \end{aligned} $$ {#eq:lagm-pendulum-charts}
Con lắc kép ở đây có hai thanh bằng nhau. Cả hai góc của nó được đo từ phương thẳng đứng, và $\theta_2$ không được đo từ thanh trên.

::: figure fig:lagm-pendulums {fig=c8-lagm-pendulums width=1.0}
Ba con lắc và các tọa độ suy rộng của chúng. (a) Một góc $q$. (b) Hai góc, mỗi góc đo từ phương thẳng đứng. (c) Góc $\theta$ từ phương thẳng đứng và góc $\varphi$ quanh phương đó. Đường tròn nét đứt là đường tròn các vị trí có cùng $\theta$.
:::

::: pitfall pit:lagm-one-chart (Một bản đồ hiếm khi đủ)
Góc $q$ trong $(-\pi, \pi)$ bỏ sót vị trí dựng đứng, và không một bản đồ duy nhất nào phủ được một đường tròn, một mặt xuyến hay một mặt cầu. Các tọa độ $\theta, \varphi$ cũng hỏng tại cả hai cực, nơi $\partial\mathbf{X}/\partial\varphi = \mathbf{0}$. Tọa độ hỏng không có nghĩa là cơ học hỏng: gần một cực bạn dùng một bản đồ khác, chẳng hạn $(x, y)$.
:::

Không phải mọi ràng buộc đều holonom. Một cái đĩa lăn trên một mặt bàn giữ một phương trình giữa các vận tốc của nó. Trong @exr:lagm-rolling-disk bạn chứng minh rằng không phương trình nào giữa các vị trí thay thế được nó.

::: check chk:lagm-opening
1. Hai điểm chuyển động trong không gian và được nối bằng một thanh có độ dài $1$. Tìm số chiều của $Q$. Nó là đa tạp nào?
2. Với $g(x, y) = x^2 - y^2$ trên $\mathbb{R}^2$, $g = 0$ có phải là một ràng buộc holonom theo nghĩa của @def:lagm-holonomic-constraint không? Còn $g = 1$?
3. Tính $\partial\mathbf{X}/\partial\theta$ và $\partial\mathbf{X}/\partial\varphi$ cho con lắc cầu, và kiểm tra rằng chúng tiếp xúc với mặt cầu.
:::
