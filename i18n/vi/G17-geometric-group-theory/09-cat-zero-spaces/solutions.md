---
title: "Lời giải"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/solutions.md
source_hash: "b2c1e8b4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:catz-opening
1. Gọi $p$ là đầu mút của chân dài $4$. Hai đầu mút kia cách nhau $2$, và trung điểm giữa chúng là đỉnh trong. Vậy trung tuyến là $4$. Tam giác so sánh có các cạnh $5, 5, 2$, và trung tuyến của nó là $\sqrt{25 - 1} = 4.899$.
2. Nếu $b, c$ là hai cạnh kia, thì @eq:catz-stewart cho $\frac{b^2 + c^2}{2} - \frac{a^2}{4} = \frac{a^2}{4}$, tức là $b^2 + c^2 = a^2$. Đó là các tam giác có góc vuông tại $p$.
:::

::: answer chk:catz-definition
1. Hiệu của hai vế là $2ac$ với $a = d(p, o)$ và $c = d(y, o) \leq d(x, o)$, như trong chứng minh của @prop:catz-examples. Hiệu này bằng $0$ khi và chỉ khi $p = o$ hoặc $y = o$, tức là khi $p \in [x, y]$ hoặc $y \in [p, x]$. Nếu ta đổi chỗ $x$ và $y$, thì có thêm trường hợp $x \in [p, y]$. Vậy dấu bằng xảy ra khi và chỉ khi ba điểm nằm trên một đường trắc địa.
2. Theo @eq:catz-cn, $d(p, m)^2 \leq 1.21 - 1 = 0.21$, nên $d(p, m) \leq 0.458$. Trong mặt phẳng, giá trị này đạt được.
:::

::: answer chk:catz-centres
1. Tâm của bốn đỉnh là tâm của hình vuông, và bán kính là một nửa đường chéo. Với kiềng ba chân, khoảng cách lớn nhất là $5$, giữa đầu mút của chân dài $2$ và đầu mút của chân dài $3$. Trung điểm của chúng nằm trên chân dài $3$ và cách đỉnh trong $0.5$. Đầu mút của chân dài $1$ cách trung điểm này $1.5$. Vậy điểm này là tâm, và bán kính là $2.5$.
2. Đường đi từ $x$ đến một điểm bất kỳ của $C$ gặp $C$ lần đầu tiên tại cùng một điểm, và điểm đó là $\pi(x)$. Với $y \in C$, ta có $d(x, y) = d(x, \pi(x)) + d(\pi(x), y)$. Bình phương của tổng này chỉ bằng tổng các bình phương khi $y = \pi(x)$, vì $x \neq \pi(x)$.
:::

::: answer chk:catz-link
1. Ba tam giác gặp nhau tại một đỉnh, nên đồ thị liên kết là một vòng có độ dài $3 \cdot \frac\pi3 = \pi$. Với các tam giác khác, bốn tổng các góc cộng lại bằng $4\pi$, và có bốn đỉnh. Vậy đồ thị liên kết của ít nhất một đỉnh có độ dài không quá $\pi$, tức là nhỏ hơn $2\pi$.
2. Từ $taTAA$ có các góc $t^+a^-$, $a^+t^+$, $t^-a^+$, $a^-a^+$ và $a^-t^-$. Vòng $a^-, a^+, t^+, a^-$ có ba cạnh. Mỗi góc của một hình năm cạnh đều là $\frac{3\pi}{5}$, nên độ dài là $\frac{9\pi}{5} < 2\pi$.
:::

::: answer chk:catz-isometries
1. Phép quay có $\ell(g) = 0$ và $\operatorname{Min}(g) = \{ 0 \}$. Phép xoắn vít dời một điểm cách trục $z$ một khoảng $\rho$ đi $\sqrt{2\rho^2 + 1}$. Vậy $\ell(g) = 1$, và $\operatorname{Min}(g)$ là trục $z$.
2. Không. Ta có $d((z, t), g(z, t))^2 = d(z, z + 1)^2 + 1$. Cận dưới đúng là $1$, theo phần 3 của @ex:catz-isometries. Không điểm nào đạt giá trị này, vì $z \mapsto z + 1$ không có điểm bất động.
:::

::: answer chk:catz-strips
1. Cho $c'$ song song với $c$. Các đường trắc địa trong $T \times \mathbb{R}$ là duy nhất, nên cả hai tọa độ của một đường thẳng đều có tốc độ không đổi (@prop:catz-examples, @prop:catz-geodesics). Vậy tọa độ thứ hai của $c'(t)$ là một hàm afin của $t$. Nó bị chặn, nên nó là hằng. Khi đó tọa độ thứ nhất là một đường thẳng trong $T$ luôn ở gần $c$. Hai đường thẳng song song trong một cây có cùng ảnh. Vậy các đường thẳng song song là các tập $c \times \{ s \}$ với $s \in \mathbb{R}$, và $X_c$ là mặt phẳng $c \times \mathbb{R}$.
2. Với $g = h$, tập $\operatorname{Min}(h)$ là một đường thẳng. Vậy $Y$ là một điểm, $h' = \mathrm{id}$ và $\tau(h) = 1$. Bình phương $h^2$ là phép tịnh tiến một khoảng $2$, nên $\operatorname{Min}(h^2)$ là cả mặt phẳng và $Y = \mathbb{R}$. Ở đây $h'(y) = -y$ và $\tau(h) = 1$.
:::

::: answer chk:catz-torus
1. Hạt nhân của $\tau$ là hữu hạn. Vì $A$ không xoắn, hạt nhân này tầm thường.
2. Nhóm này tác động một cách hình học lên $\mathbb{H}^2$. Theo @cor:catz-flat-planes, một nhóm con $\mathbb{Z}^2$ sẽ cho một tập con của $\mathbb{H}^2$ đẳng cự với $E^2$. Nhưng $\mathbb{H}^2$ không chứa dải phẳng nào có chiều rộng dương. Một lý do khác là @cor:hypg-no-plane.
3. Theo định lý, $E^m$ chứa một tập con đẳng cự với $E^n$, nên $n \leq m$.
:::

::: answer chk:catz-groups
1. Điều thứ nhất có thể xảy ra. Nhóm nhị diện vô hạn tác động lên $\mathbb{R}$. Trong nhóm này, phép tịnh tiến $t \mapsto t + 1$ liên hợp với nghịch đảo của nó qua $t \mapsto -t$. Điều thứ hai không thể xảy ra. Từ $\ell(g) = \ell(g^3) = 3\ell(g)$, ta sẽ được $\ell(g) = 0$, nhưng $\ell(g) > 0$ theo @prop:catz-geometric.
2. Nó chứa $\langle a, t \rangle \cong \mathbb{Z}^2$, và một nhóm hyperbolic không có nhóm con nào như vậy (@cor:hypg-no-plane).
:::

::: answer chk:catz-computing
1. Mỗi góc trong ba góc nối điểm cuối của $a$ với điểm đầu của nó. Vậy đồ thị có hai đỉnh và ba cạnh có độ dài $\frac\pi3$ giữa chúng. Vòng ngắn nhất có hai cạnh và có độ dài $\frac{2\pi}{3}$.
2. Điểm xa $0$ nhất là $1$, nên $x_2 = \frac12$. Bây giờ cả hai điểm ở xa như nhau. Nếu ta lấy $0$, thì $x_3 = \frac12 - \frac13 \cdot \frac12 = \frac13$. Điểm xa nó nhất là $1$, và $x_4 = \frac13 + \frac14 \cdot \frac23 = \frac12$. Nếu ta lấy $1$, thì $x_3 = \frac23$, và ta lại có $x_4 = \frac12$.
:::

## Bài tập

::: solution exr:catz-tripod
Các đầu mút cách nhau $3$, $4$ và $5$. Gọi $o$ là đỉnh trong.

- Từ đầu mút của chân dài $1$: trung điểm của cạnh dài $5$ nằm trên chân dài $3$ và cách $o$ một khoảng $0.5$. Trung tuyến là $1.5$. Trong mặt phẳng, nó là $\sqrt{\frac{9 + 16}{2} - \frac{25}{4}} = 2.5$.
- Từ đầu mút của chân dài $2$: trung điểm của cạnh dài $4$ nằm trên chân dài $3$ và cách $o$ một khoảng $1$. Trung tuyến là $3$. Trong mặt phẳng, nó là $\sqrt{\frac{9 + 25}{2} - \frac{16}{4}} = \sqrt{13} = 3.606$.
- Từ đầu mút của chân dài $3$: trung điểm của cạnh dài $3$ nằm trên chân dài $2$ và cách $o$ một khoảng $0.5$. Trung tuyến là $3.5$. Trong mặt phẳng, nó là $\sqrt{\frac{16 + 25}{2} - \frac94} = \sqrt{18.25} = 4.272$.

Mỗi trung tuyến của kiềng ba chân đều ngắn hơn.
:::

::: solution exr:catz-circle
Cho $x$ và $y$ là hai điểm đối nhau, và gọi $m$ và $p$ là trung điểm của hai cung giữa chúng. Cả hai cung đều là đường trắc địa có độ dài $\frac L2$, và $m$ là trung điểm của một trong hai cung đó. Ta có $d(p, x) = d(p, y) = \frac L4$. Vậy vế phải của @eq:catz-cn là $\frac{L^2}{16} - \frac14 \cdot \frac{L^2}{4} = 0$, nhưng $d(p, m) = \frac L2$.
:::

::: solution exr:catz-max-norm
Một trung điểm $(u, s)$ của $(0, 0)$ và $(2, 0)$ thỏa mãn $\max(|u|, |s|) \leq 1$ và $\max(|2 - u|, |s|) \leq 1$. Vậy $u = 1$ và $|s| \leq 1$, và mọi điểm như vậy đều là trung điểm. Với mỗi $s$ mà $|s| \leq 1$, đoạn thẳng từ $(0, 0)$ đến $(1, s)$ và đoạn thẳng từ đó đến $(2, 0)$ tạo thành một đường trắc địa. Vậy đường trắc địa giữa hai điểm này không duy nhất, và không gian không phải là CAT(0) theo @prop:catz-geodesics.
:::

::: solution exr:catz-tree-lengths
Phần tử $a$ dời các đỉnh $a^n$ dọc theo một đường thẳng, mỗi đỉnh đến đỉnh tiếp theo. Vậy $\ell(a) = 1$ theo @prop:catz-axis, và đường thẳng này là trục.

Phần tử $ab$ có trục đi qua các đỉnh $\dots, b^{-1}, 1, a, ab, aba, abab, \dots$. Nó biến $1$ thành $ab$, nên $\ell(ab) = 2$.

Phần tử $aba^{-1}$ liên hợp với $b$. Theo @eq:catz-conjugate, $\ell(aba^{-1}) = \ell(b) = 1$, và trục là ảnh qua $a$ của trục của $b$. Nó đi qua các đỉnh $ab^n$ với $n \in \mathbb{Z}$.
:::

::: solution exr:catz-convex-subset
Cho $C \subseteq X$ là một tập lồi. Với $x, y \in C$, đường trắc địa $[x, y]$ của $X$ nằm trong $C$. Vậy $C$ là một không gian trắc địa, và các tam giác của nó là các tam giác của $X$ với cùng các khoảng cách và cùng các tam giác so sánh. Vậy chúng là mảnh.

Mặt phẳng bỏ đi một đĩa mở bán kính $r$ không phải là một không gian CAT(0). Cho $x$ và $y$ là hai điểm đối nhau của đường tròn biên. Mỗi đường đi từ $x$ đến $y$ ở ngoài đĩa có độ dài ít nhất là $\pi r$, vì ánh xạ điểm gần nhất lên đĩa đóng không làm một đường đi dài ra. Cả hai nửa đường tròn đều có độ dài này. Vậy có hai đường trắc địa từ $x$ đến $y$.
:::

::: solution exr:catz-limit
Đặt $a_n = d(x, g^nx)$. Khi đó $a_{n+k} \leq a_n + a_k$, vì $d(g^nx, g^{n+k}x) = a_k$. Cố định $k \geq 1$, và viết $n = qk + r$ với $0 \leq r < k$. Khi đó $a_n \leq qa_k + a_r$. Chia cho $n$ rồi cho $n \to \infty$. Ta thấy rằng không điểm giới hạn nào của các số $\frac{a_n}{n}$ lớn hơn $\frac{a_k}{k}$. Điều này đúng với mỗi $k$, nên giới hạn $L = \inf_k \frac{a_k}{k}$ tồn tại.

*$L \leq \ell(g)$.* Với $y \in X$, hai số $d(y, g^ny)$ và $a_n$ khác nhau không quá $2d(x, y)$. Vậy $y$ cho cùng giới hạn $L$, và $L \leq d(y, gy)$. Lấy cận dưới đúng theo $y$.

*$\ell(g) \leq L$.* Gọi $m$ là trung điểm của $[x, gx]$. Khi đó $gm$ là trung điểm của $[gx, g^2x]$. Hai đường trắc địa có đầu mút chung $gx$, nên @eq:catz-convex cho $d(m, gm) \leq \frac12 d(x, g^2x)$. Vậy $\ell(g) \leq \frac12 d(x, g^2x)$ với mỗi $x$, và do đó $\ell(g) \leq \frac12 \ell(g^2)$. Bằng quy nạp, ta có
$$ \ell(g) \leq 2^{-k}\ell(g^{2^k}) \leq 2^{-k}d(x, g^{2^k}x) . $$
Vế phải tiến đến $L$ khi $k \to \infty$.
:::

::: solution exr:catz-convex-distance
Gọi $w$ là điểm ở tỉ lệ $t$ của đường chéo $[x, y']$. Hai đường trắc địa $[x, y]$ và $[x, y']$ bắt đầu từ cùng một điểm, nên $d(z, w) \leq t\,d(y, y')$ theo phần đầu của chứng minh @prop:catz-geodesics. Hai đường trắc địa $[x, y']$ và $[x', y']$ kết thúc tại cùng một điểm. Khi đi theo chiều ngược lại, chúng cho $d(w, z') \leq (1 - t)\,d(x, x')$. Tổng của hai bất đẳng thức là @eq:catz-convex.

Bây giờ cho $x, y \in X$, gọi $z$ là điểm ở tỉ lệ $t$ của $[x, y]$, và cho $\epsilon > 0$. Viết $d(\cdot, C)$ cho khoảng cách đến $C$. Chọn $x', y' \in C$ với $d(x, x') \leq d(x, C) + \epsilon$ và $d(y, y') \leq d(y, C) + \epsilon$. Điểm $z'$ ở tỉ lệ $t$ của $[x', y']$ nằm trong $C$. Vậy
$$ d(z, C) \leq d(z, z') \leq (1 - t)\,d(x, C) + t\,d(y, C) + \epsilon . $$
Điều này đúng với mỗi $\epsilon > 0$.
:::

::: solution exr:catz-genus-two
Từ thứ nhất cho $p = aba^{-1}$ và từ thứ ba cho $q = cdc^{-1}$. Dán ba hình vuông dọc theo $p$ và $q$. Kết quả là một hình tám cạnh với từ
$$ aba^{-1}b^{-1}cdc^{-1}d^{-1} . $$
Theo @prop:svk-surfaces, đây là mặt có giống $2$, và mọi đỉnh của hình tám cạnh trở thành một điểm. Bốn đầu mút của $p$ và $q$ cũng là đỉnh của hình tám cạnh, nên mặt này có một đỉnh. Ba hình vuông có $12$ góc tại đó. Vậy đồ thị liên kết là một vòng có độ dài $12 \cdot \frac\pi2 = 6\pi$.

Cho một mặt đóng có giống $g$ gồm $F$ hình vuông, $V$ đỉnh và $E = 2F$ cạnh. Khi đó $V - E + F = V - F = 2 - 2g$. Nếu có ít nhất năm hình vuông gặp nhau tại mỗi đỉnh, thì $4F \geq 5V$. Vậy $4(V + 2g - 2) \geq 5V$, tức là $V \leq 8(g - 1)$. Với giống $2$, có không quá $8$ đỉnh.

Số này đạt được. Với giống $2$, dán mười hình vuông theo các từ $abcd$, $AeCf$, $ghij$, $kHIl$, $mnop$, $FLqr$, $RMNs$, $OtGD$, $PEJT$ và $KBSQ$. Ở đây một chữ cái viết hoa là nghịch đảo của chữ cái viết thường. Có $8$ đỉnh, với năm hình vuông tại mỗi đỉnh. Một phủ liên thông có $g - 1$ lá là một mặt có giống $g$ với $8(g - 1)$ đỉnh.
:::

::: solution exr:catz-two-trees
Tác động của $F$ lên $T$ là hình học. Với $K$ compact mà $FK = T$, tập $K \times K$ là compact, và các ảnh của nó phủ $T \times T$. Một hình cầu của $T \times T$ nằm trong một tích $B \times B'$ của các hình cầu. Nếu $(u, v)$ biến $B \times B'$ thành một tập cắt nó, thì $uB \cap B \neq \emptyset$ và $vB' \cap B' \neq \emptyset$. Điều này chỉ đúng với hữu hạn cặp $(u, v)$.

Một nhóm con như vậy tồn tại khi và chỉ khi $c$ và $c'$ là trục của các phần tử $w, w' \in F$.

- Nếu chúng là trục, thì $\langle w \rangle \times \langle w' \rangle \cong \mathbb{Z}^2$ tác động lên $c \times c'$ bằng các phép tịnh tiến theo hai hướng. Thương là một mặt xuyến.
- Cho $A$ tác động lên $c \times c'$ với thương compact, và gọi $U$ là hình chiếu của $A$ lên nhân tử thứ nhất. Mỗi $u \in U$ biến $c$ thành chính nó, và $U$ có thương compact trên $c$. Vậy $U$ chứa một $u \neq 1$ nào đó. Vì $F$ tác động tự do lên $T$, phần tử $u$ không có điểm bất động trên $c$. Vậy nó không phải là một phép phản xạ của $c$ mà là một phép tịnh tiến, và $c$ là trục của $u$. Điều tương tự đúng với $c'$.

Nhóm $F$ đếm được, nên chỉ có đếm được đường thẳng là trục. Nhưng có không đếm được đường thẳng qua đỉnh $1$. Vậy phần lớn các mặt phẳng $c \times c'$ không ứng với nhóm con $\mathbb{Z}^2$ nào.
:::

::: solution exr:catz-central
Cho $G$ tác động một cách hình học lên không gian CAT(0) $X$. Theo @prop:catz-geometric, $z$ là hyperbolic. Mọi $g \in G$ giao hoán với $z$. Theo @cor:catz-min, $\operatorname{Min}(z) = Y \times \mathbb{R}$ và $g(y, t) = (g'(y), t + \tau(g))$ với mọi $g \in G$. Vậy $\tau \colon G \to \mathbb{R}$ là một đồng cấu với $\tau(z) = \ell(z) > 0$.

Nhóm $G$ là hữu hạn sinh, nên $\tau(G)$ là một nhóm con hữu hạn sinh của $\mathbb{R}$. Nó không xoắn, nên nó đẳng cấu với $\mathbb{Z}^m$ (@thm:fab-structure). Một trong $m$ tọa độ của $\tau(z)$ khác $0$. Tọa độ này là một đồng cấu $\varphi \colon G \to \mathbb{Z}$ với $k = \varphi(z) \neq 0$.

Gọi $N$ là hạt nhân của $\varphi$, và đặt $H = \varphi^{-1}(k\mathbb{Z})$. Chỉ số của $H$ trong $G$ không quá $|k|$. Nếu $h \in H$ với $\varphi(h) = jk$, thì $hz^{-j} \in N$. Ngoài ra $N \cap \langle z \rangle = 1$, và $z$ giao hoán với $N$. Vậy $H = N \times \langle z \rangle$.

Trong nhóm Heisenberg, phần tử $z = [x, y]$ thuộc tâm và có cấp vô hạn. Mỗi đồng cấu đến $\mathbb{Z}$ biến một hoán tử thành $0$. Vậy nhóm này không phải là một nhóm CAT(0).
:::

::: solution exr:catz-braids
*Phép trình bày.* Trong $B_3$, đặt $x = \sigma_1\sigma_2\sigma_1$ và $y = \sigma_1\sigma_2$. Khi đó
$$ y^3 = \sigma_1\sigma_2\sigma_1(\sigma_2\sigma_1\sigma_2) = \sigma_1\sigma_2\sigma_1(\sigma_1\sigma_2\sigma_1) = x^2 . $$
Ngược lại, trong nhóm $\langle x, y \mid x^2 = y^3 \rangle$, đặt $\sigma_1 = y^{-1}x$ và $\sigma_2 = x^{-1}y^2$. Khi đó $\sigma_1\sigma_2 = y$ và $\sigma_1\sigma_2\sigma_1 = x$, và ta cũng có $\sigma_2\sigma_1\sigma_2 = x^{-1}y^2 \cdot y = x^{-1}x^2 = x$. Vậy hai ánh xạ là các đồng cấu, và chúng là nghịch đảo của nhau.

*Phức.* Lấy sáu hình vuông đơn vị xếp thành một hàng, và dán hình đầu với hình cuối để được một dải khép kín có độ dài $6$ và chiều rộng $1$. Dán cạnh dưới của dải quấn hai vòng quanh một đường tròn có $3$ cạnh, và cạnh trên quấn ba vòng quanh một đường tròn có $2$ cạnh. Gọi kết quả là $K$. Theo @thm:svk-van-kampen, áp dụng cho các lân cận của hai đường tròn, $\pi_1(K) = \langle x, y \mid x^2 = y^3 \rangle = B_3$.

Tại một đỉnh của đường tròn dưới, có hai đầu mút của cạnh nằm ngang và hai đầu mút của cạnh thẳng đứng gặp nhau. Mỗi đầu mút nằm ngang được nối với mỗi đầu mút thẳng đứng. Tại một đỉnh của đường tròn trên, có hai đầu mút nằm ngang và ba đầu mút thẳng đứng, được nối theo cùng cách. Mọi cạnh của các đồ thị liên kết có độ dài $\frac\pi2$, và mỗi vòng đơn ánh có ít nhất bốn cạnh. Vậy $K$ thỏa mãn điều kiện về đồ thị liên kết. Theo @cor:catz-complexes, $B_3$ tác động một cách hình học lên không gian CAT(0) $\widetilde K$.

*Tích.* Phần tử $z = x^2 = y^3$ giao hoán với $x$ và $y$, nên nó thuộc tâm. Mỗi điểm của $K$ nằm trên một đường đi khép kín nằm ngang có độ dài $6$. Đường này đi một vòng trong dải, hoặc hai vòng quanh đường tròn dưới, hoặc ba vòng quanh đường tròn trên. Mọi đường đi này đồng luân với nhau. Vậy $z$ dời mỗi điểm của $\widetilde K$ dọc theo một đường đi nằm ngang có độ dài $6$, và $d(p, zp) \leq 6$ với mọi $p$. Đường nằm ngang ở giữa một dải là một đường trắc địa địa phương, nên nó là một đường trắc địa hai phía theo @prop:catz-geodesics. Theo @prop:catz-axis, $\ell(z) = 6$. Vậy $\operatorname{Min}(z) = \widetilde K$, và @cor:catz-min cho $\widetilde K = Y \times \mathbb{R}$, trong đó các đường thẳng $\{ y \} \times \mathbb{R}$ là các đường nằm ngang.

Mỗi dải của $\widetilde K$ cho một cạnh có độ dài $1$ trong $Y$, và mỗi đường thẳng nằm trên một đường tròn cho một đỉnh. Vậy $Y$ là một đồ thị. Nó là một không gian CAT(0), nên nó co rút được, và một đồ thị co rút được là một cây.
:::

::: solution exr:catz-solvable
Cho $G$ tác động một cách hình học lên không gian CAT(0) $X$, và cho $K$ compact với $GK = X$. Ta gọi một nhóm là abel ảo nếu nó có một nhóm con abel chỉ số hữu hạn. Một nhóm hữu hạn sinh thuộc loại này có một nhóm con $\mathbb{Z}^n$ chỉ số hữu hạn, theo @thm:wmet-finite-index và @thm:fab-structure. Số $n$ là hạng của nó. Ta theo [@bridsonhaefliger1999, Section II.7].

*1. Hạng bị chặn.* Cho $\mathbb{Z}^n \subseteq G$. Theo @cor:catz-flat-planes, $X$ chứa một tập đẳng cự với $E^n$, và ta có thể dời nó sao cho gốc của nó nằm trong $K$. Trong $2n$ điểm $\pm e_i$, hai điểm bất kỳ cách nhau ít nhất $\sqrt2$, và các điểm này nằm trong một hình cầu không phụ thuộc vào $n$. Hình cầu này là compact, nên $n$ bị chặn.

*2. Các dãy tăng.* Cho $H_1 \subseteq H_2 \subseteq \dots$ là các nhóm con hữu hạn sinh abel ảo của $G$. Các hạng tăng và bị chặn, nên ta có thể giả sử mọi hạng bằng $n$. Cho $A \cong \mathbb{Z}^n$ có chỉ số hữu hạn trong $H_1$. Nếu $A_i \cong \mathbb{Z}^n$ có chỉ số hữu hạn trong $H_i$, thì $A \cap A_i$ có chỉ số hữu hạn trong $A$. Vậy nó có hạng $n$ và có chỉ số hữu hạn trong $A_i$. Do đó $A$ có chỉ số hữu hạn trong mỗi $H_i$. Ta chứng tỏ rằng các chỉ số này bị chặn. Khi đó dãy dừng lại.

Cố định $i$. Nhóm con $A$ chỉ có hữu hạn nhóm liên hợp trong $H_i$. Giao $N$ của chúng là chuẩn tắc trong $H_i$ và có chỉ số hữu hạn. Theo @thm:catz-flat-torus, giao $M$ của các tập $\operatorname{Min}(a)$ với $a \in N$ là $Y \times E^n$, và $N$ tác động lên $E^n$ như một dàn. (Với $n = 0$, đặt $M = Y = X$.) Theo @eq:catz-conjugate, mỗi $h \in H_i$ biến $M$ thành chính nó. Tập $\{ y \} \times E^n$ là tập lồi nhỏ nhất chứa một quỹ đạo của $N$ nằm trong nó, và $h$ biến các quỹ đạo của $N$ thành các quỹ đạo của $N$. Vậy $h$ biến mỗi tập $\{ y \} \times E^n$ thành một tập như vậy, và $H_i$ tác động bằng các phép đẳng cự lên không gian $Y$ của các tập này. Nhóm con $N$ cố định mỗi điểm của $Y$, nên ta có một tác động của nhóm hữu hạn $H_i/N$. Theo @thm:catz-fixed-point, nó cố định một $y$ nào đó. Vậy $H_i$ biến không gian phẳng $\Phi = \{ y \} \times E^n$ thành chính nó.

Mỗi $a \in A$ giao hoán với dàn $N$ gồm các phép tịnh tiến của $\Phi$. Vậy phần tuyến tính của $a$ trên $\Phi$ cố định một cơ sở, và $a$ là một phép tịnh tiến, theo một vectơ có độ dài $\ell(a)$ (@prop:catz-axis). Cho $a_1, \dots, a_n$ là một cơ sở của $A$, và đặt $D = \ell(a_1) + \dots + \ell(a_n)$. Cho $p \in \Phi$. Mỗi điểm của $\Phi$ cách quỹ đạo $Ap$ không quá $D$. Vậy với mỗi $h \in H_i$ có $a \in A$ với $d(p, a^{-1}hp) \leq D$. Do đó mỗi lớp kề $Ah$ chứa một phần tử dời $p$ một khoảng không quá $D$. Số $D$ không phụ thuộc vào $i$. Với $p \in K$, số các $g \in G$ có $d(p, gp) \leq D$ không quá một hằng số $C$, vì tác động là hình học. Mỗi $p \in X$ có dạng $gq$ với $q \in K$, nên cùng số $C$ đó dùng được cho nó. Vậy chỉ số của $A$ trong $H_i$ không quá $C$.

*3. Một hệ quả.* Cho $S \subseteq G$ là một nhóm con mà mọi nhóm con hữu hạn sinh của nó đều abel ảo. Nhóm $G$ đếm được, nên $S$ là hợp của một dãy tăng các nhóm con hữu hạn sinh. Dãy này dừng lại, nên chính $S$ là hữu hạn sinh và abel ảo. Nói riêng, mọi nhóm con abel ảo của $G$ đều hữu hạn sinh, và bước 2 đúng với chúng.

*4. Các nhóm giải được.* Ta dùng quy nạp theo độ dài dẫn xuất của $S$. Trường hợp nhóm tầm thường là rõ ràng. Theo bước 3, ta có thể giả sử $S$ là hữu hạn sinh. Theo giả thiết quy nạp, nhóm con hoán tử $S'$ là hữu hạn sinh và abel ảo. Cho $\mathbb{Z}^n$ có chỉ số $k$ trong $S'$, và gọi $A$ là giao của mọi nhóm con chỉ số $k$ trong $S'$. Chỉ có hữu hạn nhóm con như vậy (@lem:wmet-finitely-many). Vậy $A \cong \mathbb{Z}^n$ có chỉ số hữu hạn trong $S'$, và mỗi tự đẳng cấu của $S'$ biến $A$ thành chính nó. Vậy $A$ là chuẩn tắc trong $S$.

Với $s \in S$ và $a \in A$, ta có $\ell(sas^{-1}) = \ell(a) = |\tau(a)|$ với dàn $\tau(A)$ của @thm:catz-flat-torus. Chỉ có hữu hạn phần tử của $A$ có một độ dài tịnh tiến cho trước. Vậy phép liên hợp chỉ biến một cơ sở của $A$ thành hữu hạn cơ sở khác, và tâm hóa tử $S_0$ của $A$ trong $S$ có chỉ số hữu hạn. Như trong bước 2, $S_0$ biến $Y \times E^n$ thành chính nó và hoán vị các tập $\{ y \} \times E^n$. Điểm gần $(y, w)$ nhất trong $\{ y' \} \times E^n$ là $(y', w)$. Vậy mỗi $s \in S_0$ tác động lên $E^n$ theo cùng một cách với mọi $y$, và ánh xạ này là một phép tịnh tiến, vì nó giao hoán với một dàn. Ta được một đồng cấu $S_0 \to \mathbb{R}^n$ đơn ánh trên $A$. Nhóm con hoán tử $S_0'$ nằm trong hạt nhân của nó, nên $S_0' \cap A = 1$. Nhưng $S_0' \subseteq S'$, và $A$ có chỉ số hữu hạn trong $S'$. Vậy $S_0'$ là hữu hạn.

Với $x, s \in S_0$, ta có $sxs^{-1} \in S_0'x$. Vậy $x$ chỉ có hữu hạn phần tử liên hợp trong $S_0$, và tâm hóa tử của nó có chỉ số hữu hạn. Nhóm $S_0$ là hữu hạn sinh (@thm:wmet-finite-index), và tâm của nó là giao của các tâm hóa tử của hữu hạn phần tử sinh. Vậy tâm này là một nhóm con abel có chỉ số hữu hạn trong $S_0$ và trong $S$.
:::

::: solution exr:catz-random-centre
Tệp `centre.go` trong `examples/G17/catzero` có cả hai không gian, và phép kiểm thử `TestCentre` tính các số này.

| Không gian | Bán kính ngoại tiếp | Một nửa khoảng cách lớn nhất |
|---|---|---|
| cây ngẫu nhiên | $15$ | $15$ |
| $\mathbb{H}^2$ | $2.998$ | $2.996$ |

Trong cây, hai số bằng nhau, như đã chứng tỏ trong Mục 9.9. Trong $\mathbb{H}^2$, điểm $x$ đến từ @alg:catz-centre với $10{,}000$ bước cho các điểm ở gần biên của đĩa, và $R(x) = 2.9981$. Bán kính ít nhất là một nửa khoảng cách lớn nhất, tức là $2.9963$. Vậy bán kính ngoại tiếp nằm giữa hai số này. Với $10^6$ bước, $R(x) = 2.9979$.
:::

::: solution exr:catz-lean-cn
Đẳng thức hình bình hành cho các vectơ $p - x$ và $p - y$ chính là điều cần chứng minh: tổng của chúng là $2(p - m)$, và hiệu của chúng là $-(x - y)$.

```lean
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (p x y : E) :
    ‖p - midpoint ℝ x y‖ ^ 2 = ‖p - x‖ ^ 2 / 2 + ‖p - y‖ ^ 2 / 2 - ‖x - y‖ ^ 2 / 4 := by
  have h := parallelogram_law_with_norm ℝ (p - x) (p - y)
  have h1 : (p - x) + (p - y) = (2 : ℝ) • (p - midpoint ℝ x y) := by
    rw [midpoint_eq_smul_add, smul_sub, smul_smul]
    norm_num [two_smul]
    abel
  have h2 : (p - x) - (p - y) = -(x - y) := by abel
  rw [h1, h2, norm_smul, norm_neg, Real.norm_ofNat] at h
  linarith
```
:::
