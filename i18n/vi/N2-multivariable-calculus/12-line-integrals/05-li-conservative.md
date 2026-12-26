---
title: Trường bảo toàn
source: content/N2-multivariable-calculus/12-line-integrals/05-li-conservative.md
source_hash: "c9fc3e1f"
translator: agent
reviewed_by: ""
---

Mục này hỏi những trường nào là gradient. Mọi gradient đều vượt qua một phép thử bằng các đạo hàm riêng, và trên một tập không có lỗ, mọi trường vượt qua phép thử đều là một gradient. Mục tiếp theo đưa ra một trường vượt qua phép thử trên một tập có một lỗ nhưng không phải là một gradient.

## Hàm thế và tính độc lập với đường đi

::: definition def:conservative-field (Trường bảo toàn)
Cho $U \subseteq \mathbb{R}^n$ mở và cho $\mathbf{F} \colon U \to \mathbb{R}^n$ liên tục. Trường $\mathbf{F}$ là một **trường bảo toàn** nếu có một hàm $f \colon U \to \mathbb{R}$ thuộc lớp $C^1$ với $\nabla f = \mathbf{F}$ trên $U$. Một hàm $f$ như vậy là một **hàm thế** của $\mathbf{F}$, gọi tắt là một thế. Ta cũng nói $\mathbf{F}$ là một trường gradient.
:::

::: lean def:conservative-field
:::

Nếu $f$ là một hàm thế thì $f + c$ cũng vậy, với mỗi hằng số $c$. Trên một tập mở liên thông đường, không có hàm thế nào khác. Nếu $f$ và $g$ là các hàm thế, thì $\nabla(f - g) = \mathbf{0}$, và theo @thm:gradient-theorem, $f - g$ có cùng giá trị tại hai đầu của mỗi đường cong trơn từng khúc trong $U$. Bổ đề tiếp theo cho một đường cong như vậy giữa hai điểm bất kỳ.

::: lemma lem:li-polygonal (Đường gấp khúc)
Cho $U \subseteq \mathbb{R}^n$ mở và liên thông đường. Khi đó hai điểm bất kỳ của $U$ được nối bởi một đường gấp khúc trong $U$, gồm hữu hạn đoạn thẳng.
:::

::: proof
Cho $\mathbf{p}, \mathbf{q} \in U$ và cho $\boldsymbol{\gamma} \colon [0, 1] \to U$ là một đường đi từ $\mathbf{p}$ đến $\mathbf{q}$ (@def:path-connected). Gọi $S$ là tập các $s \in [0, 1]$ sao cho $\boldsymbol{\gamma}(s)$ được nối với $\mathbf{p}$ bởi một đường gấp khúc trong $U$. Khi đó $0 \in S$. Đặt $s^* = \sup S$.

Điểm $\boldsymbol{\gamma}(s^*)$ nằm trong tập mở $U$, nên một quả cầu $B = B(\boldsymbol{\gamma}(s^*), r)$ nằm trong $U$. Vì $\boldsymbol{\gamma}$ liên tục, có $\delta > 0$ với $\boldsymbol{\gamma}(s) \in B$ với mọi $s \in [0, 1]$ thỏa $|s - s^*| < \delta$. Theo định nghĩa của cận trên đúng, có $s_1 \in S$ với $s_1 > s^* - \delta$, nên $\boldsymbol{\gamma}(s_1) \in B$. Bây giờ cho $s \in [0, 1]$ với $|s - s^*| < \delta$. Đi dọc theo một đường gấp khúc từ $\mathbf{p}$ đến $\boldsymbol{\gamma}(s_1)$, rồi dọc theo đoạn thẳng từ $\boldsymbol{\gamma}(s_1)$ đến $\boldsymbol{\gamma}(s)$. Đoạn thẳng nằm trong quả cầu $B$, vì một quả cầu là lồi, và do đó nằm trong $U$. Vậy $s \in S$.

Nếu $s^* < 1$, điều này cho các điểm của $S$ lớn hơn $s^*$, vô lý. Vậy $s^* = 1$, và lập luận với $s = 1$ cho thấy $1 \in S$. Vậy $\mathbf{q} = \boldsymbol{\gamma}(1)$ được nối với $\mathbf{p}$ bởi một đường gấp khúc trong $U$.
:::

::: lean lem:li-polygonal
:::

Một trường $\mathbf{F}$ trên $U$ có tích phân đường độc lập với đường đi nếu $\int_{\boldsymbol{\gamma}_1} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}_2} \mathbf{F} \cdot d\mathbf{r}$ với mọi hai đường cong trơn từng khúc $\boldsymbol{\gamma}_1$ và $\boldsymbol{\gamma}_2$ trong $U$ có cùng điểm đầu và cùng điểm cuối.

::: theorem thm:conservative-iff-path-independent (Trường bảo toàn và tính độc lập với đường đi) {lean="none: thư viện này chỉ có việc phát biểu 1 kéo theo các phát biểu 2 và 3, cho đường cong lớp C^1, chưa có chiều ngược lại"}
Cho $U \subseteq \mathbb{R}^n$ mở và liên thông đường, và cho $\mathbf{F} \colon U \to \mathbb{R}^n$ liên tục. Ba mệnh đề sau là tương đương.

1. $\mathbf{F}$ bảo toàn.
2. $\mathbf{F}$ có tích phân đường độc lập với đường đi trong $U$.
3. $\oint_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = 0$ với mỗi đường cong đóng trơn từng khúc $\boldsymbol{\gamma}$ trong $U$.
:::

::: proof
1 kéo theo 2. Đây là @thm:gradient-theorem: cả hai tích phân đều bằng $f(\text{cuối}) - f(\text{đầu})$.

2 kéo theo 3. Một đường cong đóng $\boldsymbol{\gamma}$ từ $\mathbf{p}$ đến $\mathbf{p}$ có cùng hai đầu với đường cong hằng tại $\mathbf{p}$, có vận tốc bằng $\mathbf{0}$. Vậy tích phân đường của nó bằng 0.

3 kéo theo 2. Cho $\boldsymbol{\gamma}_1$ và $\boldsymbol{\gamma}_2$ chạy từ $\mathbf{p}$ đến $\mathbf{q}$. Đường cong nối $\boldsymbol{\gamma}_1 + (-\boldsymbol{\gamma}_2)$ là đóng. Theo @prop:li-rules và @thm:line-integral-reparametrization, tích phân đường của nó là $\int_{\boldsymbol{\gamma}_1} \mathbf{F} \cdot d\mathbf{r} - \int_{\boldsymbol{\gamma}_2} \mathbf{F} \cdot d\mathbf{r}$, và theo 3 nó bằng 0.

2 kéo theo 1. Cố định một điểm $\mathbf{x}_0 \in U$. Với $\mathbf{x} \in U$, đặt
$$ f(\mathbf{x}) = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} , $$ {#eq:li-potential-path}
trong đó $\boldsymbol{\gamma}$ là một đường cong trơn từng khúc bất kỳ trong $U$ từ $\mathbf{x}_0$ đến $\mathbf{x}$. Một đường cong như vậy tồn tại theo @lem:li-polygonal, và theo 2 giá trị không phụ thuộc vào cách chọn. Ta chứng tỏ rằng $\partial f / \partial x_i = F_i$.

Cho $\mathbf{x} \in U$ và chọn $r > 0$ với $B(\mathbf{x}, r) \subseteq U$. Với $0 < |h| < r$, đoạn thẳng $\boldsymbol{\sigma}(t) = \mathbf{x} + t h \mathbf{e}_i$, $0 \le t \le 1$, nằm trong quả cầu. Một đường cong từ $\mathbf{x}_0$ đến $\mathbf{x}$, tiếp theo là $\boldsymbol{\sigma}$, chạy từ $\mathbf{x}_0$ đến $\mathbf{x} + h\mathbf{e}_i$. Vậy
$$ f(\mathbf{x} + h \mathbf{e}_i) - f(\mathbf{x}) = \int_{\boldsymbol{\sigma}} \mathbf{F} \cdot d\mathbf{r} = \int_0^1 \mathbf{F}(\mathbf{x} + t h \mathbf{e}_i) \cdot h \mathbf{e}_i \, dt = h \int_0^1 F_i(\mathbf{x} + t h \mathbf{e}_i) \, dt . $$
Cho $\varepsilon > 0$. Vì $F_i$ liên tục tại $\mathbf{x}$, có $\delta \in (0, r)$ với $|F_i(\mathbf{y}) - F_i(\mathbf{x})| < \varepsilon$ khi $\lVert \mathbf{y} - \mathbf{x} \rVert < \delta$. Với $0 < |h| < \delta$ ta được
$$ \Big| \frac{f(\mathbf{x} + h\mathbf{e}_i) - f(\mathbf{x})}{h} - F_i(\mathbf{x}) \Big| = \Big| \int_0^1 \big( F_i(\mathbf{x} + t h \mathbf{e}_i) - F_i(\mathbf{x}) \big) \, dt \Big| \le \varepsilon . $$
Vậy $\partial f / \partial x_i (\mathbf{x}) = F_i(\mathbf{x})$. Các đạo hàm riêng của $f$ liên tục, nên $f$ thuộc lớp $C^1$ (@def:class-c1-rn), và $\nabla f = \mathbf{F}$.
:::

Chứng minh “2 kéo theo 1” là chứng minh của định lý cơ bản thứ nhất (@thm:ftc-first) trong nhiều biến. @fig:li-path-independence so sánh một trường có tích phân đường độc lập với đường đi với một trường không có tính chất đó.

::: figure fig:li-path-independence {fig=n2-path-independence width=0.9}
Hai đường cong từ $O = (0, 0)$ đến $P = (1, 2)$: đoạn thẳng $\boldsymbol{\gamma}_1$, và đường đi $\boldsymbol{\gamma}_2$ dọc theo trục $x$ đến $(1, 0)$ rồi đi lên. Ở bên trái, $\mathbf{F} = (y, x)$, gradient của $xy$, và cả hai tích phân đường đều bằng $2$. Ở bên phải, $\mathbf{F} = (-y, x)$, và tích phân đường dọc theo $\boldsymbol{\gamma}_1$ bằng $0$, nhưng dọc theo $\boldsymbol{\gamma}_2$ nó bằng $2$.
:::

## Phép thử bằng các đạo hàm riêng

Nếu $\mathbf{F} = \nabla f$ thuộc lớp $C^1$, thì $f$ thuộc lớp $C^2$, và định lý Schwarz (@thm:schwarz) cho
$$ \frac{\partial F_j}{\partial x_i} = \frac{\partial^2 f}{\partial x_i \, \partial x_j} = \frac{\partial^2 f}{\partial x_j \, \partial x_i} = \frac{\partial F_i}{\partial x_j} . $$
Đây là một phép thử mà ta có thể áp dụng mà không cần biết $f$.

::: definition def:closed-field (Trường đóng)
Cho $U \subseteq \mathbb{R}^n$ mở. Một trường vectơ $\mathbf{F} \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$ là một **trường đóng** nếu
$$ \frac{\partial F_i}{\partial x_j} = \frac{\partial F_j}{\partial x_i} \quad \text{trên } U \text{ với mọi } i, j . $$ {#eq:li-closed}
Trong mặt phẳng, với $\mathbf{F} = (P, Q)$, điều kiện là $\partial P / \partial y = \partial Q / \partial x$.
:::

::: lean def:closed-field
:::

::: proposition prop:li-conservative-closed (Trường bảo toàn là trường đóng)
Một trường bảo toàn thuộc lớp $C^1$ là trường đóng.
:::

::: proof
Đây là phép tính trước @def:closed-field.
:::

::: lean prop:li-conservative-closed
:::

Tên gọi “đóng” đến từ ngôn ngữ của các dạng vi phân, mà N3 sẽ giới thiệu, và không liên quan gì đến tập đóng. Trong $\mathbb{R}^3$, với $\mathbf{F} = (P, Q, R)$, có ba điều kiện: $\partial P / \partial y = \partial Q / \partial x$, $\partial P / \partial z = \partial R / \partial x$ và $\partial Q / \partial z = \partial R / \partial y$.

::: example ex:li-test (Dùng phép thử)
Trường quay $(-y, x)$ có $\partial P / \partial y = -1$ và $\partial Q / \partial x = 1$. Nó không đóng, nên nó không bảo toàn. Điều này phù hợp với @fig:li-path-independence và với giá trị $2\pi$ quanh đường tròn trong @ex:li-circle.

Trường $\mathbf{F}(x, y, z) = (yz, \, xz + 2y, \, xy)$ trên $\mathbb{R}^3$ là đóng: $\partial P / \partial y = z = \partial Q / \partial x$, $\partial P / \partial z = y = \partial R / \partial x$ và $\partial Q / \partial z = x = \partial R / \partial y$. Để tìm một hàm thế, lấy tích phân $P$ theo $x$: $f = xyz + g(y, z)$. Khi đó $\partial f / \partial y = xz + \partial g / \partial y$ phải bằng $xz + 2y$, nên $g = y^2 + k(z)$. Rồi $\partial f / \partial z = xy + k'(z)$ phải bằng $xy$, nên $k$ là một hằng số. Vậy $f(x, y, z) = xyz + y^2$ là một hàm thế.
:::

## Tập hình sao

Chiều ngược lại của @prop:li-conservative-closed đúng trên các tập không có lỗ. Lớp đơn giản nhất của các tập như vậy là lớp sau đây.

::: definition def:star-shaped (Tập hình sao)
Một tập $U \subseteq \mathbb{R}^n$ là **hình sao** đối với một điểm $\mathbf{c} \in U$ nếu đoạn thẳng từ $\mathbf{c}$ đến $\mathbf{x}$ nằm trong $U$ với mỗi $\mathbf{x} \in U$.
:::

::: lean def:star-shaped
:::

Một [[convex-set|tập lồi]] là hình sao đối với mỗi điểm của nó. Vậy các quả cầu, các hộp và $\mathbb{R}^n$ là hình sao. Mặt phẳng bỏ đi một nửa đường thẳng, chẳng hạn $\mathbb{R}^2 \setminus \{(x, 0) : x \le 0\}$, là hình sao đối với $(1, 0)$ nhưng không lồi. Một hình vành khăn không phải là hình sao (@fig:li-star-shaped).

::: figure fig:li-star-shaped {fig=n2-star-shaped width=0.85}
(a) Phần trong của một ngôi sao năm cánh là hình sao đối với tâm $\mathbf{c}$ của nó: đoạn thẳng từ $\mathbf{c}$ đến mỗi điểm của ngôi sao nằm trong ngôi sao. Nó không lồi. (b) Một hình vành khăn không phải là hình sao. Với mỗi điểm $\mathbf{c}$ của hình vành khăn, có một điểm $\mathbf{x}$ ở phía bên kia của lỗ, và đoạn thẳng từ $\mathbf{c}$ đến $\mathbf{x}$ đi qua lỗ.
:::

Chứng minh của chiều ngược lại lấy đạo hàm một tích phân dọc theo các đoạn thẳng xuất phát từ $\mathbf{c}$ theo điểm cuối, một biến không phải là biến lấy tích phân.

::: lemma lem:li-differentiate-under (Lấy đạo hàm dưới dấu tích phân) {lean="none: chứng minh cần một cận của đạo hàm riêng gần mỗi điểm, suy ra từ tính liên tục của nó, và chứng minh này dài"}
Cho $V \subseteq \mathbb{R}^n$ mở và cho $\varphi \colon [0, 1] \times V \to \mathbb{R}$ liên tục. Giả sử đạo hàm riêng $\partial \varphi / \partial x_i$ theo tọa độ thứ $i$ của $\mathbf{x} \in V$ tồn tại và liên tục trên $[0, 1] \times V$. Khi đó $h(\mathbf{x}) = \int_0^1 \varphi(t, \mathbf{x}) \, dt$ có đạo hàm riêng
$$ \frac{\partial h}{\partial x_i}(\mathbf{x}) = \int_0^1 \frac{\partial \varphi}{\partial x_i}(t, \mathbf{x}) \, dt , $$ {#eq:li-differentiate-under}
và đây là một hàm liên tục của $\mathbf{x}$ trên $V$.
:::

::: proof
Cố định $\mathbf{x} \in V$ và chọn $r > 0$ sao cho quả cầu đóng $\bar B$ bán kính $r$ quanh $\mathbf{x}$ nằm trong $V$. Tập $K = [0, 1] \times \bar B$ đóng và bị chặn trong $\mathbb{R}^{n+1}$, nên $\psi = \partial \varphi / \partial x_i$ liên tục đều trên $K$ theo @thm:uniform-continuity-rn. Cho $\varepsilon > 0$. Có $\delta \in (0, r)$ sao cho $|\psi(t, \mathbf{y}) - \psi(t, \mathbf{x})| < \varepsilon$ với mọi $t \in [0, 1]$ và mọi $\mathbf{y}$ thỏa $\lVert \mathbf{y} - \mathbf{x} \rVert < \delta$. Số $\delta$ này không phụ thuộc vào $t$.

Cho $0 < |s| < \delta$ và cố định $t$. Hàm $u \mapsto \varphi(t, \mathbf{x} + u \mathbf{e}_i)$ khả vi trên một khoảng chứa $0$ và $s$, với đạo hàm $\psi(t, \mathbf{x} + u \mathbf{e}_i)$. Theo định lý giá trị trung bình (@thm:mean-value), có một số $u$ nằm giữa 0 và $s$ với
$$ \frac{\varphi(t, \mathbf{x} + s\mathbf{e}_i) - \varphi(t, \mathbf{x})}{s} = \psi(t, \mathbf{x} + u \mathbf{e}_i) . $$
Vì $|u| < \delta$, vế phải khác $\psi(t, \mathbf{x})$ ít hơn $\varepsilon$. Điều này đúng với mỗi $t$. Vế trái và $\psi(t, \mathbf{x})$ liên tục theo $t$, nên ta có thể lấy tích phân trên $[0, 1]$ và được
$$ \Big| \frac{h(\mathbf{x} + s\mathbf{e}_i) - h(\mathbf{x})}{s} - \int_0^1 \psi(t, \mathbf{x}) \, dt \Big| \le \varepsilon . $$
Điều này chứng minh @eq:li-differentiate-under. Về tính liên tục, $\big| \int_0^1 \psi(t, \mathbf{y}) \, dt - \int_0^1 \psi(t, \mathbf{x}) \, dt \big| \le \varepsilon$ khi $\lVert \mathbf{y} - \mathbf{x} \rVert < \delta$, với cùng cách chọn $\delta$.
:::

::: theorem thm:poincare-lemma (Trường đóng trên tập hình sao) {lean="none: chứng minh cần phép lấy đạo hàm dưới dấu tích phân, mà thư viện này chưa phát biểu"}
Cho $U \subseteq \mathbb{R}^n$ mở và hình sao đối với $\mathbf{c}$, và cho $\mathbf{F} \colon U \to \mathbb{R}^n$ là một trường đóng. Khi đó $\mathbf{F}$ bảo toàn, và
$$ f(\mathbf{x}) = \int_0^1 \mathbf{F}\big( \mathbf{c} + t(\mathbf{x} - \mathbf{c}) \big) \cdot (\mathbf{x} - \mathbf{c}) \, dt $$ {#eq:li-poincare}
là một hàm thế. Nó là tích phân đường của $\mathbf{F}$ dọc theo đoạn thẳng từ $\mathbf{c}$ đến $\mathbf{x}$.
:::

::: proof
Sau một phép tịnh tiến, ta có thể lấy $\mathbf{c} = \mathbf{0}$. Khi đó $t\mathbf{x} \in U$ với $\mathbf{x} \in U$ và $0 \le t \le 1$, và
$$ f(\mathbf{x}) = \int_0^1 \varphi(t, \mathbf{x}) \, dt , \qquad \varphi(t, \mathbf{x}) = \sum_{j=1}^n F_j(t\mathbf{x}) \, x_j . $$
Hàm $\varphi$ liên tục trên $[0, 1] \times U$. Theo quy tắc dây chuyền và quy tắc tích, đạo hàm riêng của nó theo $x_i$ là
$$ \frac{\partial \varphi}{\partial x_i}(t, \mathbf{x}) = \sum_{j=1}^n t \, \frac{\partial F_j}{\partial x_i}(t\mathbf{x}) \, x_j + F_i(t\mathbf{x}) , $$
hàm này liên tục trên $[0, 1] \times U$. Bây giờ ta dùng giả thiết $\mathbf{F}$ đóng: $\partial F_j / \partial x_i = \partial F_i / \partial x_j$. Vậy
$$ \frac{\partial \varphi}{\partial x_i}(t, \mathbf{x}) = F_i(t\mathbf{x}) + t \sum_{j=1}^n \frac{\partial F_i}{\partial x_j}(t\mathbf{x}) \, x_j = \frac{d}{dt} \big( t \, F_i(t\mathbf{x}) \big) , $$
trong đó bước cuối là quy tắc tích và quy tắc dây chuyền theo $t$. Theo @lem:li-differentiate-under và định lý cơ bản thứ hai (@thm:ftc-second),
$$ \frac{\partial f}{\partial x_i}(\mathbf{x}) = \int_0^1 \frac{d}{dt} \big( t \, F_i(t\mathbf{x}) \big) \, dt = 1 \cdot F_i(\mathbf{x}) - 0 \cdot F_i(\mathbf{0}) = F_i(\mathbf{x}) . $$
Bổ đề cũng nói rằng các đạo hàm riêng này liên tục. Vậy $f$ thuộc lớp $C^1$ với $\nabla f = \mathbf{F}$.
:::

Định lý này là một trường hợp của bổ đề Poincaré. Với trường của @ex:li-test, @eq:li-poincare với $\mathbf{c} = \mathbf{0}$ cho
$$ f(x, y, z) = \int_0^1 \big( t^2 yz \cdot x + (t^2 xz + 2ty) \cdot y + t^2 xy \cdot z \big) \, dt = xyz + y^2 , $$
cùng hàm thế đó.

::: pitfall pit:li-closed-not-enough
Một trường đóng không nhất thiết bảo toàn nếu tập không phải là hình sao. Trường góc của mục tiếp theo là đóng trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, nhưng tích phân đường của nó quanh đường tròn đơn vị bằng $2\pi$, không phải 0. Vậy trước khi kết luận “đóng, nên bảo toàn”, bạn hãy kiểm tra tập.
:::

::: check chk:li-conservative
1. $(e^y, \, x e^y + 1)$ có bảo toàn trên $\mathbb{R}^2$ không? Nếu có, hãy tìm một hàm thế.
2. $(x^2 y, \, x y^2)$ có bảo toàn trên $\mathbb{R}^2$ không?
3. Tập $\{(x, y) : y > x^2\}$ có phải là hình sao không? Nó có lồi không?
:::
