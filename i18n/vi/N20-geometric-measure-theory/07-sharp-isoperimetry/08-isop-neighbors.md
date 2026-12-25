---
title: "Các định lý lân cận"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/08-isop-neighbors.md
source_hash: "e203326b"
translator: agent
reviewed_by: ""
---

Trong mục này, hình cầu được thay bằng một hình khác, bằng một tập gần như là một hình cầu, và bằng nhiều miền cùng một lúc.

## Một chu vi phụ thuộc vào hướng

Một tinh thể lớn lên với các mặt ngoài bằng phẳng. Bề mặt của nó có một năng lượng trên mỗi đơn vị diện tích, phụ thuộc vào hướng của mặt. Cho $f$ là một hàm liên tục dương trên mặt cầu đơn vị $S^{n-1}$. Với một tập có $P(E) < \infty$, đặt
$$ P_f(E) = \int_{\partial^*E} f(\nu_E) \, d\mathcal{H}^{n-1} , $$ {#eq:isop-weighted}
và đặt $P_f(E) = \infty$ nếu $P(E) = \infty$. **Hình Wulff** của $f$ là
$$ W = \{ x \in \mathbb{R}^n : x \cdot \nu < f(\nu) \ \text{ với mọi } \nu \in S^{n-1} \} . $$ {#eq:isop-wulff-shape}
Nó chứa $0$, và nó lồi và bị chặn. Nó mở, vì giá trị nhỏ nhất của $f(\nu) - x \cdot \nu$ trên mặt cầu là dương với $x \in W$. Với $f = 1$, ta được hình cầu đơn vị và chu vi.

::: theorem thm:isop-wulff (Bất đẳng thức Wulff)
Cho $E \subset \mathbb{R}^n$ đo được với $|E| < \infty$. Khi đó
$$ P_f(E) \ge n \, |W|^{1/n} \, |E|^{(n-1)/n} , $$ {#eq:isop-wulff}
với dấu bằng khi $E = a + rW$, trong đó $a \in \mathbb{R}^n$ và $r > 0$.
:::

::: proof
*Bất đẳng thức.* Cho $P(E) < \infty$ và $h = h_W$. Đây là một cận trên đúng của các hàm tuyến tính, $h \le f$ trên mặt cầu, và $0 \le h(y) \le C|y|$. Đặt $v = 1_E * \rho_\varepsilon$. Theo @eq:fper-structure, ta có $-\nabla v(x) = \int_{\partial^*E} \rho_\varepsilon(x - y) \, \nu_E(y) \, d\mathcal{H}^{n-1}(y)$. Một hàm tuyến tính đi được vào trong dấu tích phân, nên
$$ h(-\nabla v(x)) \le \int_{\partial^*E} \rho_\varepsilon(x - y) \, h(\nu_E(y)) \, d\mathcal{H}^{n-1}(y) , \qquad \int h(-\nabla v) \, dx \le \int_{\partial^*E} h(\nu_E) \, d\mathcal{H}^{n-1} \le P_f(E) . $$ {#eq:isop-wulff-mollified}
Cho $\chi \in C_c^1(\mathbb{R}^n)$ với $0 \le \chi \le 1$, $\chi = 1$ trên $B(0, R)$ và $|\nabla \chi| \le \frac2R$. Khi đó $h(-\nabla (\chi v)) \le h(-\nabla v) + \frac{2C}{R} v$. Ta đặt $u = \chi v$ và $K = W$ vào @prop:isop-functions và được
$$ n |W|^{1/n} \, \lVert \chi v \rVert_{n/(n-1)} \le P_f(E) + \tfrac{2C}{R} |E| . $$
Cho $R \to \infty$, rồi cho $\varepsilon \to 0$ cùng với bổ đề Fatou.

*Dấu bằng.* Các phép tịnh tiến bảo toàn $P_f$, và $P_f(rW) = r^{n-1} P_f(W)$. Vậy cho $E = W$. Chu vi của $W$ hữu hạn theo @exr:fper-convex. Cho $x \in \partial^*W$. Khi đó $x \in \partial W$, nên $x \cdot \nu \le f(\nu)$ với mọi $\nu$. Vì $x \notin W$, có một $\nu_0$ với $x \cdot \nu_0 = f(\nu_0)$. Vậy $W$ nằm trong nửa không gian $\{ y : y \cdot \nu_0 < x \cdot \nu_0 \}$. Theo @thm:fper-degiorgi, các ảnh phóng to của $W$ tại $x$ hội tụ đến một nửa không gian có pháp tuyến ngoài $\nu_W(x)$. Nửa không gian này nằm trong $\{ y : y \cdot \nu_0 \le 0 \}$, nên $\nu_W(x) = \nu_0$. Do đó $x \cdot \nu_W(x) = f(\nu_W(x))$ trên $\partial^*W$. Công thức Gauss-Green với $X(x) = x$ cho $n |W| = P_f(W)$, và đó là @eq:isop-wulff với dấu bằng.
:::

::: example ex:isop-wulff (Một tinh thể hình vuông)
Cho $n = 2$ và $f(\nu) = |\nu_1| + |\nu_2|$. Điều kiện $x \cdot \nu < |\nu_1| + |\nu_2|$ với mọi $\nu$ có nghĩa là $|x_1| < 1$ và $|x_2| < 1$. Vậy $W = (-1, 1)^2$, mỗi cạnh trong bốn cạnh của nó có $f = 1$, và $P_f(W) = 8$. Hình tròn có cùng diện tích $4$ có bán kính $r = \frac{2}{\sqrt\pi}$ và
$$ P_f = r \int_0^{2\pi} \big( |\cos \theta| + |\sin \theta| \big) \, d\theta = 8r = \frac{16}{\sqrt\pi} = 9.027 . $$
Với trọng số này, hình vuông tốt hơn hình tròn.
:::

@fig:isop-wulff cho thấy trọng số này và hai trọng số khác cùng với các hình của chúng.

::: figure fig:isop-wulff {fig=n20-isop-wulff width=0.95}
Ba trọng số và các hình Wulff của chúng. Đường cong ngoài cách tâm một khoảng $f(\nu)$ theo hướng $\nu$. (a) $f = |\nu_1| + |\nu_2|$. (b) $f = \max(|\nu_1|, |\nu_2|)$. (c) $f = 1 + 0.3 \cos 4\theta$.
:::

Trong (c), bốn đỉnh của $W$ không chạm vào đường cong ngoài theo các hướng có $f$ lớn. Một mặt có pháp tuyến như vậy tốn kém đến mức tinh thể không có mặt đó.

## Gần như một hình cầu

Cho $0 < |E| < \infty$. Giả sử $P(E)$ chỉ lớn hơn một chút so với chu vi của một hình cầu $B$ có cùng thể tích. Tập $E$ có gần một hình cầu không? Ta đo bằng
$$ \delta(E) = \frac{P(E)}{P(B)} - 1 , \qquad \alpha(E) = \inf_{x \in \mathbb{R}^n} \frac{|E \Delta (x + B)|}{|B|} . $$ {#eq:isop-deficit}
Fusco, Maggi và Pratelli chứng minh rằng có một hằng số $C(n)$ với
$$ \alpha(E)^2 \le C(n) \, \delta(E) \qquad \text{với mọi tập đo được } E \text{ thỏa mãn } 0 < |E| < \infty $$ {#eq:isop-quantitative}
[@fuscomaggipratelli2008]. Một chứng minh thứ hai thay ánh xạ Knothe bằng ánh xạ Brenier của vận tải tối ưu, và nó cũng dùng được cho $P_f$ [@figallimaggipratelli2010]. Số mũ $2$ là tốt nhất. Các hình elip có các bán trục $e^s$ và $e^{-s}$ cho thấy lý do: $\delta \approx \frac34 s^2$ với $s$ nhỏ, và phần khác với hình tròn đơn vị có diện tích $\approx 4s$. @exr:isop-fuglede chứng minh một ước lượng có dạng này cho các tập phẳng ở gần hình tròn, theo Fuglede [@fuglede1989].

## Nhiều miền

Hai bong bóng xà phòng gặp nhau thì có chung một vách. Điều này tốn ít diện tích hơn hai mặt cầu riêng rẽ. *Bong bóng kép chuẩn* có ba mảnh cầu, hoặc ba cung tròn trong mặt phẳng. Chúng gặp nhau theo các góc $120°$, xem @exr:isop-double-bubble. Nếu $r_1 \le r_2$ là các bán kính của các mảnh ngoài và $r_3$ là bán kính của vách thì
$$ \frac{1}{r_1} = \frac{1}{r_2} + \frac{1}{r_3} , $$ {#eq:isop-bubble-radii}
với $r_3 = \infty$ nếu vách phẳng. @fig:isop-bubble cho thấy hai trong số chúng.

::: figure fig:isop-bubble {fig=n20-isop-bubble width=0.8}
Các bong bóng kép chuẩn trong mặt phẳng. (a) Hai diện tích bằng nhau: vách là một đoạn thẳng. (b) Miền bên trái có diện tích gấp bốn lần miền bên phải. Vách cong vào trong miền lớn hơn. Trong cả hai hình, mọi góc tại hai đỉnh là $120°$.
:::

- Hutchings, Morgan, Ritoré và Ros chứng minh một kết quả cho $\mathbb{R}^3$. Ở đó, bong bóng kép chuẩn là cách có diện tích nhỏ nhất để bao quanh hai thể tích cho trước và giữ chúng tách rời nhau [@hutchings2002].
- Milman và Neeman xét $\mathbb{R}^n$ và mặt cầu $S^n$. Họ chứng minh rằng các bong bóng chuẩn là tốt nhất cho hai miền nếu $n \ge 2$, cho ba miền nếu $n \ge 3$, và cho bốn miền nếu $n \ge 4$ [@milmanneeman2025]. Các thể tích là tùy ý.
- Với vô hạn miền có diện tích bằng nhau trong mặt phẳng, các hình lục giác đều là tốt nhất. Hales chứng minh giả thuyết tổ ong này. Cho một phân hoạch của mặt phẳng thành các miền có diện tích bằng nhau. Khi đó, tính trung bình, chu vi của nó ít nhất bằng chu vi của phân hoạch lục giác [@hales2001].

::: check chk:isop-neighbors
1. Hình Wulff của trọng số hằng $f = 2$ là gì, và $P_f(W)$ bằng bao nhiêu khi $n = 2$?
2. Trong chứng minh của @thm:isop-wulff, việc $W$ lồi được dùng ở đâu?
3. Hai miền có diện tích bằng nhau trong mặt phẳng tạo thành một bong bóng kép chuẩn. Đẳng thức @eq:isop-bubble-radii nói gì về vách?
:::
