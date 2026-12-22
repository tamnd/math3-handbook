---
title: "Không gian Hölder"
source: content/N11-elliptic-equations/06-schauder-estimates/02-esc-spaces.md
source_hash: "29defb32"
translator: agent
reviewed_by: ""
---

## Thang các không gian

Các không gian thích hợp cho chương này là các **không gian Hölder** $C^{m,\gamma}(\bar U)$ của @def:esm-holder-space. Một hàm trong $C^{m,\gamma}(\bar U)$ có các đạo hàm tới cấp $m$ bị chặn, và $\partial^\alpha u$ với $|\alpha| = m$ [[holder-continuous|liên tục Hölder]] với số mũ $\gamma$. Ta ký hiệu $[D^2 u]_\gamma$ là số lớn nhất trong các nửa chuẩn $[\partial_{ij} u]_\gamma$, và viết $[u]_{\gamma; E}$ nếu cận trên đúng được lấy trên các điểm của một tập $E$. Tương tự, $C^m(\bar U)$ là không gian các hàm mà các đạo hàm tới cấp $m$ thác triển liên tục lên $\bar U$, với chuẩn là tổng của các cận trên đúng.

Nửa chuẩn này nhận biết được thang. Với $v(x) = u(rx)$,
$$ [v]_\gamma = r^\gamma \, [u]_\gamma , \qquad [D^2 v]_\gamma = r^{2+\gamma} \, [D^2 u]_\gamma , $$ {#eq:esc-seminorm-scaling}
trong đó các nửa chuẩn ở vế trái thuộc về miền đã co lại hoặc giãn ra. Mọi ước lượng của chương này được chứng minh trên hình cầu đơn vị và được chuyển sang các hình cầu khác bằng quy tắc này. @fig:esc-spaces cho thấy các không gian nằm trong nhau như thế nào.

::: figure fig:esc-spaces {fig=n11-esc-spaces width=0.8}
Các không gian hàm trên hình cầu đơn vị, từ lớn nhất tới nhỏ nhất. Bên cạnh mỗi khung là một hàm nằm trong không gian lớn hơn và không nằm trong không gian nhỏ hơn kế tiếp.
:::

::: proposition prop:esc-rules (Các quy tắc trong không gian Hölder)
Cho $U$ bị chặn và $0 < \gamma \le 1$.

1. $C^{m,\gamma}(\bar U)$ là một không gian Banach.
2. $[uv]_\gamma \le \sup |u| \, [v]_\gamma + \sup |v| \, [u]_\gamma$, và $\lVert uv \rVert_{C^{0,\gamma}} \le \lVert u \rVert_{C^{0,\gamma}} \lVert v \rVert_{C^{0,\gamma}}$. Nếu $|u| \ge \delta > 0$, thì $\big[ \frac1u \big]_\gamma \le \delta^{-2} [u]_\gamma$.
3. Với $0 < \beta < \gamma$ ta có $[u]_\beta \le \big( 2 \sup |u| \big)^{1 - \beta/\gamma} \, [u]_\gamma^{\beta/\gamma}$.
4. Nếu các $u_j$ bị chặn trong $C^{0,\gamma}(\bar U)$ và hội tụ tại mỗi điểm tới $u$, thì $u \in C^{0,\gamma}(\bar U)$, và $[u]_\gamma \le \liminf_j [u_j]_\gamma$.
:::

::: proof
Phần 4: cho $j \to \infty$ trong $|u_j(x) - u_j(y)| \le [u_j]_\gamma |x - y|^\gamma$ dọc theo một dãy con mà các nửa chuẩn hội tụ tới giới hạn dưới.

Phần 1: một dãy Cauchy $u_j$ hội tụ đều, cùng với các đạo hàm tới cấp $m$, tới một hàm $u \in C^m(U)$. Với $|\alpha| = m$ và $j$ cố định, áp dụng phần 4 cho $\partial^\alpha u_j - \partial^\alpha u_k$ khi $k \to \infty$. Vậy $[\partial^\alpha u_j - \partial^\alpha u]_\gamma$ nhỏ khi $j$ lớn.

Phần 2: viết $u(x)v(x) - u(y)v(y) = u(x)(v(x) - v(y)) + v(y)(u(x) - u(y))$, và $\frac{1}{u(x)} - \frac{1}{u(y)} = \frac{u(y) - u(x)}{u(x)u(y)}$. Khẳng định thứ hai được suy ra vì $\sup |uv| \le \sup |u| \sup |v|$.

Phần 3: $|u(x) - u(y)| = |u(x) - u(y)|^{1 - \beta/\gamma} \, |u(x) - u(y)|^{\beta/\gamma} \le (2 \sup |u|)^{1 - \beta/\gamma} \, [u]_\gamma^{\beta/\gamma} \, |x - y|^\beta$.
:::

Các hàm trơn không trù mật trong $C^{0,\gamma}(\bar U)$ (@exr:esc-not-dense). Vì vậy ta không thể chứng minh một định lý cho các hàm trơn rồi lấy giới hạn theo chuẩn. Phần 4 thay thế cho việc đó: các cận vẫn còn khi lấy giới hạn, và không cần hội tụ theo chuẩn.

## Tính compact và nội suy

::: proposition prop:esc-compact (Các phép nhúng compact)
Cho $U$ là một miền Lipschitz, $m \ge 0$ và $0 < \beta < \gamma \le 1$. Mỗi dãy bị chặn trong $C^{m,\gamma}(\bar U)$ có một dãy con hội tụ trong $C^{m,\beta}(\bar U)$, và do đó cũng hội tụ trong $C^m(\bar U)$.
:::

::: proof
Cho $|\alpha| < m$. Các hàm $\partial^\alpha u_j$ và gradient của chúng bị chặn. Vậy $\partial^\alpha u_j$ bị chặn trong $W^{1,p}(U)$ với mỗi $p$, và khi $p > n$ thì bị chặn trong một $C^{0,\gamma'}(\bar U)$ nào đó theo @thm:esm-embedding. Với $|\alpha| = m$, các hàm này bị chặn trong $C^{0,\gamma}(\bar U)$. Trong cả hai trường hợp chúng bị chặn và liên tục đồng bậc trên tập compact $\bar U$. Theo @thm:asc-arzela-ascoli, một dãy con hội tụ đều, cùng lúc cho mọi $|\alpha| \le m$. Giới hạn của các đạo hàm là các đạo hàm của giới hạn $u$. Áp dụng phần 3 của @prop:esc-rules cho $\partial^\alpha u_j - \partial^\alpha u$ với $|\alpha| = m$: cận trên đúng tiến tới $0$ và nửa chuẩn $[\cdot]_\gamma$ bị chặn. Vậy $[\partial^\alpha u_j - \partial^\alpha u]_\beta \to 0$.
:::

Bổ đề tiếp theo nói rằng $\nabla u$ và $D^2 u$ nằm giữa $u$ và $[D^2 u]_\gamma$. Ta có thể chặn chúng bằng một bội nhỏ của đại lượng cao hơn cộng với một bội lớn của đại lượng thấp hơn.

::: lemma lem:esc-interpolation (Nội suy)
1. Cho $G$ là hình cầu $B_1$ hoặc nửa hình cầu $B_1^+ = \{ x \in B_1 : x_n > 0 \}$, và đặt $G_r = rG$. Có một hằng số $C$ chỉ phụ thuộc vào $n$ và $\gamma$, sao cho với $0 < \delta \le r$ và mọi $u \in C^{2,\gamma}(\bar G_r)$
$$ \sup_{G_r} |\nabla u| \le \delta^{1+\gamma} [D^2 u]_\gamma + \frac{C}{\delta} \sup_{G_r} |u| , \qquad \sup_{G_r} |D^2 u| \le \delta^\gamma [D^2 u]_\gamma + \frac{C}{\delta^2} \sup_{G_r} |u| . $$ {#eq:esc-interpolation}
2. Cho $U$ là một miền Lipschitz. Với mỗi $\varepsilon > 0$ có một hằng số $C_\varepsilon$ sao cho $\lVert u \rVert_{C^2(\bar U)} \le \varepsilon [D^2 u]_\gamma + C_\varepsilon \sup_U |u|$ với mọi $u \in C^{2,\gamma}(\bar U)$.
:::

::: proof
*Phần 2.* Giả sử khẳng định sai với một $\varepsilon$ nào đó. Khi đó có các $u_j$ với $\lVert u_j \rVert_{C^2(\bar U)} = 1$ và $1 > \varepsilon [D^2 u_j]_\gamma + j \sup |u_j|$. Vậy $u_j$ bị chặn trong $C^{2,\gamma}(\bar U)$. Theo @prop:esc-compact, một dãy con hội tụ trong $C^2(\bar U)$ tới một $u$ với $\lVert u \rVert_{C^2(\bar U)} = 1$. Nhưng $\sup |u_j| < \frac1j$, nên $u = 0$. Điều này vô lý.

*Phần 1.* Với $\delta = r = 1$, dùng phần 2 trên $U = G$ với một $\varepsilon$ nhỏ chỉ phụ thuộc vào $n$. Nhờ @eq:esc-seminorm-scaling, các bất đẳng thức đúng với $\delta = r$ và mỗi $r > 0$, và cũng đúng trên các bản tịnh tiến của $G_r$. Bây giờ cho $\delta < r$ và $x \in G_r$. Tập $G_r$ lồi. Vậy nó chứa tập $G' = \{ x + \frac\delta r (y - x) : y \in G_r \}$, là một bản tịnh tiến của $G_\delta$ với $x \in G'$. Áp dụng bất đẳng thức cho $G'$, ta được cận tại $x$.
:::

Chứng minh của phần 2 không cho giá trị nào của $C_\varepsilon$. Với một khoảng, ta có thể tính được một giá trị (@exr:esc-interpolation-line). Phần 1 cũng không cần giá trị nào, vì phép co giãn cho thấy $C_\varepsilon$ tăng thế nào khi $\varepsilon \to 0$.

::: check chk:esc-spaces
1. Với những $\gamma$ và $m$ nào thì $|x|^{5/2}$ thuộc $C^{m,\gamma}(\bar B_1)$?
2. Giả sử $[u]_\gamma < \infty$ với một $\gamma > 1$ trên một tập mở liên thông. $u$ là hàm gì?
3. Hãy kiểm tra rằng hai bất đẳng thức @eq:esc-interpolation có đúng tỉ lệ khi co giãn $u(x) \to u(\lambda x)$.
4. Phần nào trong chứng minh của @prop:esc-compact hỏng khi $\beta = \gamma$?
:::
