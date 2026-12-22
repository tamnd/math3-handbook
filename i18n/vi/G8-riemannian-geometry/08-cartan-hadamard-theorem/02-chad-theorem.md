---
title: "Định lý"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/02-chad-theorem.md
source_hash: "e580e1a6"
translator: agent
reviewed_by: ""
---

::: theorem thm:chad-cartan-hadamard (Cartan và Hadamard)
Cho $M$ là một đa tạp Riemann liên thông và đầy đủ với $K \le 0$, và cho $p \in M$.

1. Ánh xạ mũ $\exp_p \colon T_pM \to M$ là một ánh xạ phủ.
2. Nếu $M$ còn đơn liên, thì $\exp_p$ là một vi phôi. Hai điểm $q, r \in M$ bất kỳ được nối bởi đúng một đường trắc địa $c \colon [0, 1] \to M$. Nó là đường cong ngắn nhất từ $q$ đến $r$, sai khác tham số.
:::

Đây là **định lý Cartan-Hadamard**. *Ý tưởng:* kéo lùi mêtric về $T_pM$. Khi đó các đường thẳng qua $0$ là các đường trắc địa, nên mêtric mới là đầy đủ. Một phép đẳng cự địa phương từ một đa tạp đầy đủ là một ánh xạ phủ.

::: proof
Với phần 1, $\exp_p$ xác định trên $T_pM$, vì $M$ đầy đủ. Theo @eq:chad-expand, đạo hàm của nó đơn ánh tại mỗi $v$, nên $\exp_p$ là một vi phôi địa phương. Do đó $\hat{g} = \exp_p^* g$ là một mêtric Riemann trên $T_pM$, và $\exp_p \colon (T_pM, \hat{g}) \to (M, g)$ là một phép đẳng cự địa phương. Các đường cong $t \mapsto tv$ được ánh xạ thành các đường trắc địa của $M$, nên chúng là các đường trắc địa của $\hat{g}$. Chúng xác định với mọi $t$, và chúng là mọi đường trắc địa của $\hat{g}$ xuất phát tại $0$. Theo @thm:hori-hopf-rinow, trong đó (a) kéo theo (d), $\hat{g}$ là đầy đủ. Theo @thm:hori-covering, $\exp_p$ là một ánh xạ phủ.

Với phần 2, một phủ liên thông của một không gian đơn liên là một phép đồng phôi (@cor:covr-simply-connected-lift). Một vi phôi địa phương song ánh là một vi phôi. Điểm $p$ là tùy ý, nên ta lấy $p = q$. Các đường trắc địa $c \colon [0, 1] \to M$ từ $q$ đến $r$ là các đường cong $c(t) = \exp_q(tv)$ với $\exp_q v = r$, và có đúng một $v$ như vậy. Theo @thm:hori-hopf-rinow, có một đường cong ngắn nhất từ $q$ đến $r$, và nó là một đường trắc địa. Vậy nó là $c$.
:::

Cả hai giả thiết đều cần thiết. Mặt phẳng bỏ đi một điểm có $K = 0$, nhưng $\exp_p$ không xác định trên cả $T_pM$. Mặt cầu là đầy đủ, nhưng ở đó $\exp_p$ biến cả mặt cầu $|v| = \pi$ thành một điểm.

## Những đa tạp nào có một mêtric như vậy?

::: corollary cor:chad-group (Tôpô)
Cho $M$ là một đa tạp liên thông và đầy đủ có số chiều $n \ge 1$ với $K \le 0$. Phủ phổ dụng của nó vi phôi với $\mathbb{R}^n$. Nếu $M$ compact, thì $\pi_1(M)$ vô hạn.
:::

::: proof
Mêtric nâng được lên phủ phổ dụng $\tilde{M}$, và nâng này đầy đủ (@cor:hori-covering-complete) với $K \le 0$. Vậy $\tilde{M}$ vi phôi với $\mathbb{R}^n$. Nếu $\pi_1(M)$ hữu hạn, thì phủ $\tilde{M} \to M$ có hữu hạn lá. Với $M$ compact, khi đó không gian $\tilde{M}$ cũng compact, nhưng $\mathbb{R}^n$ thì không.
:::

::: example ex:chad-no-metric (Các đa tạp không có mêtric như vậy)
Một mêtric trên một đa tạp compact là đầy đủ. Vậy các đa tạp sau đây hoàn toàn không có mêtric nào với $K \le 0$.

Các đa tạp $S^n$ với $n \ge 2$ (@prop:fgrp-sphere) và $\mathbb{C}P^n$ với $n \ge 1$ (@ex:cw-presentations) đơn liên và compact. Nhóm cơ bản của $\mathbb{R}P^n$, $n \ge 2$, có hai phần tử.

Đa tạp $S^1 \times S^2$ có nhóm cơ bản vô hạn $\mathbb{Z}$, nhưng phủ phổ dụng của nó là $\mathbb{R} \times S^2$. Không gian này có kiểu đồng luân của $S^2$, nên $H_2(\mathbb{R} \times S^2) \cong \mathbb{Z}$ (@thm:exc-spheres). Nhưng $H_2(\mathbb{R}^3) = 0$, nên phủ này không đồng phôi với $\mathbb{R}^3$.
:::

::: example ex:chad-flat-manifolds (Các đa tạp có mêtric như vậy)
Xuyến phẳng $\mathbb{R}^n/\mathbb{Z}^n$ có $K = 0$, và $\exp_0$ là phép chiếu $\mathbb{R}^n \to \mathbb{R}^n/\mathbb{Z}^n$. Các ánh xạ $\alpha(x, y) = (x + \frac{1}{2}, -y)$ và $\beta(x, y) = (x, y + 1)$ của $\mathbb{R}^2$ sinh ra một nhóm các phép đẳng cự. Nhóm này tác động gián đoạn thực sự và không có điểm bất động, và thương là một chai Klein với một mêtric phẳng. Mỗi mặt đóng định hướng có giống $g \ge 2$ có một mêtric với $K = -1$, mà Chương 10 xây dựng từ các đa giác. Trong @fig:chad-cover, ta thấy phủ này cho $g = 2$.
:::

::: figure fig:chad-cover {fig=g8-chad-cover width=1.0}
(a) $\mathbb{H}^2$ trong mô hình đĩa, được cắt thành các hình bát giác có các góc $\frac{\pi}{4}$. (b) Một hình bát giác có các cạnh đối được dán với nhau là một mặt có giống $2$. Các vòng kín $a$ và $b$ trong (b) là các đường trắc địa đóng có độ dài $3.057$ qua $p$. Các nâng của chúng từ $p$ trong (a) kết thúc tại hai điểm khác nhau $ap$ và $bp$, và vòng kín $a$ đi hai lần thì kết thúc tại $a^2p$.
:::

Định lý không nói rằng nhóm cơ bản xác định $M$. Nó nói rằng ngoài nhóm này, tôpô không còn gì khác: $M$ là thương của $\mathbb{R}^n$ theo một nhóm tác động tự do. G10 định nghĩa các nhóm đồng luân bậc cao. Một phủ không làm chúng thay đổi, nên với $M$ có $K \le 0$, mọi nhóm này đều tầm thường.

::: check chk:chad-theorem
1. Chứng minh dùng việc $M$ đầy đủ ở đâu, và dùng việc $K \le 0$ ở đâu?
2. Đa tạp $S^2 \times \mathbb{R}$ có một mêtric đầy đủ với $K \le 0$ không?
3. Định lý nói gì về một đa tạp liên thông có số chiều $1$?
:::
