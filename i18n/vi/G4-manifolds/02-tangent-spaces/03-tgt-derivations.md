---
title: Đạo hàm tại một điểm
source: content/G4-manifolds/02-tangent-spaces/03-tgt-derivations.md
source_hash: "5acd5c74"
translator: agent
reviewed_by: ""
---

@sec:tgt-velocities cho thấy một vectơ tiếp xúc của $S^2$ tác động lên các hàm bằng một ánh xạ tuyến tính có quy tắc tích. Bây giờ ta lấy tính chất này làm định nghĩa. Định nghĩa chỉ dùng các hàm trơn trên $M$, nên nó dùng được trên mọi đa tạp, dù có hay không có một không gian bao quanh.

## Đạo hàm tại một điểm

Tập $C^\infty(M)$ là một không gian vectơ với phép cộng theo từng điểm và phép nhân với số, và tích $fg$ của hai hàm trơn là trơn. Trong một bản đồ, $\widehat{fg} = \hat{f}\hat{g}$ là tích của các hàm trơn trên một tập mở của $\mathbb{R}^n$.

::: definition def:tgt-derivation (Đạo hàm tại một điểm)
Cho $M$ là một đa tạp trơn và $p \in M$. Một **đạo hàm tại một điểm** $p$ là một ánh xạ tuyến tính $v \colon C^\infty(M) \to \mathbb{R}$ sao cho
$$ v(fg) = f(p) \, v(g) + g(p) \, v(f) \qquad \text{với mọi } f, g \in C^\infty(M) . $$ {#eq:tgt-leibniz}
:::

::: lean def:tgt-derivation
:::

Đẳng thức @eq:tgt-leibniz là quy tắc tích, hay quy tắc Leibniz, tại $p$. Các giá trị của $f$ và $g$ chỉ tham gia tại một điểm $p$.

::: definition def:tgt-tangent-space (Không gian tiếp xúc)
Tập các đạo hàm tại $p$ là **không gian tiếp xúc của đa tạp** $M$ tại $p$, ký hiệu $T_pM$. Nó là một không gian vectơ với
$$ (v + w)(f) = v(f) + w(f) , \qquad (cv)(f) = c \, v(f) . $$
Một phần tử của $T_pM$ là một **vectơ tiếp xúc** của $M$ tại $p$.
:::

::: lean def:tgt-tangent-space
:::

Tổng của hai đạo hàm tại $p$ lại là một đạo hàm tại $p$, vì cả hai vế của @eq:tgt-leibniz đều tuyến tính theo $v$. Vậy $T_pM$ là một không gian con của không gian đối ngẫu của $C^\infty(M)$, một không gian vô hạn chiều. Định lý của mục này nói rằng $T_pM$ có số chiều $n$ với mỗi đa tạp $n$ chiều.

::: example ex:tgt-directional (Đạo hàm theo hướng)
Cho $\mathbf{a} \in \mathbb{R}^n$ và $\mathbf{v} \in \mathbb{R}^n$. Đạo hàm theo hướng
$$ D_{\mathbf{v}}|_{\mathbf{a}} f = D_{\mathbf{v}} f(\mathbf{a}) = \sum_{i=1}^n v^i \, \frac{\partial f}{\partial x^i}(\mathbf{a}) $$
là một đạo hàm tại $\mathbf{a}$, theo quy tắc tích cho đạo hàm riêng. Nói riêng, các đạo hàm riêng $\partial/\partial x^i|_{\mathbf{a}} \colon f \mapsto \partial_i f(\mathbf{a})$ là các đạo hàm tại $\mathbf{a}$. Trên $S^2$, vận tốc của một đường cong cho một đạo hàm tại một điểm theo @eq:tgt-velocity-derivative.
:::

Không phải ánh xạ tuyến tính nào trên $C^\infty(M)$ cũng là một đạo hàm tại một điểm. Trên $\mathbb{R}$, ánh xạ $f \mapsto f(0)$ tuyến tính, nhưng $f = g = 1$ cho $1$ ở vế trái của @eq:tgt-leibniz và $2$ ở vế phải. Ánh xạ $f \mapsto f''(0)$ cũng không được, vì $(fg)'' = f''g + 2f'g' + fg''$ có thêm số hạng $2f'(0)g'(0)$. Một đạo hàm tại một điểm chỉ thấy các đạo hàm cấp một của $f$ tại $p$. @fig:tgt-derivation minh họa điều này: $D_{\mathbf{v}} f(\mathbf{a})$ là hệ số góc của đồ thị $f$ trên đường thẳng qua $\mathbf{a}$ theo hướng $\mathbf{v}$.

::: figure fig:tgt-derivation {fig=g4-tgt-derivation width=1.0}
Đạo hàm tại một điểm như một hệ số góc. (a) Đồ thị của $f(x, y) = 1 + x^2/2 - y^2/3 + xy/4$ trên mặt phẳng, cùng đường thẳng qua $\mathbf{a} = (0.5, 0.5)$ theo hướng $\mathbf{v} = (1, 0.6)$, đường cong của đồ thị nằm trên đường thẳng đó, và tiếp tuyến của đường cong tại $\mathbf{a}$. (b) Hàm $t \mapsto f(\mathbf{a} + t\mathbf{v})$ với cùng tiếp tuyến đó, có hệ số góc là $D_{\mathbf{v}} f(\mathbf{a})$.
:::

::: proposition prop:tgt-constants (Đạo hàm tại một điểm triệt tiêu hằng số)
Cho $v \in T_pM$. Khi đó $v(c) = 0$ với mọi hàm hằng $c$. Nếu $f(p) = g(p) = 0$ thì $v(fg) = 0$.
:::

::: proof
Theo @eq:tgt-leibniz với $f = g = 1$, ta có $v(1) = v(1 \cdot 1) = 1 \cdot v(1) + 1 \cdot v(1) = 2v(1)$. Vậy $v(1) = 0$, và $v(c) = c \, v(1) = 0$ theo tính tuyến tính. Nếu $f(p) = g(p) = 0$ thì cả hai số hạng ở vế phải của @eq:tgt-leibniz đều bằng không.
:::

::: lean prop:tgt-constants
:::

## Đạo hàm tại một điểm có tính địa phương

Một đạo hàm tại một điểm được định nghĩa trên các hàm xác định trên toàn $M$. Ta mong rằng nó chỉ phụ thuộc vào các giá trị của $f$ gần $p$. Để chứng minh điều này, ta cần các hàm bằng $1$ gần $p$ và bằng $0$ ở xa $p$. Chương 4 nghiên cứu kỹ các hàm bướu này; ở đây ta dựng hàm mà ta cần.

::: lemma lem:tgt-bump (Một hàm bướu)
Cho $W$ là một lân cận mở của một điểm $p$ của $M$. Tồn tại $\beta \in C^\infty(M)$ với $0 \le \beta \le 1$, $\beta = 1$ trên một lân cận mở của $p$, và $\beta = 0$ bên ngoài một tập compact $K \subseteq W$.
:::

::: proof
Đặt $g(t) = e^{-1/t}$ với $t > 0$ và $g(t) = 0$ với $t \le 0$. Hàm này trơn trên $\mathbb{R}$, theo lập luận của @ex:tay-flat trong N1. Hàm $H(t) = g(t)/\big( g(t) + g(1 - t) \big)$ cũng trơn, vì mẫu số dương. Ta có $H = 0$ với $t \le 0$, $H = 1$ với $t \ge 1$, và $0 \le H \le 1$.

Lấy một bản đồ trơn $(U, \varphi)$ tại $p$ với $U \subseteq W$ và $\varphi(p) = \mathbf{0}$, và một $r > 0$ sao cho hình cầu đóng $\bar{B}_{2r}$ tâm $\mathbf{0}$ nằm trong $\varphi(U)$. Hàm
$$ b(\mathbf{x}) = H\Big( \frac{4r^2 - \lVert \mathbf{x} \rVert^2}{3r^2} \Big) $$
trơn trên $\mathbb{R}^n$, bằng $1$ khi $\lVert \mathbf{x} \rVert \le r$ và bằng $0$ khi $\lVert \mathbf{x} \rVert \ge 2r$. Đặt $\beta = b \circ \varphi$ trên $U$ và $\beta = 0$ bên ngoài $U$. Tập $K = \varphi^{-1}(\bar{B}_{2r})$ compact, vì nó là ảnh của một tập compact qua ánh xạ liên tục $\varphi^{-1}$. Vì $M$ Hausdorff nên $K$ đóng. Trên tập mở $U$, $\beta$ trơn vì nó là hợp của $b$ và bản đồ. Trên tập mở $M \setminus K$, $\beta = 0$. Hai tập mở này phủ $M$, nên $\beta$ trơn. Nó bằng $1$ trên tập mở $\varphi^{-1}(B_r)$ chứa $p$.
:::

::: lean lem:tgt-bump
:::

Đây là chỗ điều kiện Hausdorff của đa tạp có ý nghĩa cho giải tích. Trên đường thẳng có hai gốc, một hàm bướu tại một gốc không thể triệt tiêu gần gốc kia, và chứng minh không còn đúng.

::: proposition prop:tgt-local (Đạo hàm tại một điểm có tính địa phương) {lean="none: thư viện này có không gian tiếp xúc như không gian các đạo hàm tại một điểm, nhưng không có kết quả này"}
Cho $v \in T_pM$, và cho $f, g \in C^\infty(M)$ trùng nhau trên một lân cận của $p$. Khi đó $v(f) = v(g)$.
:::

::: proof
Đặt $h = f - g$. Hàm này bằng không trên một lân cận mở $W$ của $p$. Lấy $\beta$ như trong @lem:tgt-bump. Khi đó $\beta h = 0$ trên toàn $M$: trên $W$ vì $h = 0$, và bên ngoài $K \subseteq W$ vì $\beta = 0$. Vậy $0 = v(\beta h) = \beta(p) \, v(h) + h(p) \, v(\beta) = v(h)$, vì $\beta(p) = 1$ và $h(p) = 0$.
:::

Tính địa phương cho phép ta so sánh không gian tiếp xúc của $M$ và của một tập mở $U \ni p$. Tập mở $U$ là một đa tạp với các bản đồ của $M$ nằm trong $U$ (@prop:smf-open-subset).

::: proposition prop:tgt-open-subset (Không gian tiếp xúc của một tập con mở) {lean="none: thư viện này có không gian tiếp xúc như không gian các đạo hàm tại một điểm, nhưng không có kết quả này"}
Cho $U$ là một tập con mở của $M$ và $p \in U$. Ánh xạ $T_pU \to T_pM$ biến $v$ thành đạo hàm tại một điểm $f \mapsto v(f|_U)$ là một đẳng cấu không gian vectơ.
:::

::: proof
Ánh xạ $\iota(v) \colon f \mapsto v(f|_U)$ là một đạo hàm tại $p$, vì phép thu hẹp giữ tổng và tích. Ánh xạ $\iota$ tuyến tính. Ta dựng một ánh xạ ngược. Cố định một hàm bướu $\beta$ cho lân cận $U$ của $p$, như trong @lem:tgt-bump. Với $f \in C^\infty(U)$, đặt $\tilde{f}$ bằng $\beta f$ trên $U$ và bằng $0$ bên ngoài $U$. Như trong chứng minh của @lem:tgt-bump, $\tilde{f}$ trơn trên $M$, và nó trùng với $f$ gần $p$. Với $w \in T_pM$, đặt $\kappa(w)(f) = w(\tilde{f})$.

Đây là một đạo hàm tại một điểm. Các hàm $\widetilde{fg}$ và $\tilde{f}\tilde{g}$ trùng nhau gần $p$, nơi cả hai đều bằng $fg$. Theo @prop:tgt-local, $w(\widetilde{fg}) = w(\tilde{f}\tilde{g}) = f(p) \, w(\tilde{g}) + g(p) \, w(\tilde{f})$.

Hai ánh xạ này ngược nhau. Với $f \in C^\infty(M)$, $\iota(\kappa(w))(f) = w\big( (f|_U)^\sim \big) = w(f)$, vì $(f|_U)^\sim$ trùng với $f$ gần $p$. Với $f \in C^\infty(U)$, $\kappa(\iota(v))(f) = v(\tilde{f}|_U) = v(f)$, theo @prop:tgt-local trên đa tạp $U$.
:::

Từ đây ta đồng nhất $T_pU$ với $T_pM$ qua ánh xạ này. Một vectơ tiếp xúc tại $p$ tác động lên các hàm xác định gần $p$.

## Không gian tiếp xúc của không gian Euclid

Với $\mathbb{R}^n$ ta có thể tìm mọi đạo hàm tại một điểm. Công cụ là một công thức của Hadamard, viết một hàm thành giá trị của nó tại $\mathbf{a}$ cộng với một tổng các tọa độ $x^i - a^i$ nhân với các hàm trơn.

::: proposition prop:tgt-hadamard (Bổ đề Hadamard) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $U \subseteq \mathbb{R}^n$ là một hình cầu mở tâm $\mathbf{a}$, hoặc $\mathbb{R}^n$, và cho $f \in C^\infty(U)$. Tồn tại $g_1, \dots, g_n \in C^\infty(U)$ sao cho
$$ f(\mathbf{x}) = f(\mathbf{a}) + \sum_{i=1}^n (x^i - a^i) \, g_i(\mathbf{x}) \quad \text{với } \mathbf{x} \in U , \qquad g_i(\mathbf{a}) = \frac{\partial f}{\partial x^i}(\mathbf{a}) . $$ {#eq:tgt-hadamard}
:::

::: proof
Với $\mathbf{x} \in U$, đoạn thẳng từ $\mathbf{a}$ đến $\mathbf{x}$ nằm trong $U$. Theo định lý cơ bản của giải tích và quy tắc dây chuyền,
$$ f(\mathbf{x}) - f(\mathbf{a}) = \int_0^1 \frac{d}{dt} f\big( \mathbf{a} + t(\mathbf{x} - \mathbf{a}) \big) \, dt = \sum_{i=1}^n (x^i - a^i) \int_0^1 \frac{\partial f}{\partial x^i}\big( \mathbf{a} + t(\mathbf{x} - \mathbf{a}) \big) \, dt . $$
Đặt $g_i(\mathbf{x})$ là tích phân cuối. Tại $\mathbf{x} = \mathbf{a}$ hàm dưới dấu tích phân là hằng số $\partial_i f(\mathbf{a})$, nên $g_i(\mathbf{a}) = \partial_i f(\mathbf{a})$. Hàm dưới dấu tích phân trơn theo $(t, \mathbf{x})$, và các đạo hàm mọi cấp của nó theo $\mathbf{x}$ bị chặn trên $[0, 1] \times \bar{B}$ với mỗi hình cầu đóng $\bar{B} \subseteq U$. Vậy ta có thể lấy đạo hàm dưới dấu tích phân bao nhiêu lần tùy ý, theo @lem:tech-differentiate-under của N1 áp dụng cho từng biến một. Do đó $g_i$ trơn.
:::

Với $n = 1$ và $a = 0$, bổ đề nói rằng $f(x) = f(0) + x \, g(x)$ với $g(x) = \int_0^1 f'(tx) \, dt$, tức là $(f(x) - f(0))/x$ khi $x \ne 0$ và $f'(0)$ khi $x = 0$. Với $f = \cos$ ta được $g(x) = (\cos x - 1)/x$. Bổ đề Hadamard nói rằng thương này, khi được bổ sung giá trị tại $0$, là một hàm trơn.

::: theorem thm:tgt-basis (Không gian tiếp xúc của không gian Euclid) {lean="none: chứng minh cần bổ đề Hadamard, mà thư viện này chưa phát biểu"}
Cho $\mathbf{a} \in \mathbb{R}^n$. Các đạo hàm $\partial/\partial x^1|_{\mathbf{a}}, \dots, \partial/\partial x^n|_{\mathbf{a}}$ tạo thành một cơ sở của $T_{\mathbf{a}}\mathbb{R}^n$. Mỗi $v \in T_{\mathbf{a}}\mathbb{R}^n$ là đạo hàm theo hướng $D_{\mathbf{v}}|_{\mathbf{a}}$ theo vectơ $\mathbf{v} = \big( v(x^1), \dots, v(x^n) \big)$:
$$ v = \sum_{i=1}^n v(x^i) \, \frac{\partial}{\partial x^i}\Big|_{\mathbf{a}} . $$ {#eq:tgt-basis}
Vậy $\mathbf{v} \mapsto D_{\mathbf{v}}|_{\mathbf{a}}$ là một đẳng cấu $\mathbb{R}^n \to T_{\mathbf{a}}\mathbb{R}^n$, và $\dim T_{\mathbf{a}}\mathbb{R}^n = n$. Điều tương tự đúng cho $T_{\mathbf{a}}U$, với mỗi tập mở $U \ni \mathbf{a}$.
:::

::: proof
*Độc lập tuyến tính.* Áp dụng một tổ hợp $\sum_i c^i \, \partial/\partial x^i|_{\mathbf{a}}$ vào hàm tọa độ $x^j$. Kết quả là $c^j$. Vậy nếu tổ hợp bằng $0$ thì mọi $c^j$ đều bằng $0$.

*Hệ sinh.* Cho $v \in T_{\mathbf{a}}\mathbb{R}^n$ và $f \in C^\infty(\mathbb{R}^n)$. Viết $f$ như trong @eq:tgt-hadamard, với $U = \mathbb{R}^n$. Theo tính tuyến tính, @prop:tgt-constants và @eq:tgt-leibniz,
$$ v(f) = v\big( f(\mathbf{a}) \big) + \sum_{i=1}^n \Big( (a^i - a^i) \, v(g_i) + g_i(\mathbf{a}) \, v(x^i - a^i) \Big) = \sum_{i=1}^n v(x^i) \, \frac{\partial f}{\partial x^i}(\mathbf{a}) . $$
Đây là @eq:tgt-basis áp dụng cho $f$. Với một tập mở $U \ni \mathbf{a}$, dùng @prop:tgt-open-subset.
:::

Chứng minh cho thấy quy tắc tích làm việc ở đâu. Một đạo hàm tại một điểm triệt tiêu hằng số $f(\mathbf{a})$, và triệt tiêu các tích $(x^i - a^i)(g_i - g_i(\mathbf{a}))$ của hai hàm bằng không tại $\mathbf{a}$. Phần còn lại là phần bậc nhất của $f$, và đạo hàm tại một điểm phải tác động lên nó như một đạo hàm theo hướng. Bổ đề Hadamard cần $f$ trơn. Với các hàm thuộc lớp $C^k$ với $k$ hữu hạn, không gian các đạo hàm tại một điểm là vô hạn chiều, và định nghĩa sẽ không dùng được.

::: check chk:tgt-derivations
1. Những ánh xạ nào sau đây trên $C^\infty(\mathbb{R}^2)$ là đạo hàm tại $\mathbf{0}$: $f \mapsto \partial_1 f(\mathbf{0}) - 3\partial_2 f(\mathbf{0})$, $f \mapsto \partial_1 f(\mathbf{0}) + f(\mathbf{0})$, $f \mapsto \partial_1 \partial_2 f(\mathbf{0})$?
2. Cho $v \in T_{\mathbf{0}}\mathbb{R}^2$ với $v(x) = 2$ và $v(y) = -1$. Tính $v(e^x \cos y)$.
3. Tìm các hàm $g_1, g_2$ của @eq:tgt-hadamard với $f(x, y) = x^2 y$ và $\mathbf{a} = (1, 1)$.
:::
