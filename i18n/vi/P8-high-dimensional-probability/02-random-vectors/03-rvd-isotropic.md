---
title: "Như nhau theo mọi hướng"
source: content/P8-high-dimensional-probability/02-random-vectors/03-rvd-isotropic.md
source_hash: "5c72e2a5"
translator: agent
reviewed_by: ""
---

Độ dài là một tính chất của một vectơ ngẫu nhiên. Tính chất kia là cỡ của vectơ theo từng hướng. Với một vectơ đơn vị $x$, hình chiếu $\langle X, x \rangle$ là một biến ngẫu nhiên, và mômen cấp hai của hình chiếu là
$$ \mathbb{E} \langle X, x \rangle^2 = \mathbb{E} \big[ x^{\mathsf T} X X^{\mathsf T} x \big] = x^{\mathsf T} \Sigma \, x , \qquad \Sigma = \mathbb{E} \big[ X X^{\mathsf T} \big] . $$ {#eq:rvd-sigma}
Ma trận $\Sigma$ có các phần tử $\mathbb{E}[X_i X_j]$. Ma trận này tồn tại nếu $\mathbb{E} \lvert X \rvert^2 < \infty$, và theo @eq:rvd-sigma nó nửa xác định dương (@def:positive-semidefinite). Nếu $X$ có kỳ vọng $0$ thì $\Sigma$ là ma trận hiệp phương sai. Ta không trừ đi kỳ vọng, vì các độ dài và các tích dưới đây cần chính các mômen cấp hai.

::: definition def:rvd-isotropic (Vectơ ngẫu nhiên đẳng hướng) {lean="none: một định nghĩa của chương này, không có trong Mathlib"}
Một vectơ ngẫu nhiên $X$ trong $\mathbb{R}^n$ với $\mathbb{E} \lvert X \rvert^2 < \infty$ là một **vectơ ngẫu nhiên đẳng hướng** nếu
$$ \mathbb{E} \big[ X X^{\mathsf T} \big] = I_n . $$
:::

::: proposition prop:rvd-isotropic (Ba tính chất) {lean="none: một liên kết mới, dự định cho đồng nhất thức về vết"}
Cho $X$ là một vectơ ngẫu nhiên trong $\mathbb{R}^n$ với $\mathbb{E} \lvert X \rvert^2 < \infty$.

1. $X$ đẳng hướng khi và chỉ khi $\mathbb{E} \langle X, x \rangle^2 = \lvert x \rvert^2$ với mọi $x \in \mathbb{R}^n$.
2. Nếu $X$ đẳng hướng thì $\mathbb{E} \lvert X \rvert^2 = n$.
3. Nếu $X$ và $Y$ độc lập và đẳng hướng trong $\mathbb{R}^n$ thì $\mathbb{E} \langle X, Y \rangle^2 = n$.
:::

::: proof
@exr:rvd-isotropic-proof yêu cầu bạn viết chứng minh. Phần 1 dựa vào việc ma trận đối xứng được xác định bởi dạng toàn phương của nó. Phần 2 lấy vết. Phần 3 tính kỳ vọng theo $Y$ trước.
:::

Phần 1 cho thấy tính đẳng hướng không phụ thuộc vào cơ sở trực chuẩn. Theo phần 3, tích $\langle X, Y \rangle$ có cỡ $\sqrt n$. Vậy hai vectơ đẳng hướng độc lập có độ dài gần $\sqrt n$ thì gần như trực giao, giống như các vectơ Gauss trong @sec:rvd-opening.

Mọi phân phối có ma trận $\Sigma$ khả nghịch trở thành đẳng hướng nhờ một ánh xạ tuyến tính. Theo @eq:rvd-sigma, $\Sigma$ khả nghịch khi và chỉ khi không có hình chiếu $\langle X, x \rangle$ nào với $x \ne 0$ bằng $0$ hầu chắc chắn: với một ma trận nửa xác định dương, $x^{\mathsf T} \Sigma x = 0$ kéo theo $\Sigma x = 0$. Khi đó $\Sigma$ xác định dương và có một căn bậc hai xác định dương (@thm:spec-square-root), và với $\Sigma^{-1/2} = (\Sigma^{1/2})^{-1}$
$$ \mathbb{E} \big[ \Sigma^{-1/2} X \, (\Sigma^{-1/2} X)^{\mathsf T} \big] = \Sigma^{-1/2} \, \Sigma \, \Sigma^{-1/2} = I_n . $$ {#eq:rvd-whitening}
Trong thống kê, ánh xạ này được gọi là phép làm trắng. @fig:rvd-isotropic cho thấy một đám mây điểm trước và sau ánh xạ.

::: figure fig:rvd-isotropic {fig=p8-rvd-isotropic width=1.0 panels=2}
(a) Một mẫu gồm 400 điểm từ một phân phối có kỳ vọng $0$ và ma trận $\Sigma$ với các hàng $(4, 1.5)$ và $(1.5, 1)$. Đường cong là đường elip $x^{\mathsf T} \Sigma^{-1} x = 1$ cùng với hai bán trục của nó, là các vectơ riêng của $\Sigma$. (b) Cũng các điểm đó sau ánh xạ $\Sigma^{-1/2}$. Bây giờ đường elip là đường tròn đơn vị.
:::

Tính đẳng hướng chỉ liên quan đến các mômen cấp hai. Tính chất này không chặn các đuôi, và không làm cho độ dài tập trung.

::: example ex:rvd-mixture (Một vectơ đẳng hướng có độ dài ngẫu nhiên)
Cho $\xi$ độc lập với $g$ và nhận các giá trị $0$ và $\sqrt2$, mỗi giá trị với xác suất $\frac12$, và đặt $X = \xi g$. Khi đó $\mathbb{E}[X X^{\mathsf T}] = \mathbb{E}[\xi^2] \, I_n = I_n$, nên $X$ đẳng hướng. Nhưng $\lvert X \rvert = 0$ với xác suất $\frac12$, còn trong trường hợp ngược lại $\lvert X \rvert = \sqrt2 \, \lvert g \rvert$ gần với $\sqrt{2n}$. Khi $n$ lớn, xác suất để độ dài gần với $\sqrt n$, chẳng hạn nằm giữa $0.7 \sqrt n$ và $1.3 \sqrt n$, là rất nhỏ. Các tọa độ $\xi g_i$ là dưới Gauss và không tương quan, nhưng tất cả cùng bằng $0$ một lúc. Vậy @thm:rvd-norm cần tính độc lập.
:::

::: check chk:rvd-isotropic
1. Vectơ $(\varepsilon, \varepsilon)$ với một dấu ngẫu nhiên $\varepsilon$ có đẳng hướng không?
2. Cho $X$ đẳng hướng trong $\mathbb{R}^n$ và cho $A$ là một ma trận thực $m \times n$. Giá trị $\mathbb{E} \lvert AX \rvert^2$ là bao nhiêu?
3. Một vectơ đẳng hướng có thể có kỳ vọng $(1, 0, \ldots, 0)$ không? Nó có thể có kỳ vọng $(2, 0, \ldots, 0)$ không?
:::
