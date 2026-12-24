---
title: "Liên kết: số vòng quấn"
source: content/G5-algebraic-topology/02-fundamental-group/07-fgrp-link-n2.md
source_hash: "b62d95a5"
translator: agent
reviewed_by: ""
---

N2 đếm số lần một đường cong đóng đi vòng quanh một điểm bằng một tích phân đường, còn N5 và N10 đếm số vòng của một đường cong hay của một ánh xạ đường tròn theo cách riêng của chúng. Mục này chỉ ra rằng mọi cách đếm ấy đều là bậc của @sec:fgrp-circle. Các chương sau không phụ thuộc vào mục này.

## Bậc là số vòng quấn {#sec:fgrp-link-winding link=N2,N5,N10}

N2 định nghĩa số vòng quấn $w(\boldsymbol{\gamma}, \mathbf{p})$ của một đường cong đóng trơn từng khúc $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^2$ quanh một điểm $\mathbf{p}$ nằm ngoài vết của nó là $1/2\pi$ lần tích phân đường của trường góc (@def:winding-number, @eq:li-winding). Đặt $\hat{\gamma}(s) = \boldsymbol{\gamma}(a + s(b - a)) - \mathbf{p}$, một vòng trong $\mathbb{R}^2 \setminus \{ 0 \}$.

::: proposition prop:fgrp-winding-degree (Số vòng quấn và bậc) {lean="none: phát biểu dùng số vòng quấn của một vòng trong mặt phẳng quanh một điểm, mà Mathlib không có"}
$w(\boldsymbol{\gamma}, \mathbf{p}) = \deg \hat{\gamma}$, bậc của $\hat{\gamma}$ quanh $0$.
:::

::: proof
Chứng minh của @thm:winding-integer dựng một hàm liên tục $\theta \colon [a, b] \to \mathbb{R}$ với $\boldsymbol{\gamma}(t) - \mathbf{p} = r(t)(\cos\theta(t), \sin\theta(t))$, trong đó $r(t) > 0$, và với $\theta(b) - \theta(a) = 2\pi \, w(\boldsymbol{\gamma}, \mathbf{p})$. Vậy $s \mapsto \theta(a + s(b - a)) / 2\pi$ là một phép nâng của vòng $\hat{\gamma} / |\hat{\gamma}|$, theo nghĩa của @sec:fgrp-circle. Theo @def:fgrp-loop-degree, bậc của vòng ấy là $(\theta(b) - \theta(a)) / 2\pi = w(\boldsymbol{\gamma}, \mathbf{p})$.
:::

Như vậy bậc mở rộng số vòng quấn cho các đường cong đóng liên tục, nơi tích phân đường không còn nghĩa. Nó cũng giải thích hành vi của $w$. Hãy di chuyển $\mathbf{p}$ dọc một đường $\mathbf{q}(t)$ không chạm vết. Các vòng $\hat{\gamma}$ với $\mathbf{q}(t)$ thay cho $\mathbf{p}$ tạo thành một đồng luân qua các vòng trong $\mathbb{R}^2 \setminus \{ 0 \}$, nên bậc của chúng bằng nhau theo @lem:fgrp-degree-homotopy. Do đó $w(\boldsymbol{\gamma}, \cdot)$ không đổi trên mỗi thành phần liên thông đường của phần bù của vết. Với đường limaçon của @fig:li-winding-number, nó nhận các giá trị $2$, $1$ và $0$.

N5 đếm các không điểm bằng chỉ số $n(\gamma, a) = \frac{1}{2\pi i} \oint_\gamma dz / (z - a)$ của @def:cint-index. Với $a = 0$, viết $z = x + i y$. Khi đó $dz / z = (x \, dx + y \, dy) / (x^2 + y^2) + i (-y \, dx + x \, dy) / (x^2 + y^2)$. Phần thực là gradient của $\log |z|$, nên tích phân của nó dọc một đường cong đóng bằng $0$, còn phần ảo là trường góc. Vậy $n(\gamma, 0) = w(\gamma, 0)$. Nguyên lý acgumen (@thm:argp-argument-principle), ở dạng @eq:argp-winding, khi đó nói rằng số không điểm trừ số cực điểm của $f$ bên trong $\gamma$ bằng bậc của vòng $f \circ \gamma$ quanh $0$. Chứng minh của @cor:fgrp-algebra đã dùng cách đếm này cho một đa thức và một đường tròn bán kính lớn, với các đồng luân thay cho tích phân.

N10 viết đường tròn dưới dạng $\mathbb{S} = \mathbb{R}/\mathbb{Z}$ và định nghĩa bậc $d$ của một ánh xạ đường tròn $f$ qua một phép nâng $F$ với $F(x + 1) = F(x) + d$ (@def:orb-degree). Qua phép đồng phôi $\mathbb{S} \cong S^1$ của N10, cảm sinh bởi $p$, thu hẹp của $F$ lên $I$ là một phép nâng của vòng $s \mapsto f(p(s))$. Vậy bậc theo N10 là $F(1) - F(0)$, tức bậc của vòng này.

::: example ex:fgrp-cubic (Đếm không điểm của một đa thức bậc ba)
Cho $g(z) = z^3 + \frac12 z$ và $\gamma_r(s) = r e^{2\pi i s}$. Trên đường tròn $|z| = \frac12$ ta có $|z^3| = \frac18 < \frac14 = |\frac12 z|$. Vậy $g_t(z) = t z^3 + \frac12 z$ không có không điểm trên đường tròn với $t \in I$, và như trong chứng minh của @cor:fgrp-algebra, $\deg(g \circ \gamma_{1/2}) = \deg(\frac12 \gamma_{1/2}) = 1$. Trên đường tròn $|z| = 1$ ta có $|\frac12 z| = \frac12 < 1 = |z^3|$, và đồng luân $z^3 + \frac{t}{2} z$ cho $\deg(g \circ \gamma_1) = \deg \omega_3 = 3$. Theo nguyên lý acgumen, $g$ có một không điểm trong đĩa $|z| < \frac12$ và ba không điểm trong $|z| < 1$, tính cả cấp. Điều này khớp với các không điểm $0$ và $\pm i / \sqrt{2}$, trong đó $1 / \sqrt{2} \approx 0.707$. Việc so sánh hai số hạng chính là ý tưởng của định lý Rouché (@thm:argp-rouche). Phép thử `TestCubicImage` lấy $64$ điểm của mỗi đường cong ảnh làm một vòng đa giác, và cả hai thuật toán đều cho các bậc $1$ và $3$.
:::

::: check chk:fgrp-link-n2
1. Cho $\boldsymbol{\gamma}$ chạy hai lần quanh đường tròn đơn vị. $w(\boldsymbol{\gamma}, (\tfrac12, 0))$ và $w(\boldsymbol{\gamma}, (2, 0))$ bằng bao nhiêu?
2. Cho $f(z) = z^3$ và $\gamma$ là đường tròn đơn vị. Bậc của $f \circ \gamma$ bằng bao nhiêu, và nguyên lý acgumen nói gì?
:::
