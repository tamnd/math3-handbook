---
title: "Định lý triệt tiêu Bochner"
source: content/G8-riemannian-geometry/12-bochner-method/04-boch-bochner.md
source_hash: "95079f17"
translator: agent
reviewed_by: ""
---

## Định lý

::: theorem thm:boch-bochner (Bochner)
Cho $M$ là một đa tạp Riemann compact liên thông có số chiều $n$ với $\operatorname{Ric} \ge 0$, tức là $\operatorname{Ric}(v, v) \ge 0$ với mọi $v$.

1. Mỗi $1$-dạng điều hòa là song song. Do đó $\dim \mathcal{H}^1(M) \le n$, và $b_1(M) \le n$.
2. Nếu $\operatorname{Ric}(v, v) > 0$ với mọi $v \ne 0$ tại một điểm của $M$, thì $\mathcal{H}^1(M) = 0$ và $b_1(M) = 0$.
3. Ta có $b_1(M) = n$ khi và chỉ khi $M$ đẳng cự với một xuyến phẳng.
:::

Phần 2 là **định lý triệt tiêu Bochner**. Các khẳng định về $\mathcal{H}^1$ được chứng minh đầy đủ. Các khẳng định về $b_1$ dùng $b_1 = \dim \mathcal{H}^1$, và do đó dùng phần chỉ được phát biểu của @thm:boch-hodge.

::: proof
1. Cho $\omega$ điều hòa. Lấy tích phân của @eq:boch-formula. Vế trái cho $0$, nên
$$ \int_M |\nabla\omega|^2 \, dV_g + \int_M \operatorname{Ric}(\omega^\sharp, \omega^\sharp) \, dV_g = 0 . $$ {#eq:boch-integral}
Cả hai hàm dưới dấu tích phân đều $\ge 0$, nên cả hai đều bằng $0$, và $\nabla\omega = 0$. Trên một đa tạp liên thông $M$, giá trị tại một điểm xác định một dạng song song. Vậy $\omega \mapsto \omega_p$ là đơn ánh trên $\mathcal{H}^1(M)$, và $\dim \mathcal{H}^1(M) \le \dim T_p^*M = n$.

2. Gọi $p$ là điểm đó. Hàm dưới dấu tích phân thứ hai bằng $0$ tại $p$, nên $\omega^\sharp_p = 0$. Một dạng song song có độ dài không đổi. Vậy $\omega = 0$.

3. Trên một xuyến phẳng, $b_1 = n$ (@ex:boch-torus). Ngược lại, giả sử $b_1(M) = n$. Khi đó có $n$ dạng bậc $1$ song song và độc lập. Chúng độc lập tại mỗi điểm. Sau một phép biến đổi tuyến tính với hệ số hằng, chúng trực chuẩn tại một điểm, do đó trực chuẩn khắp nơi. Vậy các dạng $\omega_i$ và các trường $\omega_i^\sharp$ là các khung trực chuẩn song song, và $R = 0$. Với $n = 1$, đa tạp này là một đường tròn. Với $n \ge 2$, nó là một dạng không gian với $k = 0$. Theo @thm:scc-killing-hopf, có một ánh xạ phủ $F \colon \mathbb{R}^n \to M$ là một phép đẳng cự địa phương, và $M$ đẳng cự với $\mathbb{R}^n/\Gamma$. Các dạng $F^*\omega_i$ song song trên $\mathbb{R}^n$, nên chúng có các hệ số hằng. Với $\gamma \in \Gamma$, $\gamma(x) = Ax + b$, ta có $F \circ \gamma = F$, và do đó
$$ F^*\omega_i = \gamma^*F^*\omega_i = (F^*\omega_i) \circ A . $$ {#eq:boch-deck}
Vì $n$ dạng $F^*\omega_i$ là một cơ sở, nên $A = 1$. Vậy $\Gamma$ gồm các phép tịnh tiến. Theo @thm:scc-bieberbach, nó là một dàn, và $M$ là một xuyến phẳng.
:::

Hãy so sánh điều này với Mục 7.6. Nếu $\operatorname{Ric} > 0$ khắp nơi, thì @cor:svar-finite-group cho nhiều hơn: $\pi_1(M)$ hữu hạn, và $b_1 = 0$ suy ra được mà không cần định lý Hodge. Các trường hợp mới là $\operatorname{Ric} \ge 0$ và $\operatorname{Ric} > 0$ chỉ tại một điểm. Ở đó không có một cận đều $k > 0$ nào. Trong @fig:boch-bochner có tám trường hợp.

::: figure fig:boch-bochner {fig=g8-boch-bochner width=1.0}
Số Betti thứ nhất của tám đa tạp compact và dấu của $\operatorname{Ric}$ với một mêtric quen biết. Các vạch chỉ cận $n$ của @thm:boch-bochner, ở những chỗ cận này đúng. Ở đây $K$ là chai Klein, $HW$ là đa tạp Hantzsche-Wendt, $\Sigma_2$ là mặt giống $2$, và $N$ là đa tạp nil của @ex:boch-nil. Với $dx$, $dy$ và $\theta$ trực chuẩn, $\operatorname{Ric}$ trên $N$ có các trị riêng $-\frac12$, $-\frac12$ và $\frac12$.
:::

::: example ex:boch-list (Tám đa tạp)
- Các đa tạp $S^3$ và $\mathbb{R}P^2$ có $\operatorname{Ric} > 0$ và $b_1 = 0$.
- Đa tạp $S^1 \times S^2$ có $\operatorname{Ric} \ge 0$ và $b_1 = 1$. Dạng $d\theta$ của đường tròn là song song. Theo hướng của nó, $\operatorname{Ric}$ bằng $0$ tại mọi điểm, đúng như phần 2 đòi hỏi.
- Các đa tạp phẳng compact có $0 \le b_1 \le n$: số này là $2$ với $T^2$, là $1$ với chai Klein (@exr:drc-klein), và là $0$ với đa tạp Hantzsche-Wendt (@prop:scc-hantzsche-wendt). Vậy $b_1 = 0$ không kéo theo $\operatorname{Ric} > 0$ tại một nơi nào đó.
- Mặt $\Sigma_2$ với $K = -1$ có $b_1 = 4 > 2$ (@ex:drc-genus). Theo @thm:boch-bochner, nó không có mêtric nào với $\operatorname{Ric} \ge 0$.
:::

## Một đa tạp cần đến các dạng song song

Đôi khi $b_1 \le n$ là đúng mà vẫn không có mêtric nào với $\operatorname{Ric} \ge 0$.

::: example ex:boch-nil (Một đa tạp nil)
Đặt $N = \Gamma \backslash \mathbb{R}^3$, trong đó $\mathbb{R}^3$ có phép nhân $(x, y, z)(x', y', z') = (x + x', y + y', z + z' + xy')$ của nhóm Heisenberg, và $\Gamma = \mathbb{Z}^3$. Hình lập phương $[0, 1]^3$ gặp mọi quỹ đạo, nên $N$ compact. Các dạng bất biến trái $dx$, $dy$ và $\theta = dz - x \, dy$ xác định trên $N$, và $dx \wedge dy \wedge \theta$ không có không điểm. Vậy $N$ định hướng được.

*$b_1(N) = 2$.* Nhóm $\pi_1(N) = \Gamma$ được sinh bởi ba vectơ đơn vị $a, b, c$, với $ab = bac$ và $c$ nằm trong tâm của nhóm. Một đồng cấu $\Gamma \to \mathbb{R}$ bằng $0$ trên hoán tử $c$, và các giá trị của nó trên $a$ và $b$ là tùy ý. Theo @prop:coh-h1-hom và @thm:drc-de-rham, $b_1(N) = 2$.

*Không có mêtric nào với $\operatorname{Ric} \ge 0$.* Giả sử $N$ có một mêtric như vậy. Theo @thm:boch-hodge, có hai $1$-dạng điều hòa độc lập $\alpha$ và $\beta$. Theo @thm:boch-bochner, chúng song song, nên chúng độc lập tại mỗi điểm. Toán tử sao của một đa tạp có định hướng giao hoán với $\nabla$, vì dạng thể tích song song. Vậy $\star(\alpha \wedge \beta)$ là một $1$-dạng song song, và nó điều hòa. Nó khác $0$, và nó trực giao với $\alpha$ và $\beta$. Vậy $b_1(N) \ge 3$, mâu thuẫn.
:::

Lập luận này cũng đúng với mọi đa tạp compact liên thông $M$ định hướng được có số chiều $3$: với $\operatorname{Ric} \ge 0$, số $b_1$ là $0$, $1$ hoặc $3$. Ở đây điều quan trọng là các dạng song song.

::: check chk:boch-bochner
1. Có mêtric nào trên $T^3$ với $\operatorname{Ric} \ge 0$ mà không phẳng không?
2. Tổng liên thông của hai bản sao của $S^1 \times S^2$ có $b_1 = 2$ và định hướng được. Nó có một mêtric với $\operatorname{Ric} \ge 0$ không?
3. Phần 1 sai ở chỗ nào với $M = \mathbb{R}^2$?
:::
