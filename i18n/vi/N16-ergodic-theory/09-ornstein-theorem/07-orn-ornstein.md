---
title: "Định lý Ornstein"
source: content/N16-ergodic-theory/09-ornstein-theorem/07-orn-ornstein.md
source_hash: "acd6aab3"
translator: agent
reviewed_by: ""
---

Cho $p$ và $q$ là hai phân phối có cùng entropy. Theo @thm:orn-sinai mỗi phép dịch trong hai phép dịch của chúng là một nhân tử của phép dịch kia. Điều đó chưa cho một đẳng cấu, vì không ánh xạ nhân tử nào trong hai ánh xạ này buộc phải là đơn ánh. Nhưng chứng minh tìm các ánh xạ nhân tử dưới dạng các điểm chung của những tập mở trù mật, và ta có thể đòi hỏi cả hai chiều cùng một lúc.

::: theorem thm:orn-ornstein (Ornstein)
Cho $p$ và $q$ là các phân phối trên các tập hữu hạn. Các phép dịch của $p$ và $q$ đẳng cấu khi và chỉ khi $H(p) = H(q)$.
:::

Chứng minh của ta rằng điều kiện này là đủ dựa vào @lem:orn-approximation, một bổ đề mà tập này phát biểu không chứng minh.

::: proof
Các hệ đẳng cấu có cùng entropy theo @prop:kse-invariant, và phép dịch của $p$ có entropy $H(p)$ theo @cor:kse-bernoulli. Vậy điều kiện là cần.

Bây giờ cho $H(p) = H(q)$. Nếu số này bằng $0$, cả hai hệ chỉ có một điểm. Cho nó dương, và cho $p$ và $q$ là các phân phối trên $A$ và $B$. Gọi $J$ là tập các phép nối của $p^{\mathbb{Z}}$ và $q^{\mathbb{Z}}$, gọi $J_e$ là tập các phép nối ergodic, và gọi $K$ là bao đóng của $J_e$. Như trong chứng minh của @thm:orn-sinai, có các tập mở $U_j$ của $J$ với $J_e = \bigcap_j U_j$. Ngoài $V_m$ ta dùng các tập $V'_m$ gồm các phép nối $\lambda$ với $\lambda \{ x_0 \ne g(y_{-n}, \dots, y_n) \} < \frac1m$ với một $n$ nào đó và một $g : B^{2n+1} \to A$ nào đó.

Phép đổi chỗ $x$ và $y$ đưa $J$ tới không gian các phép nối của $q^{\mathbb{Z}}$ và $p^{\mathbb{Z}}$. Nó đưa các phép nối ergodic tới các phép nối ergodic, và các tập mở tới các tập mở. Vậy ta có thể dùng @lem:orn-approximation hai lần: một lần cho $\nu = p^{\mathbb{Z}}$ và phân phối $q$, một lần cho $\nu = q^{\mathbb{Z}}$ và phân phối $p$. Các vết của $V_m$ và của $V'_m$ trên $K$ là mở và trù mật trong $K$. Theo @cor:baire-category có một $\lambda \in J_e$ nằm trong mọi $V_m$ và trong mọi $V'_m$.

Theo Bước 6 của chứng minh đó, có các ánh xạ nhân tử $\varphi$ và $\psi$ với $y = \varphi(x)$ và $x = \psi(y)$ với $\lambda$-hầu mọi $(x, y)$. Do đó $\psi(\varphi(x)) = x$ với hầu mọi $x$ và $\varphi(\psi(y)) = y$ với hầu mọi $y$. Gọi $X'$ là tập các $x$ với $\psi(\varphi(x)) = x$, và $Y'$ là tập các $y$ với $\varphi(\psi(y)) = y$. Khi đó $\varphi$ là một song ánh từ $X'$ đến $Y'$ với ánh xạ ngược $\psi$, và cả hai ánh xạ giao hoán với $\sigma$. Vậy $\varphi$ là một đẳng cấu.
:::

Chứng minh này không cho một đẳng cấu cụ thể nào. Nó cho thấy rằng trong $K$ các đẳng cấu tạo thành một giao trù mật của các tập mở, nhưng nó không nêu tên một đẳng cấu nào. Với các phân phối $p$ và $q$ của @sec:orn-opening ta có thể so sánh: @thm:orn-meshalkin cho một điểm tường minh của tập này.

## Định lý cho ta điều gì

*Một con số cho mỗi phép dịch.* Hai nguồn ở cuối @sec:orn-opening đẳng cấu với nhau. Với mỗi $h > 0$, sai khác một đẳng cấu, có đúng một phép dịch Bernoulli có hữu hạn ký hiệu và có entropy $h$.

*Lũy thừa và căn.* Phép dịch của $p$ được quan sát cứ hai thời điểm một lần lại là một phép dịch Bernoulli, với entropy $2H(p)$ (@exr:orn-square). Nếu $H(r) = \frac12 H(p)$, thì bình phương của phép dịch của $r$ đẳng cấu với phép dịch của $p$. Do đó mỗi phép dịch Bernoulli có một căn bậc hai: có một ánh xạ $R$ với $R \circ R = \sigma$ hầu khắp nơi (@exr:orn-roots).

*Tích.* Tích của các phép dịch của $p$ và $q$ là phép dịch của phân phối $p \times q$ (@exr:orn-product). Chẳng hạn, hai đồng xu cân đối độc lập là phép dịch của $(\frac14, \frac14, \frac14, \frac14)$, và mỗi đồng xu trong hai đồng xu là một nhân tử.

::: check chk:orn-ornstein
1. Phép dịch của $(\frac14, \frac14, \frac14, \frac14)$ có đẳng cấu với bình phương của phép dịch của $(\frac12, \frac12)$ không?
2. Vì sao $J_e$ là cùng một tập trong cả hai lần dùng bổ đề?
3. Với một nhân tử của phép dịch của $p$ có cùng entropy, ánh xạ dẫn đến nó có luôn là đơn ánh hầu khắp nơi không? Định lý nói gì về điều này?
:::
