---
title: "Định lý Bonnet-Myers"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/06-svar-bonnet-myers.md
source_hash: "07ed3c84"
translator: agent
reviewed_by: ""
---

## Đường kính

*Đường kính* của một $M$ liên thông là $\operatorname{diam} M = \sup_{p, q} d(p, q)$.

::: theorem thm:svar-bonnet-myers (Bonnet và Myers)
Cho $M$ là một đa tạp Riemann đầy đủ và liên thông có số chiều $n \ge 2$, và cho $k > 0$ là một số với
$$ \operatorname{Ric}(v, v) \ge (n - 1) k \, |v|^2 \qquad \text{với mọi } v \in TM . $$ {#eq:svar-ric-bound}
Khi đó $M$ compact và $\operatorname{diam} M \le \dfrac{\pi}{\sqrt{k}}$.
:::

Đây là **định lý Bonnet-Myers**.

::: proof
*Ý tưởng: đẩy một đường trắc địa ngắn nhất theo $n - 1$ hướng trực giao. Tổng các biến phân bậc hai chứa độ cong Ricci.*

Cho $p, q \in M$ với $L = d(p, q) > 0$. Theo @thm:hori-hopf-rinow, có một đường trắc địa $\gamma \colon [0, L] \to M$ có tốc độ đơn vị từ $p$ đến $q$ là một đường cong ngắn nhất. Cho $E_2, \dots, E_n$ là các trường song song dọc theo $\gamma$ tạo thành một cơ sở trực chuẩn của $\gamma'(t)^\perp$ với mỗi $t$. Các trường $V_i(t) = \sin\frac{\pi t}{L} E_i(t)$ bằng $0$ tại cả hai đầu mút (@fig:svar-field). Theo @eq:rcur-averages, $\sum_i K(E_i, \gamma') = \operatorname{Ric}(\gamma', \gamma')$. Vậy
$$ \begin{aligned} \sum_{i=2}^{n} I(V_i, V_i) &= \int_0^L \Big( (n - 1) \frac{\pi^2}{L^2} \cos^2\frac{\pi t}{L} - \operatorname{Ric}(\gamma', \gamma') \sin^2\frac{\pi t}{L} \Big) dt \\ &\le (n - 1) \frac{L}{2} \Big( \frac{\pi^2}{L^2} - k \Big) . \end{aligned} $$ {#eq:svar-myers-sum}
Vì $\gamma$ ngắn nhất, mỗi $I(V_i, V_i) \ge 0$ theo @cor:svar-minimum. Do đó $\frac{\pi^2}{L^2} \ge k$, tức là $L \le \frac{\pi}{\sqrt{k}}$. Điều này đúng với mọi $p$ và $q$. Vậy $M$ bị chặn, và theo @thm:hori-hopf-rinow, nó compact.
:::

::: figure fig:svar-field {fig=g8-svar-field width=0.95}
Trường $V = \sin\frac{\pi t}{L} E(t)$ dọc theo một đường trắc địa có độ dài $L$, với một trường đơn vị song song $E$. Đường nét đứt là đường cong $\exp(sV)$ với một $s$ nhỏ.
:::

Cận phải là một số dương duy nhất cho toàn bộ $M$: điều kiện $\operatorname{Ric} > 0$ không đủ (@sec:svar-sharp). Chứng minh chỉ dùng cận này dọc theo các đường trắc địa ngắn nhất (@exr:svar-myers-ricci).

## Nhóm cơ bản

::: corollary cor:svar-finite-group (Nhóm cơ bản hữu hạn)
Với các giả thiết của @thm:svar-bonnet-myers, nhóm cơ bản $\pi_1(M)$ hữu hạn.
:::

::: proof
Cho $\pi \colon \tilde{M} \to M$ là phủ phổ dụng (@thm:covr-universal), với mêtric làm cho $\pi$ là một phép đẳng cự địa phương (@prop:rmet-covering-metric). Theo @cor:hori-covering-complete, $\tilde{M}$ đầy đủ. Một phép đẳng cự địa phương bảo toàn $\operatorname{Ric}$, nên $\tilde{M}$ thỏa mãn @eq:svar-ric-bound. Theo định lý, $\tilde{M}$ compact. Thớ của $\pi$ trên một điểm là đóng và rời rạc trong $\tilde{M}$, nên nó hữu hạn. Theo @thm:covr-deck-group, $\pi_1(M)$ đẳng cấu với nhóm các phép biến đổi phủ, và một ánh xạ như vậy được xác định bởi ảnh của một điểm của thớ. Vậy $\pi_1(M)$ hữu hạn.
:::

::: corollary cor:svar-betti (Số Betti thứ nhất)
Cho $M$ là một đa tạp Riemann compact và liên thông có số chiều $n \ge 2$ với $\operatorname{Ric}(v, v) > 0$ với mọi $v \ne 0$. Khi đó $\pi_1(M)$ hữu hạn, và $b_1(M) = 0$.
:::

::: proof
Các vectơ đơn vị của $TM$ tạo thành một tập compact. Vậy trên tập đó $\operatorname{Ric}$ có một giá trị nhỏ nhất dương, mà ta gọi là $(n - 1)k$. Theo @cor:svar-finite-group, $\pi_1(M)$ hữu hạn. Một đồng cấu từ một nhóm hữu hạn đến $\mathbb{R}$ bằng $0$. Vậy $H^1(M; \mathbb{R}) \cong \operatorname{Hom}(\pi_1(M), \mathbb{R}) = 0$ theo @prop:coh-h1-hom, và theo @thm:drc-de-rham, nhóm này là nhóm đối đồng điều de Rham thứ nhất.
:::

::: example ex:svar-no-metric (Các đa tạp không có mêtric với độ cong Ricci dương)
Các nhóm $\pi_1(S^1 \times S^{n-1})$, $n \ge 2$, và $\pi_1(T^n) = \mathbb{Z}^n$ là vô hạn (@prop:fgrp-product). Vậy các đa tạp compact này không có mêtric nào với $\operatorname{Ric} > 0$. Điều đó cũng đúng với $S^1 \times N$ với mọi $N$ compact và liên thông. Với một mặt, $\operatorname{Ric} = Kg$. Vậy một mặt compact và liên thông với $K > 0$ có nhóm cơ bản hữu hạn. Theo danh sách các mặt (@thm:cw-rado, mà G5 phát biểu không chứng minh, @thm:cw-classification và @prop:cw-surface-groups), nó là $S^2$ hoặc $\mathbb{R}P^2$.
:::

Chương 12 chứng minh $b_1(M) = 0$ bằng các dạng vi phân, và chương đó cũng xét $\operatorname{Ric} \ge 0$.

::: check chk:svar-bonnet-myers
1. Một đa tạp đầy đủ và liên thông có số chiều $4$ có $\operatorname{Ric} \ge 12$ trên các vectơ đơn vị. Tìm một cận trên cho đường kính của nó.
2. Tại sao ta cần $n \ge 2$?
3. Đa tạp $S^2 \times \mathbb{R}$ có $\operatorname{Ric} \ge 0$ và không compact. Giả thiết nào không thỏa mãn?
:::
