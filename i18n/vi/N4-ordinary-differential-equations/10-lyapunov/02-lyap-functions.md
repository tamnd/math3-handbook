---
title: "Hàm Lyapunov"
source: content/N4-ordinary-differential-equations/10-lyapunov/02-lyap-functions.md
source_hash: "b3dd0dfc"
translator: agent
reviewed_by: ""
---

Con lắc @eq:exu-pendulum, $x_1' = x_2$, $x_2' = -\sin x_1$, không có nghiệm biểu diễn được bằng các hàm sơ cấp. Dù vậy, ta vẫn thấy được vị trí thấp nhất của nó là ổn định. Năng lượng $E(\mathbf{x}) = \frac12 x_2^2 + 1 - \cos x_1$ không đổi dọc theo mỗi nghiệm, vì
$$ \frac{d}{dt} E(\mathbf{x}(t)) = x_2 x_2' + \sin x_1 \, x_1' = -x_2 \sin x_1 + x_2 \sin x_1 = 0 . $$
Gần gốc tọa độ, $E$ dương trừ tại $\mathbf{0}$, và các đường mức nhỏ của nó là các đường cong kín bao quanh $\mathbf{0}$. Một nghiệm xuất phát trên một đường mức nhỏ ở lại trên đường mức đó, nên nó ở gần $\mathbf{0}$. Ý tưởng của Lyapunov là giữ lại lập luận này và bỏ phần vật lý đi. Mọi hàm có cực tiểu chặt tại điểm cân bằng và không tăng dọc theo các nghiệm đều làm được cùng việc đó, và ta không cần công thức nào cho các nghiệm.

## Đạo hàm dọc theo các nghiệm

Cho $U \subseteq W$ là tập mở, và cho $V \colon U \to \mathbb{R}$ thuộc lớp $C^1$. Đạo hàm của $V$ dọc theo các nghiệm của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ là hàm
$$ \dot V(\mathbf{x}) = \nabla V(\mathbf{x}) \cdot \mathbf{f}(\mathbf{x}) , \qquad \mathbf{x} \in U . $$ {#eq:lyap-vdot}
Với một nghiệm $\mathbf{x}(t)$ ở lại trong $U$, quy tắc dây chuyền của N2 cho
$$ \frac{d}{dt} V(\mathbf{x}(t)) = \nabla V(\mathbf{x}(t)) \cdot \mathbf{x}'(t) = \dot V(\mathbf{x}(t)) . $$ {#eq:lyap-chain}
Vế phải của @eq:lyap-vdot chỉ cần $V$ và $\mathbf{f}$, không cần các nghiệm. Nếu $\dot V \le 0$ trên $U$, thì $V$ không tăng dọc theo một nghiệm chừng nào nghiệm còn ở trong $U$. Một tích phân đầu (@def:exu-first-integral) là trường hợp $\dot V = 0$.

::: example ex:lyap-find-quadratic (Một hàm bậc hai với các hệ số chưa biết)
Xét hệ
$$ x_1' = -x_1 - 2 x_1 x_2 , \qquad x_2' = -x_2 + x_1^2 . $$ {#eq:lyap-level-system}
Điểm cân bằng duy nhất của nó gần $\mathbf{0}$ là $\mathbf{0}$. Thử $V = a x_1^2 + b x_2^2$ với $a, b > 0$. Khi đó
$$ \dot V = 2 a x_1 (-x_1 - 2 x_1 x_2) + 2 b x_2 (-x_2 + x_1^2) = -2 a x_1^2 - 2 b x_2^2 + (2b - 4a) x_1^2 x_2 . $$
Số hạng bậc $3$ có thể nhận cả hai dấu, nên ta chọn $b = 2a$ để khử nó. Với $a = 1$ ta được $V = x_1^2 + 2 x_2^2$ và $\dot V = -2 x_1^2 - 4 x_2^2 = -2V$. Theo @eq:lyap-chain, $V(\mathbf{x}(t)) = V(\boldsymbol{\xi}) e^{-2t}$ dọc theo mỗi nghiệm.
:::

@fig:lyap-level-sets cho thấy ý nghĩa của $\dot V < 0$ bằng hình ảnh. Các đường mức của $V$ là các ellipse, và trên mỗi ellipse trường hướng vào phía trong. Vậy một nghiệm cắt mỗi ellipse một lần, từ ngoài vào trong, và không bao giờ quay lại.

::: figure fig:lyap-level-sets {fig=n4-lyap-level-sets width=1.0}
Hệ @eq:lyap-level-system với $V = x_1^2 + 2 x_2^2$, khi đó $\dot V = -2V$. Trái: các ellipse $V = 0.5$, $1$, $2$ và $3$, với hướng của trường tại mười hai điểm trên mỗi ellipse. Mọi mũi tên đều hướng vào trong ellipse. Phải: các quỹ đạo từ tám điểm của ellipse $V = 3.5$ cắt các ellipse nhỏ hơn theo hướng vào trong.
:::

## Định lý Lyapunov

::: definition def:lyap-function (Hàm Lyapunov)
Cho $\mathbf{p}$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, và cho $U \subseteq W$ là một tập mở chứa $\mathbf{p}$. Một hàm $V \colon U \to \mathbb{R}$ thuộc lớp $C^1$ là một **hàm Lyapunov** của $\mathbf{f}$ tại $\mathbf{p}$ nếu

1. $V(\mathbf{p}) = 0$ và $V(\mathbf{x}) > 0$ với mọi $\mathbf{x} \in U$ mà $\mathbf{x} \ne \mathbf{p}$, và
2. $\dot V(\mathbf{x}) \le 0$ với mọi $\mathbf{x} \in U$.
:::

::: lean def:lyap-function
:::

Điều kiện 1 nói rằng $V$ có một cực tiểu chặt tại $\mathbf{p}$ với giá trị $0$. Một hàm có cực tiểu chặt tại $\mathbf{p}$ trở thành một hàm $V$ như vậy khi ta trừ đi giá trị của nó tại $\mathbf{p}$, và $\dot V$ không thay đổi. Tập $U$ có thể nhỏ: chỉ dáng điệu gần $\mathbf{p}$ là quan trọng.

::: theorem thm:lyap-stability (Định lý ổn định Lyapunov)
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên tập mở $W \subseteq \mathbb{R}^n$, và cho $\mathbf{p} \in W$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. Nếu $\mathbf{f}$ có một hàm Lyapunov tại $\mathbf{p}$, thì $\mathbf{p}$ là một điểm cân bằng ổn định.
:::

::: proof
Kế hoạch: một nghiệm xuất phát ở nơi $V$ nhỏ không thể vượt qua các giá trị của $V$ trên một mặt cầu tâm $\mathbf{p}$.

Cho $V \colon U \to \mathbb{R}$ là hàm Lyapunov, và cho $\varepsilon > 0$. Như đã nhận xét sau @def:lyap-stable, ta có thể làm $\varepsilon$ nhỏ đi, nên có thể giả sử hình cầu đóng $\overline{B}_\varepsilon$ nằm trong $U$. Mặt cầu $S_\varepsilon = \{ \mathbf{x} : \lVert \mathbf{x} - \mathbf{p} \rVert = \varepsilon \}$ là compact, và $V > 0$ trên đó, nên $m = \min_{S_\varepsilon} V$ dương. Vì $V$ liên tục và $V(\mathbf{p}) = 0$, có một $\delta \in (0, \varepsilon)$ với $V(\mathbf{x}) < m$ với mọi $\mathbf{x} \in B_\delta$.

Cho $\boldsymbol{\xi} \in B_\delta$, và cho $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$ trên khoảng $J(\boldsymbol{\xi})$ của nghiệm cực đại. Ta khẳng định rằng $\mathbf{x}(t) \in B_\varepsilon$ với mọi $t \ge 0$ trong $J(\boldsymbol{\xi})$. Nếu không, có một thời điểm đầu tiên $t_1 > 0$ với $\lVert \mathbf{x}(t_1) - \mathbf{p} \rVert = \varepsilon$, vì khoảng cách tới $\mathbf{p}$ liên tục và nhỏ hơn $\varepsilon$ tại $t = 0$. Trên $[0, t_1]$ nghiệm nằm trong $\overline{B}_\varepsilon \subseteq U$, nên theo @eq:lyap-chain và $\dot V \le 0$, hàm $t \mapsto V(\mathbf{x}(t))$ không tăng ở đó. Vậy $V(\mathbf{x}(t_1)) \le V(\boldsymbol{\xi}) < m$. Nhưng $\mathbf{x}(t_1) \in S_\varepsilon$, nơi $V \ge m$. Mâu thuẫn này chứng minh khẳng định.

Vậy nghiệm ở lại trong tập compact $\overline{B}_\varepsilon \subseteq W$ với $t \ge 0$. Theo @thm:exu-blowup, áp dụng cho các tập compact $[0, T] \times \overline{B}_\varepsilon$, nó tồn tại với mọi $t \ge 0$. Cùng với khẳng định trên, đây chính là @eq:lyap-stable.
:::

Chứng minh tìm $\delta$ chỉ từ $V$. Vậy một hàm Lyapunov cho các cận tường minh: một nghiệm xuất phát ở nơi $V < m$ ở lại trong $B_\varepsilon$.

## Các ví dụ

::: example ex:lyap-pendulum (Con lắc)
Với con lắc @eq:exu-pendulum, cho $U = \{ \mathbf{x} : |x_1| < 2\pi \}$. Năng lượng $E = \frac12 x_2^2 + 1 - \cos x_1$ dương trên $U$ trừ tại $\mathbf{0}$, vì $1 - \cos x_1 > 0$ khi $0 < |x_1| < 2\pi$, và $\dot E = 0$. Vậy $E$ là một hàm Lyapunov, và vị trí thấp nhất là ổn định theo @thm:lyap-stability.

Nó không ổn định tiệm cận. Cho $\boldsymbol{\xi} \in U$ với $\boldsymbol{\xi} \ne \mathbf{0}$. Khi đó $E(\varphi_t(\boldsymbol{\xi})) = E(\boldsymbol{\xi}) > 0$ với mọi $t$. Nếu $\varphi_t(\boldsymbol{\xi})$ dần tới $\mathbf{0}$, thì do tính liên tục $E(\varphi_t(\boldsymbol{\xi}))$ sẽ dần tới $E(\mathbf{0}) = 0$.

Khi có ma sát, phương trình trở thành $x_1' = x_2$, $x_2' = -\sin x_1 - b x_2$ với $b > 0$. Bây giờ $\dot E = x_2 (-\sin x_1 - b x_2) + x_2 \sin x_1 = -b x_2^2 \le 0$. Vậy $E$ vẫn là một hàm Lyapunov, và $\mathbf{0}$ ổn định. Năng lượng giảm trừ khi $x_2 = 0$, và @fig:lyap-opening gợi ý rằng các nghiệm dần tới $\mathbf{0}$. Vì $\dot E$ triệt tiêu trên toàn bộ trục $x_1$, @thm:lyap-stability không chứng minh được điều này. Mục 10.5 sẽ chứng minh nó (@ex:lyap-damped-pendulum).
:::

::: example ex:lyap-center-cubic (Tuyến tính hóa là một tâm)
Xét $x_1' = x_2$, $x_2' = -x_1 - x_2^3$. Tuyến tính hóa tại $\mathbf{0}$ là $x_1' = x_2$, $x_2' = -x_1$, một tâm, nên phương pháp của Chương 9 không quyết định được. Với $V = x_1^2 + x_2^2$,
$$ \dot V = 2 x_1 x_2 + 2 x_2 (-x_1 - x_2^3) = -2 x_2^4 \le 0 . $$
Vậy $V$ là một hàm Lyapunov trên $U = \mathbb{R}^2$, và $\mathbf{0}$ ổn định. Số hạng bậc ba đóng vai trò một ma sát yếu. Vì $\dot V = 0$ trên trục $x_1$, điều này chưa chứng tỏ được các nghiệm dần tới $\mathbf{0}$. Thực ra chúng có dần tới đó, theo @exr:lyap-cubic-friction.
:::

Với một hệ cơ học, năng lượng là ứng viên đầu tiên. Với các hệ khác, một dạng toàn phương với các hệ số chưa biết, như trong @ex:lyap-find-quadratic, là ứng viên tiếp theo. Mục 10.4 chỉ ra rằng một dạng toàn phương luôn dùng được gần một điểm cân bằng mà tuyến tính hóa có mọi trị riêng nằm trong nửa mặt phẳng trái. Ngoài điều đó ra không có phương pháp tổng quát nào, và việc tìm một hàm Lyapunov thường là phần khó của một chứng minh.

::: pitfall pit:lyap-not-definite (Một hàm không dương)
Riêng điều kiện $\dot V \le 0$ không chứng minh được gì. Với điểm yên ngựa $x_1' = -x_1$, $x_2' = x_2$, hàm $V = x_1^2$ có $\dot V = -2 x_1^2 \le 0$, nhưng gốc tọa độ không ổn định. Hàm này không thỏa mãn điều kiện 1, vì $V(0, x_2) = 0$ với mọi $x_2$. Hãy kiểm tra cả hai điều kiện của @def:lyap-function, mỗi điều kiện trên cả một lân cận của $\mathbf{p}$, chứ không chỉ trên các trục.
:::

::: check chk:lyap-functions
1. Tính $\dot V$ với $V = x^2$ và $x' = -x^3$. @thm:lyap-stability cho ta điều gì?
2. Chứng tỏ rằng $V = x_1^2 + x_2^2$ là một hàm Lyapunov tại $\mathbf{0}$ của $x_1' = x_2$, $x_2' = -x_1$. $\mathbf{0}$ có ổn định tiệm cận không?
3. Với $x_1' = -x_1 + x_2$, $x_2' = -x_2$, tìm $a > 0$ sao cho $V = x_1^2 + a x_2^2$ có $\dot V \le 0$ ở mọi nơi.
:::
