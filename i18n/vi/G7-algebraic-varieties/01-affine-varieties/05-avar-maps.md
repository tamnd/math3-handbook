---
title: "Các ánh xạ đa thức"
source: content/G7-algebraic-varieties/01-affine-varieties/05-avar-maps.md
source_hash: "123fd248"
translator: agent
reviewed_by: ""
---

Ánh xạ $t \mapsto (t^2 - 1, t^3 - t)$ của @sec:avar-opening đi từ đường thẳng đến một đường cong, và các tọa độ của nó là các đa thức. Bây giờ ta nghiên cứu các ánh xạ như vậy giữa hai đa tạp afin bất kỳ, và chứng tỏ rằng chúng chính là các đồng cấu vành.

## Ánh xạ và kéo lùi

::: definition def:avar-polynomial-map (Ánh xạ đa thức và kéo lùi)
Cho $X \subseteq \mathbb{A}^n$ và $Y \subseteq \mathbb{A}^m$ là các đa tạp afin. Một **ánh xạ đa thức giữa các đa tạp** $\varphi : X \to Y$ là một ánh xạ có dạng
$$ \varphi(p) = (f_1(p), \dots, f_m(p)) , \qquad f_1, \dots, f_m \in k[X] , $$
sao cho $\varphi(p) \in Y$ với mọi $p \in X$. Với một hàm $g \in k[Y]$, hàm $\varphi^*g = g \circ \varphi$ trên $X$ là **kéo lùi của hàm** đã cho theo $\varphi$. Một ánh xạ đa thức là một đẳng cấu nếu nó có một ánh xạ ngược cũng là ánh xạ đa thức.
:::

::: lean def:avar-polynomial-map
:::

Hàm $\varphi^*g$ là $p \mapsto g(f_1(p), \dots, f_m(p))$, một đa thức theo các $f_i$, nên nó nằm trong $k[X]$. Ánh xạ $\varphi^* : k[Y] \to k[X]$ là một đồng cấu các $k$-đại số, vì tổng và tích của các hàm được lập tại từng điểm. Nó đi theo chiều ngược lại (@fig:avar-pullback): ánh xạ $\varphi$ mang các điểm từ $X$ đến $Y$, và $\varphi^*$ mang các hàm từ $Y$ đến $X$. Các hàm tọa độ $y_1, \dots, y_m$ của $Y$ có các kéo lùi $\varphi^*y_i = f_i$. Với một ánh xạ đa thức thứ hai $\psi : Y \to Z$,
$$ (\psi \circ \varphi)^* = \varphi^* \circ \psi^* . $$ {#eq:avar-composition}

::: figure fig:avar-pullback {fig=g7-avar-pullback width=0.95}
Ánh xạ $\varphi(t) = (t^2 - 1, t^3 - t)$ từ đường thẳng đến đường bậc ba có điểm nút $C$, và một hàm $g$ trên $C$. Kéo lùi $\varphi^*g$ là một hàm trên đường thẳng, có giá trị $g(\varphi(t))$ tại $t$. Các điểm đi từ trái sang phải, và $\varphi^*$ đưa các hàm từ phải sang trái.
:::

::: example ex:avar-first-maps (Ba ánh xạ)
1. Ánh xạ $\varphi : \mathbb{A}^1 \to V(y - x^2)$, $t \mapsto (t, t^2)$, có ánh xạ ngược $(x, y) \mapsto x$. Vậy parabol đẳng cấu với đường thẳng. Phép kéo lùi đưa $x$ đến $t$ và $y$ đến $t^2$, và nó là đẳng cấu $k[x, y]/(y - x^2) \cong k[t]$.
2. Phép chiếu $\varphi : V(xy - 1) \to \mathbb{A}^1$, $(x, y) \mapsto x$, có ảnh $\mathbb{A}^1 \setminus \{0\}$, không phải là tập đóng. Phép kéo lùi $k[x] \to k[x, y]/(xy - 1)$ là đơn ánh và không là toàn ánh.
3. Ánh xạ $\varphi : \mathbb{A}^2 \to \mathbb{A}^2$, $(a, b) \mapsto (a, ab)$, ép đường thẳng $a = 0$ vào gốc tọa độ. Ảnh của nó là tập các điểm $(c, d)$ với $c \neq 0$, cùng với $(0, 0)$. Tập này không mở cũng không đóng. Phép kéo lùi đưa $x$ đến $x$ và $y$ đến $xy$, và nó là đơn ánh.
:::

Một ánh xạ đa thức là liên tục. Với một iđêan $J$ của $k[Y]$, một điểm $p$ nằm trong $\varphi^{-1}(V(J))$ khi và chỉ khi $g(\varphi(p)) = 0$ với mọi $g \in J$, nên
$$ \varphi^{-1}(V(J)) = V(\varphi^*(J)) . $$ {#eq:avar-preimage}
Một hệ quả là bao đóng của $\varphi(X)$ là bất khả quy khi $X$ là bất khả quy. Thật vậy, cho $\overline{\varphi(X)} = Z_1 \cup Z_2$ với các tập đóng $Z_i$. Khi đó $X = \varphi^{-1}(Z_1) \cup \varphi^{-1}(Z_2)$, nên một trong các nghịch ảnh là $X$. Khi đó $\varphi(X)$ nằm trong $Z_i$ này, và bao đóng của nó cũng vậy.

## Ánh xạ là đồng cấu

::: theorem thm:avar-pullback (Ánh xạ đa thức và đồng cấu) {lean="none: Mathlib has no polynomial maps between affine varieties as sets of points, so the bijection with the homomorphisms of coordinate rings has no statement there"}
Cho $X$ và $Y$ là các đa tạp afin. Ánh xạ $\varphi \mapsto \varphi^*$ là một song ánh từ các ánh xạ đa thức $X \to Y$ đến các đồng cấu $k$-đại số $k[Y] \to k[X]$. Một ánh xạ đa thức $\varphi$ là một đẳng cấu khi và chỉ khi $\varphi^*$ là một đẳng cấu.
:::

::: proof
Cho $Y \subseteq \mathbb{A}^m$ với các hàm tọa độ $y_1, \dots, y_m$. Chúng sinh ra $k[Y]$ như một $k$-đại số.

*Đơn ánh.* Các tọa độ của $\varphi$ là các hàm $\varphi^*y_i$. Vậy $\varphi^*$ xác định $\varphi$.

*Toàn ánh.* Cho $\alpha : k[Y] \to k[X]$ là một đồng cấu $k$-đại số, và đặt $f_i = \alpha(y_i)$. Xét ánh xạ $\varphi : X \to \mathbb{A}^m$ với $\varphi(p) = (f_1(p), \dots, f_m(p))$. Ta chứng tỏ rằng $\varphi(X) \subseteq Y$. Cho $G \in k[y_1, \dots, y_m]$ là một đa thức trong $I(Y)$. Khi đó $G(y_1, \dots, y_m) = 0$ trong $k[Y]$. Vì $\alpha$ là một đồng cấu $k$-đại số,
$$ G(f_1, \dots, f_m) = \alpha(G(y_1, \dots, y_m)) = \alpha(0) = 0 \quad \text{trong } k[X] . $$
Vậy $G(\varphi(p)) = 0$ với mỗi $p \in X$ và mỗi $G \in I(Y)$, nghĩa là $\varphi(p) \in V(I(Y)) = Y$. Vì thế $\varphi$ là một ánh xạ đa thức $X \to Y$. Các đồng cấu $\varphi^*$ và $\alpha$ trùng nhau trên các phần tử sinh $y_i$, nên $\varphi^* = \alpha$.

*Đẳng cấu.* Nếu $\psi$ là một ánh xạ ngược đa thức của $\varphi$ thì @eq:avar-composition cho thấy $\psi^*$ là ánh xạ ngược của $\varphi^*$. Ngược lại, cho $\varphi^*$ là một đẳng cấu. Ánh xạ ngược $k[X] \to k[Y]$ của nó là $\psi^*$ với một ánh xạ đa thức $\psi : Y \to X$. Khi đó $(\psi \circ \varphi)^* = \varphi^* \circ \psi^*$ là ánh xạ đồng nhất, cũng là kéo lùi của ánh xạ đồng nhất của $X$. Theo tính đơn ánh, $\psi \circ \varphi$ là ánh xạ đồng nhất của $X$. Tương tự $\varphi \circ \psi$ là ánh xạ đồng nhất của $Y$.
:::

Trên các điểm, định lý đọc như sau. Với $p \in X$ và $g \in k[Y]$ ta có $(\varphi^*g)(p) = g(\varphi(p))$, nên
$$ (\varphi^*)^{-1}(\mathfrak{m}_p) = \mathfrak{m}_{\varphi(p)} . $$ {#eq:avar-point-map}
Vậy $\varphi$ là hạn chế của ánh xạ $\operatorname{Spec} k[X] \to \operatorname{Spec} k[Y]$ của A7, @prop:prsp-functorial, trên các điểm đóng.

Vậy các đa tạp đẳng cấu có các vành tọa độ đẳng cấu, với mọi cách nhúng vào các không gian afin. Những vành nào xuất hiện? Mọi $k$-đại số hữu hạn sinh $A$ không có phần tử lũy linh nào ngoài $0$ là vành tọa độ của một đa tạp (A7, @sec:nlst-strong): viết $A \cong k[x_1, \dots, x_n]/J$ với một iđêan căn $J$, và lấy $V(J)$.

## Đọc một ánh xạ từ kéo lùi của nó

Một ánh xạ đa thức $\varphi : X \to Y$ được gọi là trội nếu $\varphi(X)$ trù mật trong $Y$. Phép chiếu từ hypebol xuống đường thẳng là trội và không là toàn ánh.

::: proposition prop:avar-pullback-properties (Kéo lùi đơn ánh và toàn ánh) {lean="none: Mathlib has no polynomial maps between affine varieties as sets of points, so the closure of the image and closed embeddings have no statement there"}
Cho $\varphi : X \to Y$ là một ánh xạ đa thức giữa các đa tạp afin.

1. Bao đóng của $\varphi(X)$ trong $Y$ là $V(\ker \varphi^*)$. Vậy $\varphi$ là trội khi và chỉ khi $\varphi^*$ là đơn ánh.
2. $\varphi$ là một đẳng cấu từ $X$ lên một đa tạp con đóng của $Y$ khi và chỉ khi $\varphi^*$ là toàn ánh.
:::

::: proof
1. Một hàm $g \in k[Y]$ triệt tiêu trên $\varphi(X)$ khi và chỉ khi $\varphi^*g = g \circ \varphi$ bằng $0$. Vậy $I_Y(\varphi(X)) = \ker \varphi^*$, và bao đóng là $V(\ker \varphi^*)$ như trong @eq:avar-closure. Nó là $Y$ khi và chỉ khi $\ker\varphi^* \subseteq I_Y(Y) = 0$.
2. Phần này là @exr:avar-pullback-onto. Chứng minh ở đó dùng @thm:avar-pullback.
:::

::: example ex:avar-cusp (Một song ánh không phải là đẳng cấu)
Cho $\varphi : \mathbb{A}^1 \to \mathbb{A}^2$, $\varphi(t) = (t^2, t^3)$. Ảnh là đường bậc ba có điểm lùi $Y = V(y^2 - x^3)$ (@fig:avar-cusp): nếu $b^2 = a^3$ với $a \neq 0$ thì $t = b/a$ thỏa mãn $t^2 = a$ và $t^3 = b$, còn nếu $a = 0$ thì $b = 0$ và $t = 0$. Cùng phép tính đó cho thấy $\varphi : \mathbb{A}^1 \to Y$ là một song ánh. Nó đúng với mọi đặc số.

Phép kéo lùi $k[Y] \to k[t]$ là đơn ánh, vì $\varphi$ là toàn ánh. Ảnh của nó là
$$ k[t^2, t^3] = \{ g \in k[t] : \text{hệ số của } t \text{ trong } g \text{ bằng } 0 \} . $$ {#eq:avar-cusp-ring}
Thật vậy, các tích của $t^2$ và $t^3$ có bậc $0$ hoặc ít nhất $2$, và mọi số mũ $n \geq 2$ là $2i + 3j$ với $i, j \geq 0$. Vậy $k[t^2, t^3]$ không có phần tử nào có bậc $1$. Phép kéo lùi không là toàn ánh, và theo @prop:avar-pullback-properties $\varphi$ không phải là một đẳng cấu.

Cũng không có đẳng cấu nào khác giữa $Y$ và $\mathbb{A}^1$. Vành $k[t]$ là đóng nguyên. Vành $k[t^2, t^3]$ thì không, vì $t = t^3/t^2$ là một nghiệm của $z^2 - t^2$ và không nằm trong vành (A7, @exr:intx-cusp).
:::

::: figure fig:avar-cusp {fig=g7-avar-cusp width=0.9}
Ánh xạ $t \mapsto (t^2, t^3)$ từ đường thẳng đến đường cong $y^2 = x^3$. Mỗi điểm của đường cong đến từ một giá trị của $t$. Tại $t = 0$ cả hai tọa độ có đạo hàm $0$, và đường cong có một điểm nhọn.
:::

Ánh xạ của ví dụ này thậm chí là một phép đồng phôi, vì cả hai không gian có tôpô đối hữu hạn (@sec:avar-dictionary). Vậy một đa tạp không chỉ là một không gian tôpô: nó là một không gian cùng với các hàm của nó.

::: example ex:avar-frobenius (Ánh xạ Frobenius)
Cho $k$ có đặc số $p > 0$. Ánh xạ $\Phi : \mathbb{A}^1 \to \mathbb{A}^1$, $\Phi(a) = a^p$, là một song ánh. Nó là đơn ánh, vì $a^p - b^p = (a - b)^p$, và là toàn ánh, vì $k$ đóng đại số. Phép kéo lùi $k[x] \to k[x]$ đưa $x$ đến $x^p$, và ảnh của nó là $k[x^p]$. Vậy $\Phi$ không phải là một đẳng cấu.
:::

::: check chk:avar-maps
1. Tìm ánh xạ đa thức $\varphi : \mathbb{A}^1 \to \mathbb{A}^2$ có kéo lùi đưa $x$ đến $t + 1$ và $y$ đến $t^2$. Tìm phương trình của ảnh của nó.
2. Chứng tỏ rằng $(x, y) \mapsto (x, y + x^2)$ là một đẳng cấu từ $\mathbb{A}^2$ đến $\mathbb{A}^2$.
3. Cho $\varphi : \mathbb{A}^2 \to \mathbb{A}^2$ là $(a, b) \mapsto (a + b, \, a^2 + 2ab + b^2)$. Tìm hạt nhân của $\varphi^*$ và bao đóng của ảnh.
:::
