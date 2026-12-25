---
title: "Chuyển động tự do và đường trắc địa"
source: content/C8-classical-mechanics/03-variational-principles/06-varp-geodesics.md
source_hash: "30620c3c"
translator: agent
reviewed_by: ""
---

Một chất điểm trượt trên một mặt, không chịu lực nào ngoài lực của mặt, có tác dụng $\int \frac12\lvert v \rvert^2 \, dt$. Mục này cho thấy nó đi theo các đường cong dừng của độ dài. Sau đó mục này đưa thế năng trở lại bằng một sự thay đổi của mêtric [@arnold1989, §45].

## Chuyển động tự do

Cho $(Q, g)$ là một đa tạp Riemann. Một chuyển động tự do là một chuyển động của hệ tự nhiên có $U = 0$, tức là của $L = \frac12\lvert v \rvert_g^2$. Trong một bản đồ, các phương trình Lagrange là $\sum_j \frac{d}{dt}\big(g_{ij}\,(q^j)'\big) = \frac12\sum_{j,k} \partial_i g_{jk}\,(q^j)'(q^k)'$. Thực hiện phép lấy đạo hàm và nhân với ma trận nghịch đảo $(g^{ij})$:
$$ (q^k)'' + \sum_{i,j} \Gamma^k_{ij}\,(q^i)'(q^j)' = 0 , \qquad \Gamma^k_{ij} = \frac12\sum_l g^{kl} \big( \partial_i g_{jl} + \partial_j g_{il} - \partial_l g_{ij} \big) . $$ {#eq:varp-geodesic-equation}

Độ dài $L_g(\gamma) = \int \lvert\gamma'\rvert_g \, dt$ của @eq:tlie-length có Lagrangian $\lvert v \rvert_g$, trơn ở những chỗ $v \ne 0$. Vậy ta có thể hỏi một đường cong chính quy có dừng đối với độ dài hay không, với các biến phân của @def:varp-action. Độ dài không phụ thuộc vào tham số, còn tác dụng thì có.

::: proposition prop:varp-free-motion (Chuyển động tự do là chuyển động trắc địa) {lean="none: Mathlib không có đường trắc địa của một mêtric Riemann"}
Cho $\gamma \colon [a, b] \to Q$ là trơn.

1. Nếu $\gamma$ là một chuyển động tự do, thì tốc độ $\lvert\gamma'\rvert_g$ của nó không đổi.
2. Nếu $\gamma$ có tốc độ không đổi $c > 0$, thì nó là một chuyển động tự do khi và chỉ khi nó là dừng đối với độ dài.
3. Một đường cong chính quy là dừng đối với độ dài khi và chỉ khi nó trở thành một chuyển động tự do khi được chạy với tốc độ không đổi.
:::

::: proof
*Phần 1.* Năng lượng $\frac12\lvert\gamma'\rvert_g^2$ không đổi theo @prop:varp-beltrami, trong mỗi bản đồ và do đó trên $[a, b]$.

*Phần 2.* Cho $\gamma_s$ là một biến phân với hai đầu cố định. Với $\lvert s \rvert$ nhỏ, tốc độ $B(s, t) = \lvert\gamma_s'(t)\rvert_g$ dương, nên $B$ trơn. Tại $s = 0$ ta có $B = c$, nên $\partial_s(\frac12 B^2) = c \, \partial_s B$. Lấy tích phân trên $[a, b]$. Đạo hàm của tác dụng tại $s = 0$ bằng $c$ lần đạo hàm của độ dài. Vậy cái này bằng $0$ khi và chỉ khi cái kia bằng không, và @thm:varp-hamilton-principle cho khẳng định.

*Phần 3.* Cho $\sigma = \gamma \circ \varphi$ có tốc độ không đổi, trong đó $\varphi$ trơn với $\varphi' > 0$. Nếu $\gamma_s$ là một biến phân của $\gamma$, thì $\gamma_s \circ \varphi$ là một biến phân của $\sigma$ có cùng các độ dài. Vậy $\gamma$ là dừng đối với độ dài khi và chỉ khi $\sigma$ cũng vậy. Dùng phần 2.
:::

Các đường cong của phần 2 được gọi là [đường trắc địa]{.idx}. Một đường cong hằng cũng là một chuyển động tự do. Các phương trình @eq:varp-geodesic-equation là các [phương trình trắc địa]{.idx}.

::: example ex:varp-great-circles (Các đường tròn lớn)
Cho $Q$ là mặt cầu đơn vị trong $\mathbb{R}^3$ với mêtric cảm sinh (@prop:tlie-induced-metric). Một biến phân của một đường cong $\mathbf{x}(t)$ trên mặt cầu có một trường $\mathbf{h}(t)$ tiếp xúc với mặt cầu, nên $\mathbf{h} \cdot \mathbf{x} = 0$. Tích phân từng phần cho
$$ \delta S = \int_a^b \mathbf{x}' \cdot \mathbf{h}' \, dt = -\int_a^b \mathbf{x}'' \cdot \mathbf{h} \, dt . $$
Cho $\mathbf{p}$ và $\mathbf{w}$ là hai vectơ đơn vị trực giao và $c > 0$. Đường cong $\mathbf{x} = \cos(ct)\,\mathbf{p} + \sin(ct)\,\mathbf{w}$ có $\mathbf{x}'' = -c^2\mathbf{x}$, nên $\delta S = 0$. Nó là một chuyển động tự do, trên đường tròn lớn trong mặt phẳng của $\mathbf{p}$ và $\mathbf{w}$. Nó có vị trí $\mathbf{p}$ và vận tốc $c\mathbf{w}$ tại $t = 0$, và một chuyển động là duy nhất với trạng thái ban đầu của nó. Vậy các đường tròn lớn, với tốc độ không đổi, là tất cả các chuyển động tự do không đứng yên. @fig:varp-great-circles cho thấy ba trong số chúng. Một cung của một đường tròn lớn dài hơn $\pi$ là dừng, nhưng nó không phải là đường đi ngắn nhất giữa hai đầu của nó.
:::

::: figure fig:varp-great-circles {fig=c8-varp-great-circles width=0.6}
Ba chuyển động tự do trên mặt cầu đơn vị từ một điểm với cùng tốc độ, tính từ @eq:varp-geodesic-equation trong các tọa độ vĩ độ và kinh độ. Các chấm ở các thời điểm bằng nhau. Mỗi chuyển động nằm trong một mặt phẳng qua tâm.
:::

## Mêtric Jacobi

Giờ cho $L = \frac12\lvert v \rvert_g^2 - U$ là một hệ tự nhiên trên $Q$. Một chuyển động có năng lượng $E$ có $\frac12\lvert v \rvert_g^2 = E - U \ge 0$, nên nó ở lại trong miền $U \le E$.

::: definition def:varp-jacobi-metric (Mêtric Jacobi)
Cho $E$ là một số, và cho $Q_E = \{p \in Q : U(p) < E\}$, một tập con mở của $Q$. Ta gọi **mêtric Jacobi** của năng lượng $E$ là mêtric Riemann trên $Q_E$
$$ g_E = 2(E - U)\,g . $$ {#eq:varp-jacobi-metric}
:::

::: lean def:varp-jacobi-metric
:::

::: theorem thm:varp-jacobi-metric (Các chuyển động có cùng năng lượng là đường trắc địa) {lean="none: Mathlib không có đường trắc địa của một mêtric Riemann"}
Cho $\gamma \colon [a, b] \to Q_E$ là một đường cong trơn có $\frac12\lvert\gamma'(t)\rvert_g^2 + U(\gamma(t)) = E$ với mọi $t$. Khi đó $\gamma$ là một chuyển động của hệ tự nhiên khi và chỉ khi $\gamma$ là dừng đối với độ dài của mêtric Jacobi $g_E$.
:::

Chứng minh là @exr:varp-jacobi-metric. Nó so sánh $\sqrt{2(E - U)}$ và $\lvert\gamma'\rvert_g$, bằng nhau dọc theo $\gamma$, nhưng không bằng nhau dọc theo các biến phân của nó. Với $U = 0$ mêtric $g_E$ là một hằng số nhân với $g$, và định lý là phần 2 của @prop:varp-free-motion. Định lý tách một bài toán cơ học thành hai. Hình học của $g_E$ cho quỹ đạo, rồi $dt = \lvert d\gamma\rvert_g/\sqrt{2(E - U)}$ cho thời gian. @fig:varp-jacobi cho thấy bốn chuyển động có cùng một năng lượng.

::: figure fig:varp-jacobi {fig=c8-varp-jacobi width=0.6}
Các chuyển động có năng lượng $E = 1$ trong giếng $U = \frac12(x^2 + 2y^2)$, từ một điểm theo bốn hướng. Tất cả ở lại trong miền $U \le 1$ bên trong đường elip. Mêtric Jacobi sống trên miền mở. Ở chỗ một chuyển động chạm vào đường elip, nó đứng yên rồi quay lại.
:::

::: pitfall pit:varp-jacobi-boundary (Mêtric kết thúc ở chỗ chuyển động dừng lại)
Mêtric $g_E$ cần $U < E$ dọc theo cả đường cong. Ở chỗ $U = E$, tốc độ bằng $0$ và $g_E$ bằng $0$, không phải là một mêtric. Một con lắc dao động đến những điểm như vậy tại hai chỗ quay lại của nó (@eq:nwtn-pendulum). Với nó, định lý chỉ đúng trên các mẩu giữa các chỗ quay lại (@fig:varp-jacobi).
:::

::: example ex:varp-jacobi-kepler (Bài toán Kepler tại năng lượng của quỹ đạo xuyên suốt)
Cho $m = k = 1$, $U = -1/r$ và $E = -0.28$, như với quỹ đạo xuyên suốt của Chương 1. Mêtric Jacobi là $g_E = 2(1/r - 0.28)(dx^2 + dy^2)$ trên đĩa thủng $0 < r < 1/0.28 = 3.571429$. Quỹ đạo xuyên suốt có $r \le 18/7 = 2.571429$, nên nó ở lại bên trong. Độ dài của nó theo $g_E$ trong một chu kỳ là $\int \lvert\mathbf{x}'\rvert^2 \, dt$, gấp đôi tích phân của động năng. Theo @exr:nwtn-virial trung bình của động năng là $-E$. Với chu kỳ $14.993321$ điều này cho
$$ 0.56 \cdot 14.993321 = 8.396260 = 2\pi\sqrt a , \qquad a = \tfrac{25}{14} . $$
Giá trị này chỉ phụ thuộc vào $a$. Mọi đường elip có năng lượng $E$ là các đường trắc địa kín của $g_E$ có cùng độ dài.
:::

::: check chk:varp-geodesics
1. Viết các phương trình của chuyển động tự do trong mặt phẳng theo tọa độ cực, với $g = dr^2 + r^2 d\theta^2$. Những $\Gamma^k_{ij}$ nào khác $0$?
2. Tìm các chuyển động tự do trên mặt trụ $x^2 + y^2 = 1$ trong $\mathbb{R}^3$. Có bao nhiêu đường trắc địa nối $(1, 0, 0)$ với $(1, 0, 1)$?
3. Đo $y$ hướng xuống, và cho $U = -gy$ và $E = 0$ trên nửa mặt phẳng $y > 0$, với một khối lượng đơn vị. So sánh mêtric Jacobi với mêtric có độ dài là thời gian đi xuống.
:::
