---
title: Trường vectơ trên đa tạp
source: content/G4-manifolds/05-vector-fields-flows/01-vff-fields.md
source_hash: "e323de33"
translator: agent
reviewed_by: ""
---

Trong N2, một trường vectơ trên một tập mở $U$ của $\mathbb{R}^n$ là một ánh xạ $U \to \mathbb{R}^n$ (@def:vector-field): ta gắn vectơ $\mathbf{F}(\mathbf{p})$ vào điểm $\mathbf{p}$. Trên một đa tạp, vectơ tại $p$ phải nằm trong không gian tiếp xúc $T_pM$, và các không gian này khác nhau từ điểm này sang điểm khác. Phân thớ tiếp xúc $TM$ của @def:tgt-tangent-bundle gom chúng lại thành một đa tạp, nên một trường là một ánh xạ vào $TM$.

::: definition def:vff-vector-field (Trường vectơ)
Cho $M$ là một đa tạp trơn với phân thớ tiếp xúc $\pi \colon TM \to M$. Một **trường vectơ trên đa tạp** $M$ là một ánh xạ $X \colon M \to TM$ với $\pi \circ X = \mathrm{id}_M$. Như vậy $X$ gán cho mỗi điểm $p$ một vectơ tiếp xúc $X_p \in T_pM$. Nó là một **trường vectơ trơn** khi $X$ trơn với tư cách một ánh xạ giữa các đa tạp $M$ và $TM$. Các trường vectơ trơn trên $M$ tạo thành một không gian vectơ $\mathfrak{X}(M)$.
:::

::: lean def:vff-vector-field
:::

Tổng và tích với số được lấy tại từng điểm: $(X + Y)_p = X_p + Y_p$ và $(cX)_p = c X_p$. Ta cũng có thể nhân với một hàm trơn, $(fX)_p = f(p) X_p$. Một điểm với $X_p = 0$ là một không điểm của $X$. Một trường không có không điểm được gọi là không triệt tiêu tại điểm nào.

Trong một bản đồ $(U, (x^i))$, mỗi $X_p$ với $p \in U$ có các thành phần, theo @eq:tgt-components:
$$ X_p = \sum_{i=1}^n X^i(p) \, \frac{\partial}{\partial x^i}\Big|_p , \qquad X^i(p) = X_p(x^i) . $$ {#eq:vff-components}
Các hàm $X^i \colon U \to \mathbb{R}$ là các hàm thành phần của $X$ trong bản đồ đó. Trong bản đồ tự nhiên @eq:tgt-natural-chart của $TM$, biểu diễn địa phương của $X$ là $\mathbf{x} \mapsto (\mathbf{x}, X^1, \dots, X^n)$, với các thành phần được viết như các hàm của $\mathbf{x}$. Vậy $X$ trơn khi và chỉ khi các hàm thành phần của nó trơn trong mọi bản đồ của một tập bản đồ. Trên một tập mở của $\mathbb{R}^n$ với bản đồ đồng nhất, một trường vectơ trơn chính là một trường vectơ trơn của N2.

## Các ví dụ đầu tiên

::: example ex:vff-coordinate-fields (Trường tọa độ)
Cho $(U, (x^i))$ là một bản đồ trơn của $M$. Tập mở $U$ là một đa tạp, và $p \mapsto \partial/\partial x^i|_p$ là một trường vectơ trơn trên $U$, với các thành phần $X^j = \delta^j_i$ với $j = 1, \dots, n$. Đó là trường vectơ tọa độ $\partial/\partial x^i$. Mọi trường trên $U$ đều có dạng $X = \sum_i X^i \, \partial/\partial x^i$, theo @eq:vff-components. Một trường tọa độ chỉ sống trên $U$, và việc nó có mở rộng được ra ngoài $U$ hay không là một câu hỏi thật sự. Trên $S^2$, trường $\partial/\partial u^1$ của bản đồ $\varphi_N$ mở rộng thành một trường trơn trên toàn $S^2$, với giá trị $0$ tại cực bắc, như @exr:vff-stereographic-coordinate cho thấy.
:::

::: example ex:vff-circle (Trường quay của đường tròn)
Trên $S^1$, cho $\partial_\theta|_p$ là vận tốc tại $0$ của đường cong $t \mapsto (\cos(\theta + t), \sin(\theta + t))$, với $p = (\cos\theta, \sin\theta)$, như trong @ex:tgt-circle-bundle. Trong mỗi bản đồ góc, trường này là trường tọa độ $\partial/\partial\theta$, với thành phần $1$. Vậy $\partial_\theta$ là một trường vectơ trơn trên $S^1$ không có không điểm nào. Như một vectơ của $\mathbb{R}^2$, nó bằng $(-y, x)$ tại $(x, y)$, là trường trong hình (a) của @fig:vff-odd-sphere.
:::

Nhiều trường trên các đa tạp trong $\mathbb{R}^N$ đến từ các trường của $\mathbb{R}^N$. Cho $M \subseteq \mathbb{R}^N$ là một đa tạp con nhúng (@def:sie-embedded-submanifold). Theo @prop:sie-tangent-subspace, mỗi $T_pM$ là một không gian con của $T_p\mathbb{R}^N = \mathbb{R}^N$, là không gian các vận tốc của các đường cong trong $M$ đi qua $p$.

::: proposition prop:vff-restriction (Thu hẹp một trường của không gian bao quanh) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $M \subseteq \mathbb{R}^N$ là một đa tạp con nhúng, và cho $V \colon W \to \mathbb{R}^N$ là một trường vectơ trơn trên một tập mở $W \supseteq M$ sao cho $V(p) \in T_pM$ với mọi $p \in M$. Khi đó $p \mapsto V(p)$ là một trường vectơ trơn trên $M$.
:::

::: proof
Cho $\varphi$ là một bản đồ của $M$ với ánh xạ ngược $\psi = \varphi^{-1} \colon U' \to M \subseteq \mathbb{R}^N$. Khi đó $\psi$ trơn như một ánh xạ vào $\mathbb{R}^N$, và $d\psi$ biến $\partial/\partial u^i$ thành cột $\partial\psi/\partial u^i$ của $D\psi$. Các cột này là một cơ sở của $T_{\psi(\mathbf{u})}M$, nên $D\psi(\mathbf{u})$ có hạng $n$. Vectơ $V(\psi(\mathbf{u}))$ nằm trong không gian tiếp xúc này, nên $V(\psi(\mathbf{u})) = D\psi(\mathbf{u}) \, \mathbf{c}(\mathbf{u})$ với đúng một $\mathbf{c}(\mathbf{u}) \in \mathbb{R}^n$, cụ thể là
$$ \mathbf{c}(\mathbf{u}) = \big( D\psi^{\mathsf T} D\psi \big)^{-1} D\psi^{\mathsf T} \, V(\psi(\mathbf{u})) . $$
Ma trận $D\psi^{\mathsf T} D\psi$ khả nghịch, vì $D\psi$ có hạng $n$. Vậy $\mathbf{c}$ trơn, và các phần tử của nó là các hàm thành phần của trường trong bản đồ $\varphi$.
:::

::: example ex:vff-sphere-rotation (Trường quay của mặt cầu)
Cho $Z(x, y, z) = (-y, x, 0)$ trên $\mathbb{R}^3$. Tại $p \in S^2$ ta có $p \cdot Z(p) = -xy + yx = 0$, nên $Z(p)$ nằm trong $T_pS^2 = p^\perp$. Theo @prop:vff-restriction, $Z$ là một trường vectơ trơn trên $S^2$, là trường trong hình (a) của @fig:vff-opening. Độ dài của nó là $\sqrt{x^2 + y^2}$, nên các không điểm duy nhất của nó là hai cực $(0, 0, \pm 1)$. Tương tự, $X(x, y, z) = (0, -z, y)$ và $Y(x, y, z) = (z, 0, -x)$ là các trường trên $S^2$ làm quay mặt cầu quanh trục $x$ và trục $y$.
:::

::: example ex:vff-torus-fields (Các trường hằng trên mặt xuyến)
Cho $T^2$ là mặt xuyến tròn xoay @eq:smf-torus với các bản đồ góc của @ex:smf-torus. Hai bản đồ góc sai khác nhau một phép tịnh tiến một bội của $2\pi$ theo mỗi góc, có ma trận Jacobi là ma trận đơn vị. Vậy với các hằng số $a$ và $b$, trường $a \, \partial/\partial u + b \, \partial/\partial v$ là như nhau trong mọi bản đồ góc, và nó là một trường vectơ trơn trên $T^2$. Nó không có không điểm nào nếu $(a, b) \ne (0, 0)$. Hình (b) của @fig:vff-opening cho thấy trường hợp $a = 1$, $b = \frac12$. Như một vectơ của $\mathbb{R}^3$, nó bằng $a \, \mathbf{x}_u + b \, \mathbf{x}_v$.
:::

## Các trường không triệt tiêu trên mặt cầu lẻ chiều

Đường tròn và mặt xuyến mang những trường không có không điểm. Mọi mặt cầu có số chiều lẻ cũng vậy.

::: proposition prop:vff-odd-spheres (Mặt cầu lẻ chiều) {lean="none: thư viện này chưa phát biểu kết quả này"}
Trên $S^{2n - 1} \subseteq \mathbb{R}^{2n}$, trường
$$ X(x_1, x_2, \dots, x_{2n - 1}, x_{2n}) = (-x_2, x_1, \dots, -x_{2n}, x_{2n - 1}) $$ {#eq:vff-odd-field}
là một trường vectơ trơn với $\lVert X(p) \rVert = 1$ tại mỗi điểm. Nói riêng, nó không có không điểm nào.
:::

::: proof
Ánh xạ $X$ tuyến tính trên $\mathbb{R}^{2n}$, nên nó trơn. Tại $p \in S^{2n - 1}$, các số hạng của $p \cdot X(p)$ triệt tiêu nhau theo từng cặp, $-x_1 x_2 + x_2 x_1 = 0$, và cứ thế. Vậy $X(p) \in p^\perp = T_pS^{2n - 1}$, và ta áp dụng được @prop:vff-restriction. Độ dài của $X(p)$ bằng độ dài của $p$, tức là $1$.
:::

Với $z_k = x_{2k - 1} + i x_{2k}$, trường @eq:vff-odd-field là phép nhân với $i$ trên $\mathbb{C}^n$. Với $n = 1$, nó là trường quay của đường tròn. Với $n = 2$, nó là trường $(-x_2, x_1, -x_4, x_3)$ trên $S^3$, mà ta gọi là trường Hopf. Các đường cong của nó là các đường tròn $t \mapsto e^{it} z$, tức là các thớ của ánh xạ Hopf trong @prop:sie-hopf-map. @fig:vff-odd-sphere vẽ chúng qua phép chiếu nổi của $S^3$, trong đó chúng trở thành các đường tròn móc vào nhau.

::: figure fig:vff-odd-sphere {fig=g4-vff-odd-sphere width=1.0}
(a) Trường quay của $S^1$, trường hợp $n = 1$ của @eq:vff-odd-field. (b) Trường Hopf trên $S^3$, trường hợp $n = 2$, sau phép chiếu nổi từ $(0, 0, 0, 1)$ vào $\mathbb{R}^3$. Các mũi tên nằm dọc theo năm đường tròn $t \mapsto e^{it}z$. Mỗi cặp đường tròn trong số này móc vào nhau.
:::

Trên một mặt cầu chẵn chiều, ý tưởng này không dùng được, vì $\mathbb{R}^{2n + 1}$ có số chiều lẻ và không phải là một không gian phức. G3 đã chứng minh rằng mọi trường trên $S^2$ đều có một không điểm, mục cuối của chương này nhắc lại định lý đó, và Chương 10 chứng minh nó cho mọi mặt cầu chẵn chiều.

## Trường như phép lấy đạo hàm

Một vectơ tiếp xúc lấy đạo hàm các hàm tại một điểm. Một trường lấy đạo hàm chúng tại mọi điểm cùng một lúc. Với $f \in C^\infty(M)$, định nghĩa hàm
$$ (Xf)(p) = X_p f . $$ {#eq:vff-xf}
Trong một bản đồ, @eq:vff-components và định nghĩa của $\partial/\partial x^i$ cho $Xf = \sum_i X^i \, \partial \hat{f}/\partial x^i$, trong đó $\hat{f} = f \circ \varphi^{-1}$ và các đạo hàm riêng được tính tại $\varphi(p)$. Trên $S^2$, trường quay của @ex:vff-sphere-rotation áp dụng cho $f(x, y, z) = x$ cho $Zf = -y$. Khi một điểm $(\cos\theta, \sin\theta)$ của xích đạo quay tới $(\cos(\theta + t), \sin(\theta + t))$, tọa độ thứ nhất của nó có đạo hàm $-\sin\theta = -y$ tại $t = 0$.

::: proposition prop:vff-derivation (Trường là phép lấy đạo hàm) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X$ là một trường vectơ trơn trên $M$.

1. Với $f \in C^\infty(M)$, hàm $Xf$ trơn. Ánh xạ $f \mapsto Xf$ tuyến tính trên $C^\infty(M)$ và thỏa $X(fg) = f \, Xg + g \, Xf$.
2. Ngược lại, cho $D \colon C^\infty(M) \to C^\infty(M)$ tuyến tính với $D(fg) = f \, Dg + g \, Df$. Khi đó có đúng một trường vectơ trơn $X$ sao cho $Xf = Df$ với mọi $f$.
:::

::: proof
1. Trong một bản đồ, $Xf = \sum_i X^i \, \partial \hat{f}/\partial x^i$ là một tổng các tích của các hàm trơn. Quy tắc cho $fg$ chính là @eq:tgt-leibniz tại mỗi điểm.
2. Với $p \in M$, ánh xạ $X_p f = (Df)(p)$ tuyến tính và thỏa $X_p(fg) = f(p) X_p g + g(p) X_p f$. Vậy $X_p$ là một đạo hàm tại $p$, tức là một vectơ của $T_pM$. Điều này định nghĩa $X$, và nó là duy nhất vì $X_p f$ đã được cho với mỗi $f$. Để thấy $X$ trơn, lấy một bản đồ $(U, (x^i))$ và một điểm $q \in U$. Theo @lem:tgt-bump, có một $\beta \in C^\infty(M)$ có giá nằm trong $U$ và bằng $1$ trên một lân cận $U_0$ của $q$. Các hàm $\beta x^i$ mở rộng bằng $0$ thành các hàm trơn trên $M$. Với $p \in U_0$, hàm $\beta x^i$ trùng với $x^i$ gần $p$, nên theo @prop:tgt-local, thành phần $X^i(p) = X_p(x^i)$ bằng $X_p(\beta x^i) = D(\beta x^i)(p)$. Biểu thức này trơn theo $p$, nên các thành phần trơn gần $q$.
:::

Vậy ta có thể xem một trường trơn như một phép lấy đạo hàm của đại số $C^\infty(M)$, và ta viết cả hai là $X$. Cách nhìn này dẫn tới móc Lie của @sec:vff-bracket.

::: check chk:vff-fields
1. Trường $(x, y, z) \mapsto (y, -x, 1)$ có tiếp xúc với $S^2$ tại mọi điểm không? Còn $(x, y, z) \mapsto (-z, 0, x)$ thì sao?
2. Viết trường $\partial/\partial u$ của mặt xuyến @eq:smf-torus như một vectơ của $\mathbb{R}^3$, và tìm độ dài của nó.
3. Với trường $Z$ của @ex:vff-sphere-rotation và $f(x, y, z) = xy$, tính $Zf$.
:::
