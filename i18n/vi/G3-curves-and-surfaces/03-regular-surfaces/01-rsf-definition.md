---
title: Mặt chính quy
source: content/G3-curves-and-surfaces/03-regular-surfaces/01-rsf-definition.md
source_hash: "0aefafa6"
translator: agent
reviewed_by: ""
---

Cuốn N2 làm việc với từng mảnh tham số hóa một. Mặt cầu không phải là một mảnh. Một ánh xạ từ một tập mở của mặt phẳng lên toàn bộ mặt cầu không phải là một phép đồng phôi, vì mặt cầu compact còn tập mở thì không. Vậy ta mô tả một mặt bằng nhiều mảnh, mỗi mảnh phủ một phần, và ta đòi hỏi các phần khớp với nhau. Mục này đưa ra định nghĩa và kiểm tra nó trên mặt cầu theo ba cách.

Trong suốt chương, [trơn]{.idx} nghĩa là thuộc lớp $C^\infty$. Phần lớn các kết quả đúng cho lớp $C^3$ với cùng chứng minh, và các chương sau cần nhiều nhất là đạo hàm cấp ba của một tham số hóa. Ta viết $\mathbf{x}$ cho một tham số hóa, như do Carmo, và $\mathbf{x}_u$, $\mathbf{x}_v$ cho các đạo hàm riêng của nó. Chữ $\mathbf{N}$ là pháp tuyến đơn vị của mặt. Trong chương này nó không liên quan gì đến pháp tuyến chính của một đường cong.

## Tập mở của một mặt

Cho $S \subseteq \mathbb{R}^3$. Một tập $A \subseteq S$ là [mở trong $S$]{.idx} khi $A = V \cap S$ với một [[open-set|tập mở]] $V$ của $\mathbb{R}^3$. Một ánh xạ $\mathbf{f} \colon A \to \mathbb{R}^k$ trên một tập $A \subseteq \mathbb{R}^3$ là liên tục tại $\mathbf{p} \in A$ khi với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $\lVert \mathbf{f}(\mathbf{q}) - \mathbf{f}(\mathbf{p}) \rVert < \varepsilon$ với mọi $\mathbf{q} \in A$ thỏa mãn $\lVert \mathbf{q} - \mathbf{p} \rVert < \delta$, như trong @def:continuous-rn. Chỉ các điểm của $A$ được tính. Một song ánh $\mathbf{f} \colon A \to B$ giữa các tập của các không gian Euclid là một [phép đồng phôi]{.idx} khi $\mathbf{f}$ và $\mathbf{f}^{-1}$ liên tục.

## Định nghĩa

::: definition def:rsf-regular-surface (Mặt chính quy)
Một tập $S \subseteq \mathbb{R}^3$ là một **mặt chính quy** khi với mỗi $\mathbf{p} \in S$ có một tập mở $V$ của $\mathbb{R}^3$ với $\mathbf{p} \in V$, một tập mở $U$ của $\mathbb{R}^2$ và một ánh xạ $\mathbf{x} \colon U \to V \cap S$ lên $V \cap S$ sao cho:

1. $\mathbf{x}$ trơn khi xem như một ánh xạ từ $U$ vào $\mathbb{R}^3$;
2. $\mathbf{x}$ là một phép đồng phôi từ $U$ lên $V \cap S$;
3. với mỗi $\mathbf{q} \in U$, vi phân $d\mathbf{x}_{\mathbf{q}} \colon \mathbb{R}^2 \to \mathbb{R}^3$ là một đối một.
:::

::: lean def:rsf-regular-surface
:::

::: definition def:rsf-parametrization (Tham số hóa và tọa độ)
Một ánh xạ $\mathbf{x}$ như trong @def:rsf-regular-surface là một **tham số hóa mặt** của $S$, còn gọi là một **bản đồ tọa độ**. Tập mở $\mathbf{x}(U) = V \cap S$ là một [lân cận tọa độ]{.idx}, và $(u, v) = \mathbf{x}^{-1}(\mathbf{p})$ là tọa độ của $\mathbf{p}$. Với $v_0$ cố định, đường cong $u \mapsto \mathbf{x}(u, v_0)$ là một [đường tọa độ]{.idx}, và $v \mapsto \mathbf{x}(u_0, v)$ cũng vậy.
:::

::: lean def:rsf-parametrization
:::

@fig:rsf-opening cho thấy một lân cận tọa độ trên mặt xuyến. Ma trận của $d\mathbf{x}_{\mathbf{q}}$ là [[jacobian-matrix|ma trận Jacobi]] cỡ $3 \times 2$ với các cột $\mathbf{x}_u$ và $\mathbf{x}_v$. Nó là một đối một đúng khi các cột độc lập tuyến tính, tức là khi $\mathbf{x}_u \times \mathbf{x}_v \ne \mathbf{0}$. Vậy điều kiện 3 nói rằng $\mathbf{x}$ là một [[regular-surface-patch|mảnh mặt chính quy]] theo nghĩa của cuốn N2, với pháp vectơ $\mathbf{x}_u \times \mathbf{x}_v$ của @def:normal-vector không bao giờ bằng $\mathbf{0}$.

Mỗi điều kiện có một nhiệm vụ. Điều kiện 1 cho phép ta làm giải tích trên $S$. Điều kiện 3 cho mỗi điểm một mặt phẳng tiếp xúc, sinh bởi $\mathbf{x}_u$ và $\mathbf{x}_v$. Điều kiện 2 khó thấy hơn. Nó làm $\mathbf{x}$ là một đối một, và nó cấm một mảnh quay trở lại gần chính nó. Ánh xạ $(\sin 2u, \sin u, v)$ trên $(0, 2\pi) \times \mathbb{R}$ trơn, một đối một và chính quy, và ảnh của nó là một mặt trụ dựng trên một đường hình số tám. Nghịch đảo của nó không liên tục tại các điểm $(0, 0, v)$, ứng với $u = \pi$, vì các điểm của ảnh gần chúng cũng có $u$ gần $0$ hoặc gần $2\pi$. Trong @sec:rsf-change-of-parameters, điều kiện 2 làm cho phép chuyển từ bản đồ này sang bản đồ khác là trơn.

Điều kiện 2 cần một phép kiểm tra. Bổ đề tiếp theo cho phép kiểm tra mà ta dùng thường xuyên nhất.

::: lemma lem:rsf-continuous-inverse (Nghịch đảo liên tục từ một ánh xạ liên tục)
Cho $U \subseteq \mathbb{R}^2$ mở và cho $\mathbf{x} \colon U \to \mathbb{R}^3$ liên tục và một đối một. Giả sử có một tập mở $W$ của $\mathbb{R}^3$ với $\mathbf{x}(U) \subseteq W$ và một ánh xạ liên tục $\mathbf{g} \colon W \to \mathbb{R}^2$ với $\mathbf{g}(\mathbf{x}(\mathbf{q})) = \mathbf{q}$ với mọi $\mathbf{q} \in U$. Khi đó $\mathbf{x}^{-1} \colon \mathbf{x}(U) \to U$ liên tục.
:::

::: proof
Với $\mathbf{p} \in \mathbf{x}(U)$ ta có $\mathbf{x}^{-1}(\mathbf{p}) = \mathbf{g}(\mathbf{p})$. Vậy $\mathbf{x}^{-1}$ là thu hẹp của $\mathbf{g}$ lên $\mathbf{x}(U)$, và thu hẹp của một ánh xạ liên tục là liên tục.
:::

::: lean lem:rsf-continuous-inverse
:::

## Mặt cầu qua các đồ thị

Cho $S^2 = \{ (x, y, z) : x^2 + y^2 + z^2 = 1 \}$ là mặt cầu đơn vị, và cho $D = \{ (u, v) : u^2 + v^2 < 1 \}$ là hình tròn đơn vị mở. Xét
$$ \mathbf{x}_1(u, v) = \big( u, v, \sqrt{1 - u^2 - v^2} \big) , \qquad (u, v) \in D . $$ {#eq:rsf-hemisphere}
Ảnh của nó là nửa mặt cầu trên mở $\{ z > 0 \} \cap S^2$, và $\{ z > 0 \}$ mở trong $\mathbb{R}^3$. Căn bậc hai trơn nơi $1 - u^2 - v^2 > 0$, nên điều kiện 1 thỏa mãn. Ánh xạ $\mathbf{g}(x, y, z) = (x, y)$ liên tục trên $W = \{ z > 0 \}$ và đảo ngược $\mathbf{x}_1$, nên điều kiện 2 thỏa mãn theo @lem:rsf-continuous-inverse. Các đạo hàm riêng $\mathbf{x}_u = (1, 0, *)$ và $\mathbf{x}_v = (0, 1, *)$ độc lập, nên điều kiện 3 thỏa mãn.

Tương tự, nửa mặt cầu dưới $z < 0$ là ảnh của $(u, v, -\sqrt{1 - u^2 - v^2})$, và các nửa mặt cầu $x > 0$, $x < 0$, $y > 0$, $y < 0$ là các đồ thị trên hai mặt phẳng tọa độ còn lại. Một điểm của $S^2$ có một tọa độ khác $0$, nên nó nằm trong một trong sáu nửa mặt cầu. Vậy $S^2$ là một mặt chính quy, được phủ bởi sáu bản đồ (@fig:rsf-sphere-charts).

::: figure fig:rsf-sphere-charts {fig=g3-rsf-sphere-charts width=1.0}
Ba trong sáu nửa mặt cầu phủ mặt cầu đơn vị, mỗi nửa là đồ thị của một hàm trên hình tròn đơn vị mở trong một mặt phẳng tọa độ: $z > 0$, $x > 0$ và $y > 0$. Ba nửa còn lại là ảnh gương của chúng.
:::

## Tọa độ cầu

Các nhà địa lý dùng vĩ độ và kinh độ. Đặt
$$ \mathbf{x}(\theta, \varphi) = (\cos\varphi\cos\theta, \ \cos\varphi\sin\theta, \ \sin\varphi) , \qquad U = \{ 0 < \theta < 2\pi, \ -\pi/2 < \varphi < \pi/2 \} , $$ {#eq:rsf-spherical}
với kinh độ $\theta$ và vĩ độ $\varphi$. Khi đó $\mathbf{x}_\theta \times \mathbf{x}_\varphi = \cos\varphi\,\mathbf{x}$, có độ dài $\cos\varphi > 0$ trên $U$. Ảnh là mặt cầu bỏ đi nửa đường tròn đóng $C = \{ (x, 0, z) \in S^2 : x \ge 0 \}$, chạy từ cực bắc đến cực nam. Ảnh này mở trong $S^2$, vì $C$ đóng trong $\mathbb{R}^3$.

Nghịch đảo liên tục. Vĩ độ là $\varphi = \arcsin z$. Với kinh độ, một điểm nằm ngoài $C$ có $(x, y) = \rho(\cos\theta, \sin\theta)$ với $\rho > 0$, và $\theta \in (0, 2\pi)$ là góc có vết cắt dọc theo nửa trục $x$ dương:
$$ \theta = \pi + 2\arctan\frac{y}{x - \rho} , \qquad \rho = \sqrt{x^2 + y^2} . $$
Điểm $-(x, y)$ có góc $\theta - \pi \in (-\pi, \pi)$, và đây là công thức góc chia đôi cho nó. Mẫu số $x - \rho$ âm đúng khi nằm ngoài nửa mặt phẳng $\{ y = 0, \ x \ge 0 \}$, nên công thức liên tục trên tập mở của $\mathbb{R}^3$ nơi $x - \rho < 0$. Khi đó @lem:rsf-continuous-inverse áp dụng được. Một bản đồ thứ hai cùng dạng, với vết cắt ở phía bên kia, phủ $C$ bỏ đi hai cực, và một bản đồ nửa mặt cầu phủ hai cực. Hai cực là nơi mọi kinh tuyến gặp nhau, và không bản đồ nào thuộc dạng này chứa chúng, vì tại đó $\cos\varphi = 0$.

## Bản đồ chiếu nổi

Phép chiếu nổi từ cực bắc $\mathbf{n} = (0, 0, 1)$ đưa một điểm $\mathbf{p} = (x, y, z) \ne \mathbf{n}$ của $S^2$ tới điểm mà đường thẳng qua $\mathbf{n}$ và $\mathbf{p}$ gặp mặt phẳng $z = 0$ (@fig:rsf-stereographic). Đường thẳng là $\mathbf{n} + t(\mathbf{p} - \mathbf{n})$, và tọa độ thứ ba của nó bằng $0$ khi $t = 1/(1 - z)$. Vậy
$$ \pi_{\mathbf{n}}(x, y, z) = \Big( \frac{x}{1 - z}, \ \frac{y}{1 - z} \Big) . $$ {#eq:rsf-stereo}

::: proposition prop:rsf-stereographic (Bản đồ chiếu nổi) {lean="none: Lean chỉ chứng minh rằng ánh xạ là một song ánh từ mặt phẳng lên mặt cầu bỏ đi cực bắc, với phép chiếu là ánh xạ ngược, chứ không chứng minh rằng nó là một tham số hóa, cũng không chứng minh các công thức của x_u và x_v, hay bản đồ thứ hai và phép phủ"}
Ánh xạ
$$ \mathbf{x}(u, v) = \frac{1}{u^2 + v^2 + 1} \big( 2u, \ 2v, \ u^2 + v^2 - 1 \big) , \qquad (u, v) \in \mathbb{R}^2 , $$ {#eq:rsf-stereo-inverse}
là một tham số hóa của $S^2$ với ảnh $S^2 \setminus \{ \mathbf{n} \}$, và nghịch đảo của nó là $\pi_{\mathbf{n}}$. Với $r^2 = u^2 + v^2$, nó có
$$ \mathbf{x}_u \cdot \mathbf{x}_v = 0 , \qquad \lVert \mathbf{x}_u \rVert = \lVert \mathbf{x}_v \rVert = \frac{2}{1 + r^2} . $$ {#eq:rsf-stereo-metric}
Cùng công thức đó với tọa độ thứ ba đổi dấu là một tham số hóa với ảnh $S^2 \setminus \{ -\mathbf{n} \}$. Hai bản đồ này phủ $S^2$.
:::

::: proof
Tổng bình phương của ba tọa độ là $\big( 4r^2 + (r^2 - 1)^2 \big)/(r^2 + 1)^2 = 1$, nên $\mathbf{x}(u, v) \in S^2$. Tọa độ thứ ba nhỏ hơn $1$, nên $\mathbf{x}(u, v) \ne \mathbf{n}$. Vì $1 - z = 2/(r^2 + 1)$, ta được $\pi_{\mathbf{n}}(\mathbf{x}(u, v)) = (u, v)$. Ngược lại, với $\mathbf{p} \in S^2 \setminus \{\mathbf{n}\}$, điểm $\mathbf{x}(\pi_{\mathbf{n}}(\mathbf{p}))$ nằm trên đường thẳng qua $\mathbf{n}$ và $\mathbf{p}$ và trên $S^2$. Đường thẳng này chỉ gặp $S^2$ tại $\mathbf{n}$ và $\mathbf{p}$, nên $\mathbf{x}(\pi_{\mathbf{n}}(\mathbf{p})) = \mathbf{p}$. Vậy $\mathbf{x}$ là một song ánh lên $S^2 \setminus \{\mathbf{n}\}$, vốn mở trong $S^2$, với nghịch đảo $\pi_{\mathbf{n}}$. Công thức @eq:rsf-stereo liên tục trên tập mở $z < 1$ của $\mathbb{R}^3$, nên điều kiện 2 thỏa mãn theo @lem:rsf-continuous-inverse.

Các đạo hàm là
$$ \mathbf{x}_u = \frac{2}{(1 + r^2)^2} \big( 1 - u^2 + v^2, \ -2uv, \ 2u \big) , \qquad \mathbf{x}_v = \frac{2}{(1 + r^2)^2} \big( -2uv, \ 1 + u^2 - v^2, \ 2v \big) . $$
Tích vô hướng của hai vectơ trong ngoặc là $-2uv(1 - u^2 + v^2) - 2uv(1 + u^2 - v^2) + 4uv = 0$. Bình phương độ dài của vectơ thứ nhất là $(1 - u^2 + v^2)^2 + 4u^2v^2 + 4u^2 = (1 + u^2 + v^2)^2$, và của vectơ thứ hai cũng vậy khi đổi chỗ $u$ và $v$. Điều này cho @eq:rsf-stereo-metric, và hai đạo hàm trực giao và khác $\mathbf{0}$, nên chúng độc lập. Bản đồ thứ hai là ảnh gương của bản đồ thứ nhất qua mặt phẳng $z = 0$.
:::

::: figure fig:rsf-stereographic {fig=g3-rsf-stereographic width=0.7}
Phép chiếu nổi từ cực bắc $\mathbf{n}$. Đường thẳng từ $\mathbf{n}$ qua một điểm $\mathbf{p}$ của mặt cầu gặp mặt phẳng $z = 0$ tại $\pi_{\mathbf{n}}(\mathbf{p})$. Nửa mặt cầu nam đi vào bên trong đường tròn đơn vị, và nửa mặt cầu bắc ra bên ngoài.
:::

Các bản đồ của @eq:rsf-stereo-inverse là các **bản đồ chiếu nổi** của mặt cầu. Các phương trình @eq:rsf-stereo-metric nói rằng phép chiếu bảo toàn góc, một sự kiện mà Chương 4 dùng đến. Hai bản đồ là số bản đồ ít nhất có thể cho mặt cầu. Một bản đồ duy nhất sẽ là một phép đồng phôi từ một tập mở của mặt phẳng lên tập compact $S^2$, và một tập mở của $\mathbb{R}^2$ mà compact thì đóng và bị chặn. Một tập của $\mathbb{R}^2$ vừa mở vừa đóng thì rỗng hoặc là toàn bộ $\mathbb{R}^2$, nên nó sẽ rỗng.

::: check chk:rsf-definition
1. Chứng tỏ rằng mặt phẳng $z = 0$ là một mặt chính quy với một bản đồ. Những tập mở nào của $\mathbb{R}^3$ giao với nó theo hình tròn đơn vị mở?
2. Tìm điểm $\pi_{\mathbf{n}}(\mathbf{p})$ với $\mathbf{p} = (0, \frac35, -\frac45)$, và kiểm tra nó bằng @eq:rsf-stereo-inverse.
3. Ánh xạ $\mathbf{x}(u, v) = (u^3, v, 0)$ trên $\mathbb{R}^2$ trơn và là một phép đồng phôi lên mặt phẳng $z = 0$. Điều kiện nào của @def:rsf-regular-surface không thỏa mãn, và mặt phẳng có còn là một mặt chính quy không?
:::
