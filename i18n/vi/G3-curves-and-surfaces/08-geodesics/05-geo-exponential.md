---
title: Ánh xạ mũ
source: content/G3-curves-and-surfaces/08-geodesics/05-geo-exponential.md
source_hash: "c126121a"
translator: agent
reviewed_by: ""
---

Từ một điểm $\mathbf{p}$ các đường trắc địa đi ra theo mọi hướng. Nếu ta đi theo mỗi đường trong thời gian $1$, ta được một ánh xạ từ mặt phẳng tiếp xúc tại $\mathbf{p}$ vào mặt. Gần $\mathbf{0}$ nó là một vi phôi, và nó cho các tọa độ có tâm tại $\mathbf{p}$ trong đó các đường trắc địa xuyên tâm là các đường tọa độ. Trong các tọa độ này dạng cơ bản thứ nhất đơn giản hết mức có thể.

## Định nghĩa

::: definition def:geo-exponential-map (Ánh xạ mũ)
Cho $\mathbf{p} \in S$. Với $\mathbf{w} \in T_{\mathbf{p}}S$ sao cho đường trắc địa $\boldsymbol{\gamma}_{\mathbf{w}}$ với $\boldsymbol{\gamma}_{\mathbf{w}}(0) = \mathbf{p}$ và $\boldsymbol{\gamma}_{\mathbf{w}}'(0) = \mathbf{w}$ được xác định trên $[0, 1]$, **ánh xạ mũ** tại $\mathbf{p}$ là
$$ \exp_{\mathbf{p}}(\mathbf{w}) = \boldsymbol{\gamma}_{\mathbf{w}}(1) . $$ {#eq:geo-exp}
:::

::: lean def:geo-exponential-map
:::

Theo phần 4 của @thm:geo-existence, $\exp_{\mathbf{p}}(t\mathbf{w}) = \boldsymbol{\gamma}_{t\mathbf{w}}(1) = \boldsymbol{\gamma}_{\mathbf{w}}(t)$. Vậy ảnh của đoạn thẳng từ $\mathbf{0}$ đến $\mathbf{w}$ là đường trắc địa từ $\mathbf{p}$ với vận tốc ban đầu $\mathbf{w}$, cho đến thời điểm $1$. Độ dài của nó là $\lVert \mathbf{w} \rVert$, vì đường trắc địa có tốc độ không đổi $\lVert \mathbf{w} \rVert$. Ánh xạ đặt mặt phẳng tiếp xúc lên mặt mà không kéo giãn các đường xuyên tâm.

Ánh xạ được xác định trên một hình cầu quanh $\mathbf{0}$. Cho $V$, $\delta$ và $\varepsilon$ như trong phần 3 của @thm:geo-existence, với điểm $\mathbf{p}$. Nếu $\lVert \mathbf{w} \rVert < \delta\varepsilon/2$, thì $\mathbf{w} = (\varepsilon/2)\,\mathbf{w}_1$ với $\lVert \mathbf{w}_1 \rVert < \delta$, và $\boldsymbol{\gamma}_{\mathbf{w}}(t) = \boldsymbol{\gamma}_{\mathbf{w}_1}(\varepsilon t/2)$ được xác định với $\lvert t \rvert < 2$. Vậy $\exp_{\mathbf{p}}$ được xác định trên hình cầu $B_{\delta\varepsilon/2}(\mathbf{0})$ của $T_{\mathbf{p}}S$, và theo phần 3 nó trơn ở đó. Trên mặt phẳng $\exp_{\mathbf{p}}(\mathbf{w}) = \mathbf{p} + \mathbf{w}$ trên toàn bộ $T_{\mathbf{p}}S$. Trên mặt cầu đơn vị @prop:geo-sphere cho, với $\mathbf{w} \ne \mathbf{0}$,
$$ \exp_{\mathbf{p}}(\mathbf{w}) = \cos\lVert \mathbf{w} \rVert\,\mathbf{p} + \sin\lVert \mathbf{w} \rVert\,\frac{\mathbf{w}}{\lVert \mathbf{w} \rVert} . $$ {#eq:geo-exp-sphere}
Ánh xạ này được xác định trên toàn bộ $T_{\mathbf{p}}S^2$. Nó biến hình cầu mở bán kính $\pi$ một đối một lên mặt cầu bỏ đi điểm $-\mathbf{p}$, và biến cả đường tròn $\lVert \mathbf{w} \rVert = \pi$ thành $-\mathbf{p}$.

::: theorem thm:geo-exp-diffeo (Ánh xạ mũ là một vi phôi địa phương)
Vi phân của $\exp_{\mathbf{p}}$ tại $\mathbf{0}$ là ánh xạ đồng nhất của $T_{\mathbf{p}}S$. Có $\varepsilon > 0$ sao cho $\exp_{\mathbf{p}}$ biến hình cầu $B_\varepsilon(\mathbf{0})$ của $T_{\mathbf{p}}S$ một cách vi phôi lên một tập mở của $S$.
:::

::: proof
Với $\mathbf{w} \in T_{\mathbf{p}}S$, đường cong $t \mapsto t\mathbf{w}$ có vận tốc $\mathbf{w}$ tại $t = 0$, và ảnh của nó $\exp_{\mathbf{p}}(t\mathbf{w}) = \boldsymbol{\gamma}_{\mathbf{w}}(t)$ có vận tốc $\mathbf{w}$. Vậy $d(\exp_{\mathbf{p}})_{\mathbf{0}}(\mathbf{w}) = \mathbf{w}$. Mặt phẳng $T_{\mathbf{p}}S$ là một mặt chính quy, và ánh xạ đồng nhất là một đẳng cấu. Theo định lý hàm ngược trên mặt (@thm:rsf-inverse-function), $\exp_{\mathbf{p}}$ biến một tập mở $W \ni \mathbf{0}$ một cách vi phôi lên một tập mở của $S$. Chọn $\varepsilon$ với $B_\varepsilon(\mathbf{0}) \subseteq W$. Với một mặt trừu tượng, dùng định lý hàm ngược của N2 trong bản đồ.
:::

## Lân cận chuẩn tắc và tọa độ cực

::: definition def:geo-normal-neighbourhood (Lân cận chuẩn tắc và đường tròn trắc địa)
Nếu $\exp_{\mathbf{p}}$ biến $B_\varepsilon(\mathbf{0})$ một cách vi phôi lên một tập mở $V$, thì $V$ là một **lân cận chuẩn tắc** của $\mathbf{p}$, bán kính $\varepsilon$. Với $0 < r < \varepsilon$, ảnh của đường tròn $\lVert \mathbf{w} \rVert = r$ là **đường tròn trắc địa** bán kính $r$ quanh $\mathbf{p}$, và các đường cong $t \mapsto \exp_{\mathbf{p}}(t\mathbf{v})$ với $\lVert \mathbf{v} \rVert = 1$ và $0 \le t < \varepsilon$ là các **đường trắc địa xuyên tâm**.
:::

Trên mặt cầu mỗi $\varepsilon \le \pi$ cho một lân cận chuẩn tắc, và các đường tròn trắc địa quanh cực bắc là các vòng vĩ độ. Trên mặt trụ của @prop:geo-cylinder, $\exp_{\mathbf{p}}$ là ánh xạ cuộn mặt phẳng lên mặt trụ sau một phép tịnh tiến của mặt phẳng. Nó một đối một trên $B_\varepsilon(\mathbf{0})$ khi và chỉ khi không có hai điểm nào của hình cầu sai khác nhau $(2\pi, 0)$, tức là khi $\varepsilon \le \pi$. Một đường tròn trắc địa bán kính $r > \pi$ quanh $\mathbf{p}$ trên mặt trụ sẽ tự chồng lên chính nó.

Tọa độ cực trong mặt phẳng tiếp xúc cho các tọa độ trên lân cận chuẩn tắc. Cho $\mathbf{e}_1$, $\mathbf{e}_2$ là một cơ sở trực chuẩn của $T_{\mathbf{p}}S$.

::: definition def:geo-polar-coordinates (Tọa độ cực trắc địa)
Cho $V$ là một lân cận chuẩn tắc của $\mathbf{p}$ bán kính $\varepsilon$. **Tọa độ cực trắc địa** quanh $\mathbf{p}$ được cho bởi
$$ \mathbf{x}(\rho, \theta) = \exp_{\mathbf{p}}(\rho\cos\theta\,\mathbf{e}_1 + \rho\sin\theta\,\mathbf{e}_2) , \qquad 0 < \rho < \varepsilon . $$ {#eq:geo-polar}
Trên mỗi tập $0 < \rho < \varepsilon$, $\theta_0 < \theta < \theta_0 + 2\pi$, ánh xạ $\mathbf{x}$ là một bản đồ. Ảnh của nó là $V$ bỏ đi $\mathbf{p}$ và bỏ đi đường trắc địa xuyên tâm theo hướng $\theta_0$.
:::

Tính chất bản đồ đúng vì $\mathbf{x}$ là hợp của tọa độ cực của mặt phẳng, một vi phôi từ tập này lên hình cầu $B_\varepsilon(\mathbf{0})$ bỏ đi một bán kính, với vi phôi $\exp_{\mathbf{p}}$. Các đường $\rho$ là các đường trắc địa xuyên tâm có tốc độ đơn vị, và các đường $\theta$ là các đường tròn trắc địa. Bản thân điểm $\mathbf{p}$ không nằm trong ảnh, vì tọa độ cực của mặt phẳng không dùng được tại $\mathbf{0}$.

Định lý tiếp theo là **bổ đề Gauss**. Nó nói rằng các đường trắc địa xuyên tâm cắt các đường tròn trắc địa theo góc vuông. @fig:geo-gauss-lemma cho thấy điều này trên một mặt yên ngựa, nơi các đường tròn không tròn trong không gian.

::: theorem thm:geo-gauss-lemma (Bổ đề Gauss)
Trong tọa độ cực trắc địa $E = 1$ và $F = 0$, nên dạng cơ bản thứ nhất là
$$ ds^2 = d\rho^2 + G(\rho, \theta)\,d\theta^2 . $$ {#eq:geo-polar-metric}
:::

::: proof
Với $\theta$ cố định, đường cong $\rho \mapsto \mathbf{x}(\rho, \theta)$ là đường trắc địa với vận tốc ban đầu đơn vị $\cos\theta\,\mathbf{e}_1 + \sin\theta\,\mathbf{e}_2$. Vậy $E = \langle \mathbf{x}_\rho, \mathbf{x}_\rho \rangle = 1$, và $\mathbf{x}_{\rho\rho}$ vuông góc với $S$. Khi đó
$$ F_\rho = \langle \mathbf{x}_{\rho\rho}, \mathbf{x}_\theta \rangle + \langle \mathbf{x}_\rho, \mathbf{x}_{\theta\rho} \rangle = 0 + \tfrac12\,\frac{\partial}{\partial\theta}\langle \mathbf{x}_\rho, \mathbf{x}_\rho \rangle = \tfrac12\,E_\theta = 0 . $$
Vậy $F$ không phụ thuộc vào $\rho$. Bây giờ cho $\rho \to 0$ với $\theta$ cố định. Theo quy tắc dây chuyền, $\mathbf{x}_\theta = d(\exp_{\mathbf{p}})_{\mathbf{w}}\big(\rho(-\sin\theta\,\mathbf{e}_1 + \cos\theta\,\mathbf{e}_2)\big)$ với $\mathbf{w} = \rho\cos\theta\,\mathbf{e}_1 + \rho\sin\theta\,\mathbf{e}_2$. Vi phân liên tục theo $\mathbf{w}$, nên nó bị chặn gần $\mathbf{0}$, và $\mathbf{x}_\theta \to \mathbf{0}$. Vì $\lVert \mathbf{x}_\rho \rVert = 1$, ta được $F = \langle \mathbf{x}_\rho, \mathbf{x}_\theta \rangle \to 0$. Một hàm chỉ của $\theta$ có giới hạn $0$ thì bằng $0$.
:::

Trên một mặt trừu tượng cùng chứng minh đó dùng được với đạo hàm hiệp biến, nhờ @eq:geo-covariant-rules và tính đối xứng $\Gamma^k_{ij} = \Gamma^k_{ji}$.

::: figure fig:geo-gauss-lemma {fig=g3-geo-gauss-lemma width=0.75}
Tọa độ cực trắc địa trên mặt yên ngựa $z = 0.4(x^2 - y^2)$ quanh gốc tọa độ: mười sáu đường trắc địa xuyên tâm độ dài $1.5$, và các đường tròn trắc địa bán kính $0.5$, $1.0$ và $1.5$. Chúng cắt nhau theo góc vuông, như @thm:geo-gauss-lemma khẳng định, mặc dù các đường tròn lên xuống trong không gian. Máy tính đã tìm các đường trắc địa bằng @alg:geo-integrate và kiểm tra các góc vuông với sai số $10^{-6}$.
:::

Hàm $G$ chứa mọi thông tin về mặt gần $\mathbf{p}$. Đường tròn trắc địa bán kính $r$ có độ dài
$$ C(r) = \int_0^{2\pi} \sqrt{G(r, \theta)}\,d\theta , $$ {#eq:geo-circle-length}
và @sec:geo-polar-curvature chỉ ra rằng $\sqrt{G}$ thỏa mãn một phương trình vi phân theo $\rho$ với độ cong Gauss làm hệ số. Trên mặt cầu quanh cực bắc, $\rho$ là khoảng cách $\pi/2 - v$ từ cực dọc theo một kinh tuyến và $\theta$ là kinh độ, nên $\sqrt{G} = \sin\rho$ và $C(r) = 2\pi\sin r$.

::: check chk:geo-exponential
1. $\exp_{\mathbf{p}}$ của mặt phẳng là gì, và tọa độ cực trắc địa là gì?
2. Trên mặt cầu đơn vị, tìm $\exp_{\mathbf{p}}(\mathbf{w})$ với $\mathbf{p} = (0, 0, 1)$ và $\mathbf{w} = (\pi/2, 0, 0)$, và với $\mathbf{w} = (2\pi, 0, 0)$.
3. Trên mặt trụ, điểm $\mathbf{p}$ và một điểm $\mathbf{q}$ ở phía đối diện cùng độ cao cách nhau $\pi$ dọc theo đường tròn. Có bao nhiêu đường trắc địa xuyên tâm từ $\mathbf{p}$ có độ dài $\pi$ đi đến $\mathbf{q}$?
:::
