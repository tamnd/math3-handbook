---
title: "Liên kết: Gauss-Bonnet"
source: content/G6-riemann-surfaces/09-uniformization/08-unfm-link-g3.md
source_hash: "75ab878e"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của G3. Phần còn lại của tập sách không dùng tới nó.

## Dấu của độ cong {#sec:unfm-link-g3-gauss-bonnet link=G3}

G3 đo độ cong trên các mặt có một mêtric Riemann. Với mêtric $\lambda^2 (dx^2 + dy^2)$, độ cong Gauss của nó là @eq:unfm-curvature. Đây là công thức của @thm:egr-isothermal, trong đó $\lambda$ thay cho bình phương của $\lambda$ của chúng tôi. Nửa mặt phẳng $H$ với $m_H$ là mặt phẳng hyperbolic của @def:ccs-hyperbolic-plane, và độ cong $-1$ của nó trong @prop:unfm-hyperbolic-metric chính là độ cong trong @thm:ccs-hyperbolic-curvature.

Cho $X$ là một mặt Riemann compact có giống $g$, và cho $m$ là một mêtric bảo giác trên $X$ với độ cong hằng $K$ và diện tích $A > 0$. G3 phát biểu định lý Gauss-Bonnet toàn cục (@thm:ggb-gauss-bonnet) cho các mặt compact định hướng trong $\mathbb{R}^3$. Như đã nói trong Mục 1.9, cùng công thức đó đúng với một mêtric trên một mặt compact định hướng trừu tượng. Với $m$, định lý cho
$$ K A = \int_X K \, dA = 2 \pi \chi(X) = 2 \pi (2 - 2g) . $$ {#eq:unfm-gauss-bonnet}
Vậy dấu của $K$ là dấu của $\chi(X)$: dương với mặt cầu, bằng $0$ với các xuyến, và âm khi $g \geq 2$. Điều này phù hợp với @thm:unfm-curvature-metric và @prop:unfm-list. Với $K = -1$ ta được $A = 2 \pi (2g - 2)$. Vậy diện tích của mêtric hyperbolic đã được biết trước khi ta có một đa giác cho nhóm. Với $y^2 = x^5 - 1$ diện tích này là $4 \pi$, và với đường bậc bốn Klein là $8 \pi$.

Với một mặt không compact, @eq:unfm-gauss-bonnet có thể không đúng. Đĩa có $\chi = 1$ và độ cong $-1$, còn mặt phẳng có $\chi = 1$ và độ cong $0$. Diện tích của chúng là vô hạn.
