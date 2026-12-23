---
title: "Không gian thấu kính và mặt cầu Poincaré"
source: content/G8-riemannian-geometry/10-space-forms/05-scc-lens.md
source_hash: "30a9292e"
translator: agent
reviewed_by: ""
---

## Không gian thấu kính

Cho $p \ge 1$ và cho $q$ nguyên tố cùng nhau với $p$. Với $\zeta = e^{2\pi i/p}$, ma trận
$$ T_q(z_1, z_2) = (\zeta z_1, \zeta^q z_2) $$ {#eq:scc-lens}
của $O(4)$ sinh ra một nhóm cyclic cấp $p$. Đây là tác động @eq:covr-lens-action. Không lũy thừa $T_q^j \ne 1$ nào có trị riêng $1$. Vậy [[lens-space|không gian thấu kính]] $L(p, q) = S^3/\langle T_q\rangle$ là một dạng không gian cầu với $\pi_1 \cong \mathbb{Z}/p$ (@prop:covr-lens) và thể tích $2\pi^2/p$. Không gian $L(1, 1)$ là $S^3$, và $L(2, 1)$ là $\mathbb{R}P^3$. Trong @fig:scc-lens có một ô của $L(5, 2)$.

::: figure fig:scc-lens {fig=g8-scc-lens width=0.9}
(a) Một ô của $L(5, 2)$: các điểm của $S^3$ với $|\arg z_1| \le \frac{\pi}{5}$, trong phép chiếu nổi từ $(-1, 0)$. Hai chỏm của nó là hai nửa của các mặt cầu lớn. Chúng gặp nhau trong đường tròn $z_1 = 0$ theo góc $\frac{2\pi}{5}$. (b) Chỏm trên và (c) chỏm dưới, cả hai được nhìn từ trên xuống. Ánh xạ $T_2$ biến chỏm dưới thành chỏm trên sau một phép xoay $\frac{2}{5}$ vòng, nên các hình quạt có cùng số được dán với nhau.
:::

Ánh xạ $T_q$ cộng $\frac{2\pi}{p}$ vào $\arg z_1$, nên $p$ ảnh của ô $|\arg z_1| \le \frac{\pi}{p}$ lấp đầy $S^3$ mà không có điểm trong chung.

::: proposition prop:scc-lens-isometry (Các không gian thấu kính đẳng cự)
Cho $q$ và $q'$ nguyên tố cùng nhau với $p$. Khi đó $L(p, q)$ và $L(p, q')$ đẳng cự với nhau khi và chỉ khi $q' \equiv \pm q$ hoặc $qq' \equiv \pm 1$ theo môđun $p$.
:::

::: proof
*Chiều đủ.* Phép đẳng cự $(z_1, z_2) \mapsto (z_1, \bar{z}_2)$ của $S^3$ liên hợp $T_q$ thành $T_{-q}$. Cho $qq' \equiv 1$. Phép đẳng cự $(z_1, z_2) \mapsto (z_2, z_1)$ liên hợp $T_q$ thành $(z_1, z_2) \mapsto (\zeta^q z_1, \zeta z_2)$, và lũy thừa $q'$ của ánh xạ này là $T_{q'}$. Vì $q'$ nguyên tố cùng nhau với $p$, lũy thừa này sinh ra cùng một nhóm. Vậy hai nhóm liên hợp với nhau, và @thm:scc-killing-hopf áp dụng được. Trường hợp $qq' \equiv -1$ kết hợp cả hai.

*Chiều cần.* Theo @thm:scc-killing-hopf, có một $\psi \in O(4)$ liên hợp nhóm này thành nhóm kia. Vậy $\psi T_q \psi^{-1} = T_{q'}^j$ với $j$ nguyên tố cùng nhau với $p$. Xét như một ma trận thực, $T_q$ có các trị riêng phức $\zeta^{\pm 1}$ và $\zeta^{\pm q}$. Vậy, tính cả bội và theo môđun $p$,
$$ \{1, -1, q, -q\} = \{j, -j, jq', -jq'\} . $$
Nếu $j \equiv \pm 1$, hãy bỏ $1$ và $-1$ ở cả hai vế. Còn lại $\{q, -q\} = \{q', -q'\}$, nên $q' \equiv \pm q$. Nếu không thì $1 \equiv \pm jq'$. Lại bỏ hai số đó: $\{q, -q\} = \{j, -j\}$, nên $j \equiv \pm q$ và $qq' \equiv \pm jq' \equiv \pm 1$.
:::

Chứng minh cho phép các phép đẳng cự đổi định hướng. Chúng là lý do của các dấu.

::: example ex:scc-lens-five (L(5, 1) và L(5, 2))
Ta có $2 \not\equiv \pm 1$ và $1 \cdot 2 \not\equiv \pm 1$ theo môđun $5$. Vậy $L(5, 1)$ và $L(5, 2)$ không đẳng cự với nhau, mặc dù chúng có cùng độ cong, cùng thể tích và cùng nhóm cơ bản. Nhưng $L(7, 2)$ và $L(7, 4)$ đẳng cự với nhau, vì $2 \cdot 4 = 8 \equiv 1$ theo môđun $7$.

Sự khác nhau thấy được qua các độ dài. Ánh xạ $T_1$ nhân cả vectơ với $\zeta$. Vậy nó dời mỗi điểm một khoảng $\frac{2\pi}{5}$, và qua mỗi điểm của $L(5, 1)$ có một đường trắc địa đóng có độ dài này. Trong $L(5, 2)$, các lũy thừa của $T_2$ dời một điểm một khoảng $t$ với $\cos t = |z_1|^2\cos\frac{2\pi j}{5} + |z_2|^2\cos\frac{4\pi j}{5}$. Giá trị $t = \frac{2\pi}{5}$ chỉ xuất hiện khi $z_2 = 0$ hoặc $z_1 = 0$. Vậy đúng hai đường trắc địa đóng có độ dài này. Trong @fig:scc-clifford có một mặt xuyến nằm giữa chúng.
:::

::: figure fig:scc-clifford {fig=g8-scc-clifford width=1.0}
Mặt xuyến $|z_1| = |z_2| = \frac{1}{\sqrt{2}}$ trong $S^3$ là một hình vuông phẳng có các cạnh đối diện được dán với nhau. Các trục của nó là $\arg z_1$ và $\arg z_2$, tính theo phần của một vòng. Các chấm là quỹ đạo của đỉnh. (a) Nhóm của $L(5, 1)$ dời mỗi chấm dọc theo đường chéo một khoảng $\frac{2\pi}{5} = 1.2566$ trong $S^3$. (b) Với $L(5, 2)$, các chấm tạo thành một mẫu hình vuông, và hai chấm cạnh nhau có khoảng cách $1.8235$ trong $S^3$.
:::

## Một mặt cầu đồng điều không phải là mặt cầu

Theo @ex:rmet-su2, nhóm $SU(2)$ gồm các quaternion đơn vị là $S^3$, và phép nhân từ bên trái với một phần tử là một phép đẳng cự. Nó không có điểm bất động nếu phần tử đó khác $1$. Vậy với mỗi nhóm con hữu hạn $G$ của $SU(2)$, thương $S^3/G$ là một dạng không gian cầu.

Cho $\mathcal{I} \subset SO(3)$ là nhóm gồm $60$ phép quay của khối hai mươi mặt đều, và cho $\rho \colon SU(2) \to SO(3)$ là phủ hai lá của @thm:lgp-su2-so3. Nhóm $\mathcal{I}^* = \rho^{-1}(\mathcal{I})$ có $120$ phần tử. **Mặt cầu Poincaré** là $S^3/\mathcal{I}^*$.

::: proposition prop:scc-poincare (Mặt cầu Poincaré)
1. Không gian $S^3/\mathcal{I}^*$ có các nhóm đồng điều của $S^3$, nhưng nhóm cơ bản của nó có cấp $120$. Thể tích của nó là $\frac{\pi^2}{60} = 0.164493$.
2. Nó đẳng cự với khối mười hai mặt đều của $S^3$ có các góc nhị diện $120°$, trong đó mỗi mặt được dán với mặt đối diện sau một phép xoay $\frac{1}{10}$ vòng.
:::

::: proof
*Phần 1.* Theo @thm:covr-deck-group, cấp của nhóm cơ bản là cấp của $\mathcal{I}^*$, và thể tích là $\frac{2\pi^2}{120}$. Ta chứng minh rằng $\mathcal{I}^*$ bằng nhóm con hoán tử $C$ của nó. Nhóm $\mathcal{I} \cong A_5$ (@thm:isp-icosahedral) là đơn và không abel (@thm:alt-a5-simple), nên nó là nhóm con hoán tử của chính nó, và $\rho(C) = \mathcal{I}$. Do đó $C$ có cấp $120$ hoặc $60$. Nếu cấp của nó là $60$, thì $\rho$ là một đẳng cấu từ $C$ đến $A_5$, và $C$ có một phần tử cấp $2$. Theo @thm:scc-cyclic, phần tử này là $-1$. Nhưng $\rho(-1) = 1$, mâu thuẫn. Vậy $C = \mathcal{I}^*$, và $H_1 = 0$ theo @thm:shom-hurewicz. Các phép nhân từ bên trái thuộc một nhóm liên thông, nên chúng bảo toàn định hướng, và thương $X$ có định hướng. Theo @thm:pdual-closed, $H_3(X) \cong \mathbb{Z}$ và $H_2(X) \cong H^1(X) \cong \mathrm{Hom}(H_1(X), \mathbb{Z}) = 0$.

*Phần 2.* Nếu $\rho(g)$ là một phép quay một góc $\theta$, thì $g$ có khoảng cách $\frac{\theta}{2}$ hoặc $\pi - \frac{\theta}{2}$ đến $1$. Các góc trong $\mathcal{I}$ là $0°$, $72°$, $144°$, $120°$ và $180°$. Vậy, không kể phần tử đơn vị, các phần tử của $\mathcal{I}^*$ gần $1$ nhất là mười hai phần tử $g_{\mathbf{n}} = \cos 36° + \sin 36°\,\mathbf{n}$, trong đó $\mathbf{n}$ là một đỉnh của khối hai mươi mặt. Mọi phần tử khác có khoảng cách ít nhất là $60°$. Gọi $P$ là tập các điểm $x = \cos r + \sin r\,\mathbf{v}$, $|\mathbf{v}| = 1$, có khoảng cách đến $1$ không lớn hơn khoảng cách đến mỗi $g_{\mathbf{n}}$. Điều kiện là $\cos r \ge \cos r\cos 36° + \sin r\sin 36°\,\mathbf{v} \cdot \mathbf{n}$. Có một $\mathbf{n}$ với $\mathbf{v} \cdot \mathbf{n} > 0$, nên $\cos r > 0$ trên $P$, và điều kiện là
$$ (\tan r\,\mathbf{v}) \cdot \mathbf{n} \le \tan 18° \quad \text{với mỗi } \mathbf{n} . $$
Vậy trong phép chiếu $x \mapsto \tan r\,\mathbf{v}$ từ tâm của mặt cầu, $P$ là một khối mười hai mặt đều của $\mathbb{R}^3$ có bán kính nội tiếp $\tan 18°$. Trong một khối mười hai mặt đều của $\mathbb{R}^3$, bán kính nội tiếp bằng $0.794654$ lần bán kính ngoại tiếp, nên $\tan r \le 0.40888$ và $r \le 22.3° < 30°$ trên $P$. Do đó các điểm của $P$ gần $1$ hơn là gần các phần tử còn lại đó của $\mathcal{I}^*$. Vậy $P$ gồm các điểm mà $1$ là một phần tử gần nhất. Phép nhân từ bên trái với $g$ biến $P$ thành tập tương ứng của $g$. Vậy $120$ ảnh của $P$ lấp đầy $S^3$ mà không có điểm trong chung, và thương là $P$ với các mặt được dán.

Mặt của $P$ theo hướng $-\mathbf{n}$ là $P \cap g_{\mathbf{n}}^{-1}P$. Phần tử $g_{\mathbf{n}}$ biến nó thành $g_{\mathbf{n}}P \cap P$, tức là mặt theo hướng $\mathbf{n}$. Với $h = \cos 18° + \sin 18°\,\mathbf{n}$, ta có $g_{\mathbf{n}}x = h(hxh^{-1})h$. Ánh xạ $x \mapsto hxh^{-1}$ là phép xoay một góc $36°$ quanh trục $\mathbf{n}$. Ánh xạ $x \mapsto hxh$ dời $1$ đến $g_{\mathbf{n}}$, và nó cố định mỗi vectơ trực giao với $1$ và $\mathbf{n}$. Vậy nó là phép tịnh tiến dọc theo trục mà không xoay.

Cho $\mathbf{n}$ và $\mathbf{n}'$ là hai đỉnh kề nhau, nên $\mathbf{n} \cdot \mathbf{n}' = \frac{1}{\sqrt{5}}$. Các tích vô hướng của $1$, $g_{\mathbf{n}}$ và $g_{\mathbf{n}'}$ đều bằng $\cos 36°$, vì $\cos^2 36° + \frac{1}{\sqrt{5}}\sin^2 36° = \cos 36°$. Vậy ba ô tại cạnh chung được đặt đối xứng, và mỗi ô có góc $120°$.
:::

Threlfall và Seifert tìm ra ô này của nhóm [@seifertthrelfall1931], còn Weber và Seifert dán các khối mười hai mặt với các phép xoay $\frac{1}{10}$ và $\frac{3}{10}$ vòng [@weberseifert1933].

::: check chk:scc-lens
1. Không gian $L(8, 3)$ có đẳng cự với $L(8, 5)$ không? Nó có đẳng cự với $L(8, 1)$ không?
2. Số lá của $S^3 \to S^3/\mathcal{I}^*$ là $120$. Có bao nhiêu ô gặp nhau tại mỗi đỉnh của mẫu các ô?
3. Vì sao cũng lập luận đó không cho thấy rằng $S^3/Q_8$ có $H_1 = 0$?
:::
