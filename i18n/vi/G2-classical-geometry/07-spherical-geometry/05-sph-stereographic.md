---
title: Phép chiếu nổi
source: content/G2-classical-geometry/07-spherical-geometry/05-sph-stereographic.md
source_hash: "8699b0f0"
translator: agent
reviewed_by: ""
---

Phép chiếu nổi biến mặt cầu thành mặt phẳng. Nó giữ nguyên góc và biến đường tròn thành đường tròn. Ta đồng nhất mặt phẳng $x_3 = 0$ của $\mathbb{R}^3$ với $\mathbb{R}^2$, và ta viết $N = (0, 0, 1)$ cho cực bắc.

::: definition def:sph-stereographic (Phép chiếu nổi)
**Phép chiếu nổi** của mặt cầu từ $N$ là ánh xạ $s : S^2 \setminus \{ N \} \to \mathbb{R}^2$ biến $x$ thành điểm mà đường thẳng đi qua $N$ và $x$ gặp mặt phẳng $x_3 = 0$:
$$s(x) = \frac{(x_1, x_2)}{1 - x_3}.$$
:::

::: lean def:sph-stereographic
:::

Điểm $N + t(x - N)$ của đường thẳng có tọa độ thứ ba bằng $0$ khi $t = 1/(1 - x_3)$, và điều này cho công thức. Đặt $r^2 = u^2 + v^2$. Ánh xạ ngược là
$$s^{-1}(u, v) = \frac{(2u, \, 2v, \, r^2 - 1)}{r^2 + 1}.$$
Để kiểm tra điều này, lưu ý rằng vectơ ở vế phải có độ dài $1$, vì $4r^2 + (r^2 - 1)^2 = (r^2 + 1)^2$. Tọa độ thứ ba của nó cho $1 - x_3 = 2/(r^2 + 1)$, nên $s$ biến nó thành $(u, v)$. Vậy $s$ là một song ánh từ $S^2 \setminus \{ N \}$ lên mặt phẳng. Nó giữ cố định xích đạo và biến nửa mặt cầu nam vào đĩa đơn vị. @fig:sph-stereographic minh họa ánh xạ này.

::: figure fig:sph-stereographic {fig=g2-sph-stereographic width=1}
(a) Một lát cắt đi qua $N$: đường thẳng từ $N$ đi qua $x$ gặp mặt phẳng $x_3 = 0$ tại $s(x)$. (b) Đường tròn $C_1$ đi qua $N$ được biến thành một đường thẳng, và đường tròn $C_2$ được biến thành một đường tròn. Chương trình vẽ hình kiểm tra cả hai ảnh.
:::

## Đường tròn thành đường tròn

Một đường tròn trên mặt cầu là giao của $S^2$ với một mặt phẳng $\alpha x_1 + \beta x_2 + \gamma x_3 = h$, trong đó $\alpha^2 + \beta^2 + \gamma^2 = 1$ và $|h| < 1$. Nó là một đường tròn lớn khi $h = 0$. Nó đi qua $N$ đúng khi $\gamma = h$.

::: theorem thm:sph-stereographic-circles (Phép chiếu nổi và đường tròn) {lean="none: Mathlib có phép chiếu nổi, nhưng không có tác động của nó lên đường tròn"}
Cho $C$ là đường tròn của $S^2$ nằm trong mặt phẳng $\alpha x_1 + \beta x_2 + \gamma x_3 = h$, như trên.

1. Nếu $C$ đi qua $N$, thì $s$ biến $C \setminus \{ N \}$ lên đường thẳng $\alpha u + \beta v = h$.
2. Nếu $C$ không đi qua $N$, thì $s$ biến $C$ lên đường tròn có tâm $(\alpha, \beta)/(h - \gamma)$ và bán kính $\sqrt{1 - h^2} / |\gamma - h|$.
:::

::: proof
Một điểm $(u, v)$ của mặt phẳng là ảnh của một điểm của $C$ đúng khi $s^{-1}(u, v)$ thỏa phương trình của mặt phẳng. Nhân phương trình đó với $r^2 + 1$:
$$2\alpha u + 2\beta v + \gamma (r^2 - 1) = h (r^2 + 1), \quad \text{tức là} \quad (\gamma - h) r^2 + 2\alpha u + 2\beta v - (\gamma + h) = 0.$$
(1) Nếu $\gamma = h$, phương trình là $\alpha u + \beta v = h$. Nó là một đường thẳng, vì $\alpha^2 + \beta^2 = 1 - h^2 > 0$.

(2) Nếu $\gamma \ne h$, chia cho $\gamma - h$ và đưa về tổng bình phương:
$$\Bigl( u + \frac{\alpha}{\gamma - h} \Bigr)^2 + \Bigl( v + \frac{\beta}{\gamma - h} \Bigr)^2 = \frac{(\gamma + h)(\gamma - h) + \alpha^2 + \beta^2}{(\gamma - h)^2} = \frac{1 - h^2}{(\gamma - h)^2}.$$
Vế phải dương, nên đây là đường tròn đã nêu.
:::

Ảnh của một đường tròn lớn là một đường thẳng đi qua $0$ hoặc một đường tròn gặp đường tròn đơn vị tại hai điểm đối nhau (@exr:sph-stereo-angles). Các bước của chứng minh có thể đảo ngược, nên mỗi đường thẳng và mỗi đường tròn của mặt phẳng là ảnh của một đường tròn của mặt cầu.

## Góc được giữ nguyên

Góc giữa hai đường cong tại một điểm chung là góc giữa các vectơ tiếp xúc của chúng. Một ánh xạ là bảo giác khi nó giữ nguyên các góc này.

::: theorem thm:sph-stereographic-conformal (Phép chiếu nổi giữ nguyên góc) {lean="none: Mathlib có phép chiếu nổi, nhưng không có sự kiện rằng nó giữ nguyên góc"}
Nếu hai đường cong trên $S^2 \setminus \{ N \}$ gặp nhau dưới góc $\theta$, thì ảnh của chúng qua $s$ gặp nhau dưới góc $\theta$.
:::

::: proof
Chỉ cần chứng minh cùng khẳng định đó cho $F = s^{-1}$, vì khi đó nó đúng cho các đường cong $s \circ \gamma$. Đặt $D = r^2 + 1$. Lấy đạo hàm công thức của $F$ ta được
$$\frac{\partial F}{\partial u} = \frac{2}{D^2} \bigl( 1 + v^2 - u^2, \, -2uv, \, 2u \bigr), \qquad \frac{\partial F}{\partial v} = \frac{2}{D^2} \bigl( -2uv, \, 1 + u^2 - v^2, \, 2v \bigr).$$
Với $p = 1 + v^2$ và $q = u^2$, bình phương độ dài của vectơ thứ nhất khi bỏ thừa số của nó là $(p - q)^2 + 4u^2 v^2 + 4u^2 = (p - q)^2 + 4pq = (p + q)^2 = D^2$. Vậy cả hai vectơ đều có độ dài $2/D$. Tích trong của chúng là
$$\frac{4}{D^4} \bigl( -2uv(1 + v^2 - u^2) - 2uv(1 + u^2 - v^2) + 4uv \bigr) = 0.$$
Vậy đạo hàm của $F$ tại $(u, v)$ bằng $2/D$ nhân với một ánh xạ tuyến tính giữ nguyên độ dài và góc. Theo quy tắc dây chuyền, ánh xạ này biến các vectơ tiếp xúc của hai đường cong tại một điểm chung thành các vectơ tiếp xúc của ảnh của chúng, nên góc không đổi.
:::

Thừa số $2/(r^2 + 1)$ bằng $1$ trên đường tròn đơn vị và dần tới $0$ ở xa, nên phép chiếu không giữ nguyên độ dài.

## Ánh xạ xuyên tâm đối trong mặt phẳng

Viết các điểm của mặt phẳng dưới dạng số phức $z = u + iv$, để $s(x) = (x_1 + i x_2)/(1 - x_3)$. Khi đó $|s(x)|^2 = (1 - x_3^2)/(1 - x_3)^2 = (1 + x_3)/(1 - x_3)$, và một phép tính ngắn cho
$$s(-x) = -\frac{x_1 + i x_2}{1 + x_3} = -\frac{1}{\overline{s(x)}}.$$
Tương tự, phép đối xứng qua xích đạo, $(x_1, x_2, x_3) \mapsto (x_1, x_2, -x_3)$, trở thành ánh xạ $z \mapsto 1/\bar{z}$, phép nghịch đảo qua đường tròn đơn vị. Chương 11 dùng những ánh xạ như vậy làm các chuyển động của mặt phẳng hyperbolic.

::: check chk:sph-stereographic
1. Tính $s(1, 0, 0)$, $s(0, 0, -1)$ và $s(0, 3/5, 4/5)$.
2. Ảnh của xích đạo là gì? Của một kinh tuyến là gì?
3. Tính $s^{-1}(1, 1)$.
:::
