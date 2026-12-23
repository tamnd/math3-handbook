---
title: "Đường tựa trắc địa"
source: content/G17-geometric-group-theory/02-quasi-isometries/06-qiso-quasigeodesics.md
source_hash: "6df12821"
translator: agent
reviewed_by: ""
---

::: definition def:qiso-quasi-geodesic (Đường tựa trắc địa)
Một **đường tựa trắc địa** trong một không gian mêtric $X$ là một phép nhúng tựa đẳng cự $\gamma \colon I \to X$ của một khoảng $I \subseteq \mathbb{R}$.
:::

Một phép nhúng tựa đẳng cự biến các đường trắc địa thành các đường tựa trắc địa, và các đường này có thể có bước nhảy. Một đường tựa trắc địa không nhất thiết ở gần một đường trắc địa (@fig:qiso-spiral).

::: figure fig:qiso-spiral {fig=g17-qiso-spiral width=1.0}
Đường xoắn ốc $\gamma(t) = t(\cos \log t, \sin \log t)$ với $1 \leq t \leq T$ và $T = e^{2\pi}$, cùng đoạn thẳng từ $\gamma(1)$ đến $\gamma(T)$. (a) Cả đường cong. Đầu của đường nét đứt là $\gamma(Te^{-\pi/2})$, ở khoảng cách $0.2079 \, T$ phía dưới đoạn thẳng. (b) Phần ở gần $0$, phóng to với nhân tử $e^{\pi} = 23.14$. Đó là cùng một đường cong, quay đi một góc $\pi$.
:::

::: proposition prop:qiso-spiral (Đường xoắn ốc lôgarit)
Cho $\gamma \colon [1, \infty) \to \mathbb{R}^2$, $\gamma(t) = t(\cos \log t, \sin \log t)$. Khi đó
$$ |s - t| \leq |\gamma(s) - \gamma(t)| \leq \sqrt2 \, |s - t| \qquad \text{với mọi } s, t \geq 1 , $$ {#eq:qiso-spiral}
nên $\gamma$ là một đường tựa trắc địa với $L = \sqrt2$ và $C = 0$. Không có hằng số $D$ nào sao cho với mỗi $T$, mọi điểm $\gamma(t)$ với $1 \leq t \leq T$ cách đoạn thẳng từ $\gamma(1)$ đến $\gamma(T)$ không quá $D$.
:::

::: proof
Vì $|\gamma(t)| = t$, bất đẳng thức tam giác cho cận dưới. Đạo hàm $\gamma'(t) = (\cos \log t, \sin \log t) + (-\sin \log t, \cos \log t)$ là tổng của hai vectơ đơn vị trực giao, nên nó có độ dài $\sqrt2$. Điều này cho cận trên.

Cho $T = e^{2\pi k}$ với một số nguyên $k \geq 1$. Khi đó $\gamma(1) = (1, 0)$ và $\gamma(T) = (T, 0)$. Điểm $\gamma(Te^{-\pi/2}) = (0, -Te^{-\pi/2})$ cách đoạn thẳng ít nhất $e^{-\pi/2} T > 0.2 \, T$.
:::

Trong mặt phẳng hyperbolic điều này không thể xảy ra. Chương 4 chứng tỏ rằng một đường tựa trắc địa trong $\mathbb{H}^2$ cách đường trắc địa giữa hai đầu của nó không quá một khoảng chỉ phụ thuộc vào $L$ và $C$.

::: check chk:qiso-quasigeodesics
1. Ánh xạ $t \mapsto (t, \sqrt{t})$, $t \geq 0$, có phải là một đường tựa trắc địa trong mặt phẳng không? Ánh xạ $t \mapsto (t, t^2)$ có phải không?
2. Một đường đi trong $\mathbb{Z}^2$ đi $n$ bước sang phải rồi $n$ bước lên trên. Nó là một đường trắc địa của mêtric từ. Góc của nó cách đoạn thẳng nối hai đầu của nó trong mặt phẳng bao xa?
:::
