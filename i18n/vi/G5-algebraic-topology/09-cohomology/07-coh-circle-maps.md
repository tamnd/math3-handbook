---
title: "Các ánh xạ vào đường tròn"
source: content/G5-algebraic-topology/09-cohomology/07-coh-circle-maps.md
source_hash: "0e3dd45e"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng $H^1(X; \mathbb{Z})$ là nhóm các lớp đồng luân của các ánh xạ từ một phức CW $X$ vào $S^1$.

## Nhóm đối đồng điều thứ nhất

::: proposition prop:coh-h1-hom (Nhóm đối đồng điều thứ nhất) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $X$ là một không gian liên thông đường với một điểm gốc $x_0$, và cho $G$ là một nhóm abel. Khi đó
$$ H^1(X; G) \cong \operatorname{Hom}(H_1(X), G) \cong \operatorname{Hom}(\pi_1(X, x_0), G) . $$ {#eq:coh-h1}
Lớp của một đối chu trình $\varphi$ được biến thành đồng cấu gửi lớp của một vòng $\gamma$ tại $x_0$ tới $\varphi(\gamma)$, trong đó $\gamma$ là một đơn hình kỳ dị $1$ chiều.
:::

::: proof
Nhóm $H_0(X) \cong \mathbb{Z}$ là tự do (@thm:shom-h0), nên $\operatorname{Ext}(H_0(X), G) = 0$, và @thm:coh-uct cho đẳng cấu thứ nhất, bằng phép đánh giá $\operatorname{ev}$. Theo @thm:shom-hurewicz, ánh xạ gửi một vòng tới lớp của nó như một chu trình $1$ chiều là một đồng cấu $\pi_1(X, x_0) \to H_1(X)$, toàn ánh, với nhóm con hoán tử là hạt nhân. Một đồng cấu từ $\pi_1(X, x_0)$ vào nhóm abel $G$ triệt tiêu mọi hoán tử $a b a^{-1} b^{-1}$, nên nó phân tích một cách duy nhất qua $H_1(X)$. Điều này cho đẳng cấu thứ hai.
:::

Vậy $H^1(X)$ không có xoắn, vì một đồng cấu vào $\mathbb{Z}$ triệt tiêu mọi phần tử có cấp hữu hạn.

## Các ánh xạ vào đường tròn

Đường tròn $S^1$ là một nhóm, gồm các số phức có môđun $1$. Vậy các ánh xạ $X \to S^1$ tạo thành một nhóm với phép nhân theo từng điểm, và các lớp đồng luân tạo thành một nhóm $[X, S^1]$. Với một vòng $\lambda \colon [0, 1] \to S^1$, viết $\deg \lambda$ cho bậc của nó (@def:fgrp-loop-degree). Theo @thm:fgrp-circle và @thm:shom-hurewicz, bậc cho một đẳng cấu $H_1(S^1) \cong \mathbb{Z}$. Theo @prop:coh-h1-hom, có đúng một lớp $u \in H^1(S^1)$ với $\operatorname{ev}(u)([\lambda]) = \deg \lambda$ với mọi vòng $\lambda$. Một ánh xạ $f \colon X \to S^1$ cho lớp $f^* u \in H^1(X)$, và $\operatorname{ev}(f^* u)$ gửi lớp của một vòng $\gamma$ trong $X$ tới $\deg (f \circ \gamma)$.

Cho $\exp \colon \mathbb{R} \to S^1$ là ánh xạ phủ $t \mapsto e^{2 \pi i t}$. Nếu $\lambda = \exp \circ \tilde{\lambda}$ và $\mu = \exp \circ \tilde{\mu}$ với các đường trong $\mathbb{R}$, thì thương theo từng điểm $\lambda \mu^{-1}$ là $\exp \circ (\tilde{\lambda} - \tilde{\mu})$. Vậy theo @def:fgrp-loop-degree
$$ \deg (\lambda \mu^{-1}) = \deg \lambda - \deg \mu . $$ {#eq:coh-degree-product}
Ngoài ra $f^* u$ chỉ phụ thuộc vào lớp đồng luân của $f$, theo phần 1 của @thm:coh-cohomology-axioms.

::: theorem thm:coh-circle-maps (Các ánh xạ vào đường tròn) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $X$ là một phức CW liên thông. Ánh xạ
$$ \Theta \colon [X, S^1] \to H^1(X; \mathbb{Z}) , \qquad \Theta[f] = f^* u , $$ {#eq:coh-circle-maps}
là một đẳng cấu nhóm.
:::

::: proof
Theo @eq:coh-degree-product, $\operatorname{ev}$ biến $\Theta[f g^{-1}]$ và $\Theta[f] - \Theta[g]$ thành cùng một đồng cấu. Theo @prop:coh-h1-hom chúng bằng nhau, và $\Theta$ là một đồng cấu.

*Đơn ánh.* Cho $\Theta[f] = 0$. Ta dựng một ánh xạ $\tilde{f} \colon X \to \mathbb{R}$ với $\exp \circ \tilde{f} = f$, lần lượt trên từng khung. Khung $1$ chiều $X^1$ là một đồ thị liên thông (@lem:cw-connected), nên nó liên thông đường và liên thông đường địa phương. Với mỗi vòng $\gamma$ trong $X^1$ tại một ô $0$ chiều $x_0$, $\deg (f \circ \gamma) = 0$. Vậy $f \circ \gamma$ nâng được thành một vòng đóng trong $\mathbb{R}$, và nó đồng luân không. Theo tiêu chuẩn nâng (@thm:covr-lifting-criterion), $f$ có một phép nâng $\tilde{f}$ trên $X^1$. Cho $n \ge 2$, và giả sử $\tilde{f}$ đã được định nghĩa trên $X^{n-1}$. Cho $\Phi_\alpha \colon D^n \to X$ là ánh xạ đặc trưng của một ô $n$ chiều, với ánh xạ dán $\phi_\alpha$. Đĩa là đơn liên, nên $f \circ \Phi_\alpha$ có một phép nâng $L$ trùng với $\tilde{f} \circ \phi_\alpha$ tại một điểm của $S^{n-1}$ (@cor:covr-simply-connected-lift). Trên mặt cầu liên thông $S^{n-1}$, cả hai ánh xạ đều là phép nâng của $f \circ \phi_\alpha$, nên chúng trùng nhau, theo tính duy nhất của phép nâng. Vậy $L$ mở rộng $\tilde{f}$ lên ô đó. Kết quả là liên tục theo @lem:cw-topology. Các ánh xạ $F_s = \exp \circ ((1 - s) \tilde{f})$ với $0 \le s \le 1$ tạo thành một phép đồng luân từ $f$ tới ánh xạ hằng $1$. Vậy $[f] = 0$.

*Toàn ánh.* Cho $\alpha \in H^1(X)$, và cho $\psi \colon H_1(X) \to \mathbb{Z}$ là đồng cấu $\operatorname{ev}(\alpha)$. Ta dựng $f$ bằng quy nạp theo các khung của $X$.

1. *Khung $1$ chiều.* Khung $1$ chiều $X^1$ là một đồ thị liên thông. Chọn một cây tối đại $T$ trong nó (@lem:svk-maximal-tree). Với mỗi cạnh $e$ nằm ngoài $T$, cho $\gamma_e$ là vòng chạy trong $T$ từ $x_0$ tới điểm đầu của $e$, dọc theo $e$, rồi theo $T$ trở về $x_0$. Các vòng này là một cơ sở của nhóm tự do $\pi_1(X^1, x_0)$ (@thm:svk-graph-free), nên các lớp của chúng là một cơ sở của $H_1(X^1)$. Đặt $f = 1$ trên $T$, và trên cạnh $e$ đặt $f$ là $t \mapsto e^{2 \pi i \psi(\gamma_e) t}$ theo tham số $t \in [0, 1]$ của cạnh. Khi đó $\deg (f \circ \gamma_e) = \psi(\gamma_e)$ với mỗi $e$, trong đó $\gamma_e$ cũng ký hiệu lớp của nó trong $H_1(X)$. Vậy $(f|_{X^1})^* u$ là đồng cấu $\psi \circ i_*$ trên $H_1(X^1)$, với $i \colon X^1 \to X$ là phép nhúng.
2. *Các ô $2$ chiều.* Cho $\phi \colon S^1 \to X^1$ dán một ô $2$ chiều. Nó mở rộng được lên đĩa trong $X$, nên $i_* \phi_* = 0$ trên $H_1$ (@cor:shom-contractible). Do đó $\deg (f \circ \phi) = \psi(i_* \phi_* [S^1]) = 0$, và $f \circ \phi \colon S^1 \to S^1$ đồng luân không (@prop:fgrp-circle-classes). Theo @prop:htpy-nullhomotopic-extends, $f$ mở rộng được lên ô đó. Điều này cho $f$ trên $X^2$.
3. *Các ô chiều cao hơn.* Cho $\phi \colon S^{k-1} \to X^{k-1}$ dán một ô $k$ chiều với $k \ge 3$. Mặt cầu $S^{k-1}$ là đơn liên, nên $f \circ \phi$ nâng được lên $\mathbb{R}$ (@cor:covr-simply-connected-lift), và nó đồng luân không như trong phần đơn ánh. Vậy $f$ mở rộng được lên ô đó.

Một ánh xạ trên $X$ là liên tục khi nó liên tục trên mỗi ô đóng (@lem:cw-topology), nên các bước trên cho một ánh xạ $f \colon X \to S^1$. Mỗi chu trình $1$ chiều của $X$ đồng điều với một chu trình trong $X^1$, vì $H_1(X^1) \to H_1(X)$ là toàn ánh (@thm:cw-two-skeleton và @thm:shom-hurewicz). Trên $X^1$ lớp $f^* u$ trùng với $\psi$, nên $\operatorname{ev}(f^* u) = \psi$ và $\Theta[f] = \alpha$.
:::

Với một phức CW liên thông $X$ có nhóm cơ bản hữu hạn, như $\mathbb{R}P^n$ với $n \ge 2$ hoặc một không gian thấu kính, ta có $H^1(X) = 0$, nên mọi ánh xạ vào đường tròn đều đồng luân không. Với $\mathbb{R}P^2$ đây là @prop:covr-rp2-circle. Với một đồ thị liên thông $X$ có $V$ đỉnh và $E$ cạnh, $[X, S^1] \cong \mathbb{Z}^{E - V + 1}$, một số vòng quấn cho mỗi cạnh nằm ngoài một cây tối đại (@exr:coh-circle-graphs).

## Mặt xuyến

Mặt xuyến $T = \mathbb{R}^2 / \mathbb{Z}^2$ có $H^1(T) \cong \mathbb{Z}^2$, với cơ sở đối ngẫu với các vòng $a$ và $b$ dọc theo hai trục (@prop:coh-free-case). Với các số nguyên $p$ và $q$, ánh xạ
$$ f_{p, q}(x, y) = e^{2 \pi i (p x + q y)} $$ {#eq:coh-torus-map}
được định nghĩa tốt trên $T$, vì $p x + q y$ thay đổi một số nguyên khi $(x, y)$ thay đổi một phần tử của $\mathbb{Z}^2$. Số vòng quấn của nó dọc theo $a$ là $p$ và dọc theo $b$ là $q$. Vậy $\Theta[f_{p, q}] = (p, q)$, và theo @thm:coh-circle-maps mỗi ánh xạ $T \to S^1$ đồng luân với một ánh xạ $f_{p, q}$.

Giá trị của $f^* u$ trên một vòng đếm số giao điểm có dấu của vòng đó với một tập mức của $f$, chẳng hạn $f = -1$ trong @fig:coh-circle-map. Cũng như vậy, đối chu trình $\varphi$ của @fig:coh-klein tương ứng với một ánh xạ từ chai Klein vào đường tròn quấn một lần dọc theo $a$ (@thm:coh-circle-maps).

::: figure fig:coh-circle-map {fig=g5-coh-circle-map width=0.85}
Ánh xạ $f_{2, 1}$ từ mặt xuyến vào đường tròn, vẽ trên hình vuông có các cạnh đối diện được dán. Tập mức $f_{2, 1} = -1$ là tập các đường thẳng $2 x + y \in \frac{1}{2} + \mathbb{Z}$. Trên mặt xuyến nó là một đường cong đóng. Nó cắt cạnh $a$ hai lần và cạnh $b$ một lần, nên đối chu trình của ánh xạ có giá trị $2$ trên $a$ và $1$ trên $b$.
:::

::: check chk:coh-circle-maps
1. Vì sao mọi ánh xạ từ $S^2$ vào $S^1$ đều đồng luân không?
2. Hãy tìm lớp $\Theta[f]$ của ánh xạ $f(x, y) = e^{2 \pi i (3 x - y)}$ trên mặt xuyến.
3. Có bao nhiêu lớp đồng luân các ánh xạ từ $S^1 \vee S^1$ vào $S^1$, và chúng được mô tả như thế nào?
:::
