---
title: "Đường trắc địa của phép ngập"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/08-rgeo-submersions.md
source_hash: "12c621c9"
translator: agent
reviewed_by: ""
---

Cho $\pi \colon M \to B$ là một phép ngập Riemann (@def:rmet-submersion). Một vectơ của $M$ là ngang nếu nó vuông góc với thớ. Với $v$ ngang ta có $|d\pi v| = |v|$, với mọi $v$ ta có $|d\pi v| \le |v|$, và do đó $d(\pi(p), \pi(q)) \le d(p, q)$.

::: proposition prop:rgeo-horizontal (Các đường trắc địa ngang)
Cho $\gamma \colon I \to M$ là một đường trắc địa với $\gamma'(t_0)$ ngang tại một $t_0 \in I$. Khi đó $\gamma'(t)$ ngang với mọi $t \in I$, và $\pi \circ \gamma$ là một đường trắc địa của $B$ có cùng tốc độ.
:::

::: proof
Trước hết ta chứng minh điều này gần $t_0 = 0$. Đặt $p = \gamma(0)$ và $v = \gamma'(0)$. Nếu $v = 0$, không có gì phải chứng minh. Gọi $\alpha$ là đường trắc địa của $B$ với $\alpha'(0) = d\pi_p v \ne 0$. Với $|t|$ nhỏ, đường cong $\alpha$ là một phép nhúng, và $\alpha'$ mở rộng được thành một trường trơn $Y$ trên một tập mở của $B$. Nâng ngang $\bar{Y}$ là một trường trơn trên $M$. Gọi $\bar{\alpha}$ là đường cong tích phân của nó với $\bar{\alpha}(0) = p$. Khi đó $\bar{\alpha}'$ ngang, $\bar{\alpha}'(0) = v$, và $\pi \circ \bar{\alpha}$ là đường cong tích phân của $Y$ từ $\pi(p)$, tức là $\alpha$.

Theo @cor:rgeo-shortest-is-geodesic, $\alpha$ là ngắn nhất giữa $\alpha(t_1)$ và $\alpha(t_2)$ với $t_1 < t_2$ gần $0$. Vậy
$$ L\big(\bar{\alpha}|_{[t_1, t_2]}\big) = L\big(\alpha|_{[t_1, t_2]}\big) = d\big(\alpha(t_1), \alpha(t_2)\big) \le d\big(\bar{\alpha}(t_1), \bar{\alpha}(t_2)\big) . $$ {#eq:rgeo-lift}
Do đó $\bar{\alpha}$ là một đường cong ngắn nhất ở đó. Nó có tốc độ không đổi, nên nó là một đường trắc địa theo chính hệ quả đó. Nó có cùng điều kiện đầu với $\gamma$. Vậy $\gamma = \bar{\alpha}$ gần $0$, và khẳng định đúng gần $0$.

Tập mọi $t \in I$ mà $\gamma'(t)$ ngang là đóng trong $I$. Theo phần thứ nhất, nó cũng mở, và nó chứa $t_0$. Vậy nó là toàn bộ $I$. Lại theo phần thứ nhất, $\pi \circ \gamma$ là một đường trắc địa gần mỗi $t \in I$.
:::

Vậy các đường trắc địa của $B$ đến từ các đường trắc địa ngang của $M$: bắt đầu với một nâng ngang của vận tốc, rồi chiếu xuống. Một đường trắc địa không ngang của $M$ có thể có ảnh không phải là đường trắc địa. Qua ánh xạ Hopf, các đường tròn lớn của $S^3$ biến thành các điểm, thành các đường tròn lớn và cũng thành các đường tròn nhỏ hơn. @fig:rgeo-horizontal cho thấy một đường ngang.

::: example ex:rgeo-cpn (Đường trắc địa của $\mathbb{CP}^n$)
Cho $\pi \colon S^{2n+1} \to \mathbb{CP}^n$ là thương theo nhóm các số phức đơn vị, $\pi(z) = [z]$, với mêtric Fubini-Study (@def:rmet-fubini-study). Thớ qua $z$ có vectơ tiếp xúc $iz$. Vậy một vectơ $w$ tại $z$ là ngang nếu tích Hermite $\langle z, w \rangle_{\mathbb{C}}$ bằng $0$. Theo @prop:rgeo-horizontal, các đường trắc địa có tốc độ đơn vị là
$$ \gamma(t) = [\cos t \, z + \sin t \, w] , \qquad |z| = |w| = 1 , \quad \langle z, w \rangle_{\mathbb{C}} = 0 . $$ {#eq:rgeo-cpn}
Ta có $\gamma(t + \pi) = \gamma(t)$, vì điểm của mặt cầu chỉ đổi dấu. Với $0 < t < \pi$ ta có $\sin t \ne 0$, nên $\gamma(t) \ne [z]$. Vậy mọi đường trắc địa của $\mathbb{CP}^n$ đều đóng, với độ dài $\pi$.

Với $n = 1$, $\mathbb{CP}^1$ là mặt cầu bán kính $\frac12$, và các đường tròn lớn của nó có độ dài $2\pi \cdot \frac12 = \pi$.

*Bán kính đơn ánh là $\frac{\pi}{2}$.* Giả sử $w$ và $w'$ ngang tại $z$ với $|w|, |w'| < \frac{\pi}{2}$, và $\exp_{[z]}$ biến cả hai thành cùng một điểm $[\zeta]$. Số $\langle z, \zeta \rangle_{\mathbb{C}}$ khác $0$. Vậy có đúng một vectơ đơn vị $\zeta$ trên đường thẳng này với $\langle z, \zeta \rangle_{\mathbb{C}} > 0$. Từ nó ta tìm lại được $|w| = \arccos \langle z, \zeta \rangle_{\mathbb{C}}$ và hướng của $w$, tức là hướng của $\zeta - \cos|w| \, z$. Vậy $w = w'$. Ánh xạ ngược trơn, vì $\zeta$ phụ thuộc trơn vào điểm và $\zeta \mapsto w$ là một ánh xạ ngược của $\exp_z$ trên mặt cầu. Với $|w| = \frac{\pi}{2}$, các vectơ $w$ và $-w$ cho cùng một điểm $[w]$.
:::

::: figure fig:rgeo-horizontal {fig=g8-rgeo-horizontal width=1.0}
Một đường trắc địa ngang của $S^3$. (a) Trong $\mathbb{R}^3$ qua phép chiếu nổi: đường tròn lớn ngang $\cos t \, z + \sin t \, w$ (nét đậm, nét đứt ở nơi mặt xuyến che nó) và các phần nhìn thấy được của tám thớ. Nó gặp mỗi thớ này theo góc vuông, và gặp hai lần. Các chấm là các điểm nhìn thấy được của nó tại $t = \frac{k\pi}{8}$. (b) Ảnh của nó trên mặt cầu bán kính $\frac12$ là một đường tròn lớn, và nó phủ đường tròn này hai lần.
:::

::: check chk:rgeo-submersions
1. Cho $M = B \times F$ là một tích với phép chiếu lên $B$. Những đường trắc địa nào là ngang?
2. Đường trắc địa @eq:rgeo-cpn có một nâng độ dài $2\pi$ khép kín trong $S^{2n+1}$. Vì sao điều này không mâu thuẫn với độ dài $\pi$?
3. Tìm khoảng cách lớn nhất giữa hai điểm của $\mathbb{CP}^n$, biết rằng mỗi hai điểm được nối bởi một đường trắc địa ngắn nhất.
:::
